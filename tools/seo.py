#!/usr/bin/env python3
"""Search and sharing tags: writes the <title> and the block between <!-- seo:begin --> and
<!-- seo:end --> of every page in PAGES, then sitemap.xml.

To change a title or a description, edit PAGES below and run (tools/gallery.py runs it by itself):
    python3 tools/seo.py
A new public page needs a line in PAGES, or it gets no tags and stays out of the sitemap.

Not here on purpose:
  - /lessons/ and /class/ (students' pages, unlisted links) and /studio/dashboard/ are noindex;
  - /support/… and the other moved pages only redirect.
"""
import html
import json
import re
import sys
from pathlib import Path

import book

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://emdalex.com"

STREAMS = ("Emdalex Streams", "/streams/")
STREAMS_HELP = ("Support", "/streams/support/")
STUDIO = ("Emdalex Studio", "/studio/")

# url: (title, description, picture for shared links, breadcrumb: parents + own name)
PAGES = {
    "/": (
        "Emdalex — live streaming and video apps for your YouTube channel",
        "Teach live on your own YouTube channel: plan lessons and go live from your iPhone or Android phone with Emdalex Streams. Emdalex Studio turns your clips into a finished video.",
        "emdalex", []),
    "/streams/": (
        "Emdalex Streams — live stream from your phone to YouTube",
        "Go live on your own YouTube channel from your iPhone or Android phone: from the camera, from videos on the phone, or on a schedule. The recording is on YouTube, nothing is stored on the phone, no servers in between.",
        "streams", []),
    "/streams/support/": (
        "Emdalex Streams Support — how to go live on YouTube from your phone",
        "Step by step: sign in, go live on YouTube from your phone, schedule and repeat streams, use a second phone as a camera, stream your computer screen, chat with viewers, give lessons.",
        "streams", [STREAMS, "Support"]),
    "/streams/support/channel/": (
        "How to create a YouTube channel and enable live streaming — Emdalex Streams",
        "Create your own YouTube channel on a Google account and turn on live streaming for it: what to press, the phone check, and how to see that it worked.",
        "streams", [STREAMS, STREAMS_HELP, "Your own YouTube channel"]),
    "/streams/support/group/": (
        "One YouTube channel for a family, team or class — Emdalex Streams",
        "How to create a shared YouTube channel (Brand Account), invite members and let everyone stream to it with their own Google account. Nobody shares a password.",
        "streams", [STREAMS, STREAMS_HELP, "A channel for your group"]),
    "/streams/support/share-video/": (
        "Share a video from your phone straight to YouTube — Emdalex Streams",
        "Share any video from Photos, Gallery or Files to Emdalex Streams and it goes straight to your own YouTube channel as a live stream — one video or several. Free your phone's storage.",
        "streams", [STREAMS, STREAMS_HELP, "Share a video"]),
    "/streams/support/sound-control/": (
        "Start and stop a live stream with a clap or a snap — Emdalex Streams",
        "Phone on a tripod? Snap your fingers or clap to start, pause and stop a stream from where you stand. Turn on Sound control in the app's Settings. Works on iPhone and Android.",
        "streams", [STREAMS, STREAMS_HELP, "Snaps and claps"]),
    "/streams/support/open-from-youtube/": (
        "Open a stream from YouTube in the app — Emdalex Streams",
        "Share a link to one of your channel's streams from YouTube or a chat, and Emdalex Streams opens right on that stream: scheduled, live or completed. On iPhone and Android.",
        "streams", [STREAMS, STREAMS_HELP, "Open from YouTube"]),
    "/dashboard/": (
        "Emdalex Streams — Dashboard",
        "Your YouTube channel's streams on a computer: who is live now, what is scheduled and every recording, by member and by category. View only, right in your browser.",
        "streams", [STREAMS, "Dashboard"]),
    "/dashboard/lessons/": (
        "Emdalex Streams — Lessons Dashboard",
        "Every recorded lesson of your YouTube channel in one place on a computer, with its materials and recommendations, by subject and group. View only, right in your browser.",
        "streams", [STREAMS, "Lessons Dashboard"]),
    "/privacy-policy/": (
        "Emdalex Streams — Privacy Policy",
        "What information Emdalex Streams for iOS and Android accesses, how it is used and where it is stored. The app has no servers of its own and talks only to YouTube.",
        "streams", [STREAMS, "Privacy Policy"]),
    "/delete-data/": (
        "Emdalex Streams — Delete your data",
        "How to delete the data of Emdalex Streams: your streams and recordings on YouTube, the app's access to your Google account and the data on your phone.",
        "streams", [STREAMS, "Delete your data"]),
    "/android/": (
        "Emdalex for Android — become a tester",
        "Emdalex Streams and Emdalex Studio for Android are in testing on Google Play. Join as a tester and help us release them.",
        "emdalex", []),
    "/studio/": (
        "Emdalex Studio — make a family video on your phone",
        "Emdalex Studio helps families and beginners turn the clips on their iPhone or Android phone into a real video: trim them, put them in order, add text, music and their voice, make a cover, and share it on their own YouTube channel.",
        "studio", []),
    "/studio/support/": (
        "Emdalex Studio Support — trim clips, add music, share on YouTube",
        "Step by step: record and trim clips on your iPhone or Android phone, build a video from them, add text, music and your voice, make a cover and upload the video to your YouTube channel.",
        "studio", [STUDIO, "Support"]),
    "/studio/gallery/": (
        "Free pictures and music for your videos — Emdalex Gallery",
        "Pictures, music and background videos that are free to use, also on YouTube: public domain (CC0) or made by Emdalex. Ready to add in the Emdalex Studio app.",
        "studio", [STUDIO, "Free pictures and music"]),
    "/studio/privacy-policy/": (
        "Emdalex Studio — Privacy Policy",
        "What data Emdalex Studio uses, why, and where it goes. For iPhone and Android. We have no servers and collect no data: your videos stay on your phone, on iPhone also in your private iCloud.",
        "studio", [STUDIO, "Privacy Policy"]),
}

PAGES.update(book.seo_pages())  # the guide's chapters: titles and descriptions are in tools/book.py

# Public pages with tags of their own, only listed in the sitemap. /teacher/ is on the main branch.
OWN_TAGS = ["/teacher/"]

BLOCK = re.compile(r"<!-- seo:begin.*?<!-- seo:end -->\n?", re.S)
OLD = re.compile(r'[ \t]*<(?:meta name="description"|link rel="(?:canonical|icon|apple-touch-icon)")[^>]*>[ \t]*\n?')


def json_ld(url, crumbs):
    if url == "/":
        yield {"@context": "https://schema.org", "@type": "WebSite", "name": "Emdalex",
               "alternateName": "emdalex.com", "url": SITE + "/"}
        yield {"@context": "https://schema.org", "@type": "Organization", "name": "Emdalex", "url": SITE + "/",
               "logo": SITE + "/images/icon-512.png", "email": "emdalexdev@gmail.com"}
    if crumbs:
        path = [*crumbs[:-1], (crumbs[-1], url)]
        yield {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": n, "name": name, "item": SITE + to}
            for n, (name, to) in enumerate(path, 1)]}


def block(url, title, description, picture, crumbs):
    t, d = html.escape(title), html.escape(description)
    studio = url.startswith("/studio/")
    lines = [
        "<!-- seo:begin (made by tools/seo.py, do not edit by hand) -->",
        f'<meta name="description" content="{d}">',
        f'<link rel="canonical" href="{SITE}{url}">',
        f'<link rel="icon" type="image/png" href="{"/studio/icon.png" if studio else "/images/icon-192.png"}">',
        f'<link rel="apple-touch-icon" href="{"/studio" if studio else ""}/apple-touch-icon.png">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Emdalex">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:url" content="{SITE}{url}">',
        f'<meta property="og:image" content="{SITE}/images/share-{picture}.png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    lines += [f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
              for x in json_ld(url, crumbs)]
    return "\n".join([*lines, "<!-- seo:end -->\n"])


def tag(page, url):
    title, description, picture, crumbs = PAGES[url]
    end = page.index("</head>")
    head = OLD.sub("", BLOCK.sub("", page[:end]))
    new = f"<title>{html.escape(title)}</title>\n" + block(url, title, description, picture, crumbs)
    head, n = re.subn(r"<title>.*?</title>\n?", lambda _: new, head, count=1, flags=re.S)
    if n != 1:
        sys.exit(f"{url}: no <title>")
    return head + page[end:]


def main():
    for url in PAGES:
        file = ROOT / url.strip("/") / "index.html"
        old = file.read_text(encoding="utf-8")
        page = tag(old, url)
        if page != old:
            file.write_text(page, encoding="utf-8")
            print(f"{url}: tags updated")
    rows = "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in [*PAGES, *OWN_TAGS])
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</urlset>\n", encoding="utf-8")
    print(f"sitemap.xml: {len(PAGES) + len(OWN_TAGS)} pages")


if __name__ == "__main__":
    main()
