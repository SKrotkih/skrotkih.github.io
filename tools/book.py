#!/usr/bin/env python3
"""The guide as a textbook: [Home] [Chapter] on top of every page, [Prev] [Next] at the bottom.

BOOK below is the order of the pages. To add a page: add its line here, make
<chapter>/<page>/index.html with <!-- book:top --> and <!-- book:nav --> marks (copy a neighbour), and run
    python3 tools/book.py     (then tools/menu.py and tools/seo.py; seo.py takes titles from BOOK)

What it writes, between the marks:
  - book:top    Home (the guide's contents) and the chapter's first page;
  - book:contents  the chapters and their pages, on the contents page;
  - book:pages  the list of the chapter's pages, on its first page;
  - book:nav    Prev and Next, through all the chapters;
  - book:moved  on the contents page: old address (#anchor) -> the page where that section is now. The apps,
                also the released ones, open emdalex.com/support/#anchor, so an id must never disappear.
It also points links to moved sections straight at their pages, and stops if a guide link leads nowhere.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = "/streams/support/"

# (chapter, folder, colour in assets/guide.css, [(page, folder, search title, description)])
# The first page of a chapter has the folder "". A page with a full address keeps the address it always had;
# its title and description are in tools/seo.py.
BOOK = [
    ("Start here", "start", "", [
        ("Start here", "", "What you need before your first stream",
         "Two things to have before the first live stream from your phone: a Google account with a YouTube channel, and live streaming switched on."),
        ("Sign in", "sign-in", "Sign in with Google and choose your channel",
         "Sign in step by step: choose the Google account and the YouTube channel, tick the permission box, or create a channel if you have none."),
        ("Your own YouTube channel", "/streams/support/channel/", "", ""),
        ("A channel for your group", "/streams/support/group/", "", ""),
        ("Choose your role", "roles", "Streamer, Teacher or Second Phone: choose your role",
         "The app looks different for a streamer, a teacher and a second phone. What each role is for and how to change it."),
        ("The More tab", "more-tab", "Settings, templates and media on the More tab",
         "What is on the last tab of the app: your channel and settings, this guide, templates, thumbnails, sounds and images."),
    ]),
    ("Streamer", "streamer", "streamer", [
        ("Streamer", "", "For streamers: the tabs and where to start",
         "The five tabs of Emdalex Streams for a streamer, what is on each of them, and where to start."),
        ("Schedule a stream", "schedule", "Schedule a YouTube live stream from your phone",
         "Plan a live stream: title, start time, duration and who can watch. What happens 15 minutes before the start."),
        ("Repeating streams", "repeat", "Repeat a live stream every week",
         "Schedule a weekly or weekday live stream once, change its days and time, or stop repeating it."),
        ("Wake the phone for your stream", "wake", "An alarm that starts your live stream",
         "Let the phone wake up at the start time of a scheduled stream, even when it is locked, on iPhone and Android."),
        ("The stream form, field by field", "stream-form", "Every field of the stream form explained",
         "Title, notes, start, duration, repeat, category, video source, who can watch and the advanced settings of a stream."),
    ]),
    ("Teacher", "teacher", "teacher", [
        ("Teacher", "", "For teachers: lessons on air, a timetable and recordings",
         "Emdalex Streams for a teacher: the five tabs of the app and where to start, from your timetable to the first lesson on YouTube."),
        ("Your class schedule", "class-schedule", "Put your class timetable into the app",
         "Add your classes one by one, paste a ready timetable or import it from a file, and change it when the term changes."),
        ("What to copy", "what-to-copy", "How to paste a timetable: text examples",
         "The text a timetable needs so that the app understands it: subject, day, time or pair number, and group, with examples."),
        ("Your lessons on the calendar", "calendar", "Schedule lessons on YouTube from your timetable",
         "The teacher's calendar: choose which classes go to YouTube, change one lesson, remove it, and settle a taken time."),
        ("What the colours mean", "colours", "The colours of the lesson calendar",
         "What each block on the teacher's calendar means: not scheduled, needs a choice, scheduled, ready, live, unscheduled, over."),
        ("Start a lesson", "start-a-lesson", "Start a lesson on time or right now",
         "What happens 15 minutes before a scheduled lesson, and how to start an unscheduled lesson at once."),
        ("Materials and recordings", "materials", "Lesson materials and recordings for students",
         "Add a link to the slides and tasks when a lesson ends, and share one page with all the recorded lessons."),
        ("Pages for students", "students", "A page with lessons for each group of students",
         "Give each group its own page, by QR code or link: the live lesson, the coming ones and the recordings, with no sign-in."),
    ]),
    ("Second Phone", "second-phone", "phone", [
        ("Second Phone", "", "Turn a spare phone into a camera for your stream",
         "What the Second Phone role is for, how to turn it on, and why nothing starts on that phone by itself."),
        ("This phone as the camera", "camera", "Use a phone as a wireless camera",
         "Send this phone's camera over Wi-Fi to the phone that streams: a second view from a tripod or across the room."),
        ("This phone sends a video", "video-file", "Send a looping video from a second phone",
         "Send a video from a second phone's library to your live stream, in a corner or full screen, over and over."),
    ]),
    ("Ways to stream", "ways-to-stream", "", [
        ("Ways to stream", "", "Camera, video file, second phone or computer screen",
         "Everything your viewers can see on a live stream: the phone's camera, a video, another phone or your computer's screen."),
        ("Go live right now", "go-live", "Go live on YouTube from your phone right now",
         "Start a live stream from the phone's camera in a few taps, with no form: what you see on the screen at each step."),
        ("Stream videos from your library", "videos", "Stream a recorded video to YouTube as live",
         "Broadcast one or several videos from your phone's library as a live stream, and speak over them."),
        ("Share a video straight to your YouTube", "/streams/support/share-video/", "", ""),
        ("Use another phone as the camera", "another-phone", "Two phones, two cameras on one live stream",
         "Add another phone's camera to your live stream over Wi-Fi: in a corner or full screen, and change them over on air."),
        ("Stream your computer screen", "computer-screen", "Stream your Mac's screen to YouTube through your phone",
         "Show slides, documents or a program live: install Emdalex Screen, pair the Mac with the phone, and start."),
        ("Video from: choose the picture beforehand", "video-from", "Choose the video source of a scheduled stream",
         "Plan where the picture of a stream comes from: this phone, the computer's screen or a video file, and get it ready."),
        ("Always on: a stream with no end", "always-on", "A 24/7 live stream from a phone",
         "Stream for hours or days from a phone: a window view, a bird feeder, a church. It reconnects by itself."),
    ]),
    ("On air", "on-air", "", [
        ("On air", "", "The camera screen while you are live",
         "The buttons around the picture while you stream, zoom, resolution and frame rate."),
        ("Pause a stream", "pause", "Pause a YouTube live stream",
         "Show viewers a black screen and turn off the sound for a while, then go on in the same stream."),
        ("Live chat", "chat", "Read and answer the live chat while you stream",
         "Read your viewers' messages over the picture and answer them without leaving the camera."),
        ("Control the app with snaps or claps", "/streams/support/sound-control/", "", ""),
        ("When the internet is bad", "bad-internet", "What happens to a stream when the internet drops",
         "The app keeps a copy on the phone and uploads it to YouTube later when a stream could not get through."),
    ]),
    ("Look and sound", "look-and-sound", "", [
        ("Look and sound", "", "Texts, a logo, music and covers for your streams",
         "Give your live streams their own look with templates, background music and thumbnails."),
        ("Templates", "templates", "Put texts, a logo and music on a live stream",
         "Make a template with lines of text, a logo, a frame, a pause card and music, and show it on your stream."),
        ("Make your own background music", "make-music", "Make copyright-safe background music on your phone",
         "Compose a tune for your stream in a few taps: mood, tempo and instruments. It is yours, so it is safe to use."),
        ("Thumbnails", "thumbnails", "Make a YouTube thumbnail on your phone",
         "Make a cover picture for your stream from photos and text, keep it on the phone, and use it again."),
    ]),
    ("After the stream", "after", "", [
        ("After the stream", "", "Finish a live stream and save the recording",
         "Stop the stream, set its title, notes, category and cover, and find the recording."),
        ("Tell about the stream by voice", "voice", "Fill in the title and notes by voice",
         "Say the title and what happened, and the phone fills in the form. Nothing leaves the phone."),
        ("Watch streams and recordings", "watch", "Watch your live streams and recordings",
         "Play streams in the app, see which recordings you have not watched yet, and find them by category."),
        ("Send a recording to your subscribers", "subscribers", "Send a recording by e-mail",
         "Keep your own list of addresses on the phone and send a finished stream to them in a few taps."),
        ("Notifications when a stream starts", "notifications", "Know when a stream starts",
         "How the app tells you about streams of your group on iPhone and Android, and how to be told on time."),
        ("Open a stream from YouTube", "/streams/support/open-from-youtube/", "", ""),
        ("The web dashboard", "web-dashboard", "See your streams on a computer",
         "Open your channel's live, scheduled and finished streams and lessons in a browser."),
    ]),
    ("Help", "help", "", [
        ("Help", "", "Help and contact",
         "Limits, common questions, privacy, and how to write to us."),
        ("Limits on streaming", "limits", "Limits of live streaming on YouTube from the app",
         "How long and how often you can stream, the picture quality, YouTube's limits on a channel and how to raise them."),
        ("Questions and problems", "questions", "Questions and problems",
         "No channel, live streaming not enabled, a stream did not start, the connection dropped, the viewer count, and more."),
        ("Remove the app's access to your Google Account", "remove-access", "Remove the app's access to Google",
         "Take away the permission you gave Emdalex Streams, for your own channel or for a group channel."),
    ]),
]


def pages():
    """[(title, url, chapter title, chapter url, search title, description)] in reading order."""
    out = []
    for chapter, folder, _, items in BOOK:
        root = f"{HOME}{folder}/"
        for title, sub, search, about in items:
            url = sub if sub.startswith("/") else f"{root}{sub}/" if sub else root
            out.append((title, url, chapter, root, search, about))
    return out


def seo_pages():
    """The guide's lines for PAGES in tools/seo.py."""
    streams, support = ("Emdalex Streams", "/streams/"), ("Support", HOME)
    return {url: (f"{search} — Emdalex Streams", about, "streams",
                  [streams, support, title] if url == root else [streams, support, (chapter, root), title])
            for title, url, chapter, root, search, about in pages() if search}


def file_of(url):
    return ROOT / url.strip("/") / "index.html"


def put(page, name, body, url):
    """Replaces what is between <!-- book:name --> and <!-- /book:name -->."""
    page, n = re.subn(rf"<!-- book:{name} -->.*?<!-- /book:{name} -->",
                      lambda _: f"<!-- book:{name} -->\n{body}\n<!-- /book:{name} -->", page, flags=re.S)
    if n != 1:
        sys.exit(f"{url}: the book:{name} marks were not found")
    return page


def build():
    order, moved, texts = pages(), {}, {}
    for i, (_, url, chapter, root, search, _) in enumerate(order):
        page = file_of(url).read_text(encoding="utf-8")
        esc = html.escape
        top = [f'<a href="{HOME}">Home</a>'] + ([f'<a href="{root}">{esc(chapter)}</a>'] if url != root else [])
        page = put(page, "top", '<nav class="booktop" aria-label="Guide">' + "".join(top) + "</nav>", url)
        nav = [f'<a class="{side}" rel="{side}" href="{order[j][1]}"><b>{label}</b><span>{esc(order[j][0])}</span></a>'
               for side, label, j in (("prev", "‹ Prev", i - 1), ("next", "Next ›", i + 1)) if 0 <= j < len(order)]
        page = put(page, "nav", '<nav class="booknav" aria-label="Previous and next page">' + "".join(nav) + "</nav>", url)
        if url == root:
            rows = "".join(f'<li><a href="{p[1]}">{esc(p[0])}</a></li>' for p in order if p[3] == root and p[1] != root)
            page = put(page, "pages", f'<ul class="inchapter">{rows}</ul>', url)
        texts[url] = page
        if not search:  # an old address of its own: nothing has moved there
            continue
        first = re.search(r'<h1 id="([^"]+)"', page)
        if not first:
            sys.exit(f"{url}: <h1> needs an id")
        for name in re.findall(r'\bid="([^"]+)"', page):
            if name in moved:
                sys.exit(f"{url}: #{name} is also on {moved[name]}")
            moved[name] = url if name == first.group(1) else f"{url}#{name}"
    return moved, texts


def contents():
    """The chapters with their pages, for the contents page."""
    out = []
    for n, (chapter, folder, colour, _) in enumerate(BOOK, 1):
        root = f"{HOME}{folder}/"
        rows = "".join(f'<li><a href="{p[1]}">{html.escape(p[0])}</a></li>' for p in pages() if p[3] == root and p[1] != root)
        out.append(f'<h2 class="{colour}"><a href="{root}">{n}. {html.escape(chapter)}</a></h2>\n<ul class="contents {colour}">{rows}</ul>')
    return "\n".join(out)


def main():
    moved, texts = build()
    for url, page in texts.items():
        file_of(url).write_text(page, encoding="utf-8")
    home = file_of(HOME)
    page = home.read_text(encoding="utf-8")
    ids = set(re.findall(r'\bid="([^"]+)"', page))
    if ids & moved.keys():
        sys.exit(f"{HOME}: still has {sorted(ids & moved.keys())}")
    table = json.dumps(moved, separators=(",", ":"))
    page = put(page, "moved", f"<script>{{const moved={table},go=()=>{{const to=moved[location.hash.slice(1)];if(to)location.replace(to)}};"
               f"go();addEventListener(\"hashchange\",go)}}</script>", HOME)
    page = put(page, "top", '<nav class="booktop" aria-label="Site"><a href="/">emdalex.com</a></nav>', HOME)
    page = put(page, "contents", contents(), HOME)
    title, first, *_ = pages()[0]
    page = put(page, "nav", '<nav class="booknav" aria-label="First page">'
               f'<a class="next" rel="next" href="{first}"><b>Next ›</b><span>{html.escape(title)}</span></a></nav>', HOME)
    home.write_text(page, encoding="utf-8")

    # Links to moved sections go straight to their pages; then every guide link is checked.
    bad = 0
    for f in sorted(ROOT.rglob("*.html")):
        old = text = f.read_text(encoding="utf-8")
        own = "/" + f.parent.relative_to(ROOT).as_posix().strip(".") + "/"
        text = re.sub(rf'"{HOME}#([^"]+)"', lambda m: f'"{moved[m[1]]}"' if m[1] in moved else m[0], text)
        text = text.replace(f'href="{own}#', 'href="#') if own.startswith(HOME) else text
        if text != old:
            f.write_text(text, encoding="utf-8")
            print(f"{own}: links updated")
        for path, _, name in re.findall(rf'href="({HOME}[^"#]*|)(#([^"]*))?"', text):
            if not path and not own.startswith(HOME):
                continue
            target = file_of(path) if path else f
            if not target.exists() or (name and f'id="{name}"' not in target.read_text(encoding="utf-8")):
                print(f"{own}: the link {path}#{name} leads nowhere", file=sys.stderr)
                bad += 1
    print(f"{len(texts)} pages, {len(moved)} moved anchors")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
