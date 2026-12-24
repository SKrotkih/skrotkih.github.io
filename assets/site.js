/* Shared layout for emdalex.com.
   Fills <header class="top" id="top"> and <nav class="side" id="side"> on every page that has them.
   To add or move a page in the menus, edit the arrays below.
   The sections under each page (SECTIONS) are made from the pages: after changing headings run python3 tools/menu.py. */
{
const PRODUCTS = {
  streams:{support:"/streams/support/",store:'<a href="https://apps.apple.com/app/id6812639383"><img src="/images/app-store-badge.svg" alt="Download on the App Store"></a><a class="play" href="/android/#streams"><img src="/images/google-play-badge.png" alt="Get it on Google Play"></a>',name:"Emdalex Streams",short:"Streams",color:"#D93A2F",home:"/streams/",line:"Go live from your phone straight to your own YouTube channel: schedule streams, stream with your group, teach lessons.",
    icon:'<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="5"/><path d="M4.9 4.9a10 10 0 0 0 0 14.2l1.4-1.4a8 8 0 0 1 0-11.4zm14.2 0-1.4 1.4a8 8 0 0 1 0 11.4l1.4 1.4a10 10 0 0 0 0-14.2z"/></svg>'},
  studio:{support:"/studio/support/",store:'<a class="play" href="/android/#studio"><img src="/images/google-play-badge.png" alt="Get it on Google Play"></a><span class="soon">App Store: coming soon</span>',name:"Emdalex Studio",short:"Studio",color:"#3557C9",home:"/studio/",line:"An AI helper for filming: make clips and family videos on your phone, then upload or stream them to your channel.",
    icon:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4 4h16a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1zm1 2v2h2V6zm12 0v2h2V6zM5 11v2h2v-2zm12 0v2h2v-2zM5 16v2h2v-2zm12 0v2h2v-2zM10 8.5v7l5.5-3.5z"/></svg>'}
};
const DASHBOARDS = [
  {t:"Streams",u:"/dashboard/"},
  {t:"Lessons",u:"/dashboard/lessons/"},
  {t:"Studio",u:"/studio/dashboard/"}
];
const TREE = [
  {p:"streams",items:[
    {t:"Overview",u:"/streams/"},
    {t:"Dashboard",u:"/dashboard/",lock:1},
    {t:"Lessons dashboard",u:"/dashboard/lessons/",lock:1},
    {t:"Using the app",u:"/streams/support/",open:1},
    {t:"Share a video",u:"/streams/support/share-video/"},
    {t:"Open from YouTube",u:"/streams/support/open-from-youtube/"},
    {t:"Snaps and claps",u:"/streams/support/sound-control/"},
    {t:"Your own YouTube channel",u:"/streams/support/channel/"},
    {t:"A channel for your group",u:"/streams/support/group/"},
    {t:"Privacy policy",u:"/privacy-policy/"}
  ]},
  {p:"studio",items:[
    {t:"Overview",u:"/studio/"},
    {t:"Dashboard",u:"/studio/dashboard/",lock:1},
    {t:"Using the app",u:"/studio/support/"},
    {t:"Free pictures and music",u:"/studio/gallery/"},
    {t:"Privacy policy",u:"/studio/privacy-policy/"}
  ]}
];
const MORE = [{t:"Android testing",u:"/android/"},{t:"Delete your data",u:"/delete-data/"}];

/* Sections of the pages: [title, anchor, children]. Made by tools/menu.py, do not edit by hand. */
/* SECTIONS:begin */
const SECTIONS = {
  "/streams/":[
    ["Good to know","good-to-know"],
    ["How it works with Google","how-it-works-with-google"],
    ["Availability","availability"]
  ],
  "/streams/support/":[
    ["Start here","",[["Before you start","before"],["Sign in","sign-in",[["No YouTube channel yet","sign-in-no-channel"]]],["Choose your role","roles"]]],
    ["Streamer","streamer",[["The streamer's tabs","screen"],["Where to start","streamer-start"]]],
    ["Teacher","teacher",[["The teacher's tabs","teacher-tabs"],["Where to start","teacher-start"],["Your class schedule","class-schedule",[["Add your classes","class-schedule-new"],["What to copy","class-schedule-copy"],["The class form","class-schedule-form"],["Change the schedule","class-schedule-edit"],["Pages for students","class-schedule-students"]]],["Your lessons on the calendar","lesson-calendar",[["Schedule a lesson","lesson-schedule"],["What the colours mean","lesson-colors"],["Before the lesson","lesson-start"]]],["Lessons","lessons",[["Start a lesson right now","lesson-now"],["Lesson materials on the Finish form","lesson-materials"],["All lessons in one place","lessons-page"]]]]],
    ["Second Phone","second-phone",[["Turn a phone into a second phone","second-phone-on"],["This phone as the camera","use-as-camera"],["This phone sends a video","use-as-video-file"]]],
    ["Streamer and Teacher","both",[["The Stream and More tabs","stream-tab"],["Go live right now","go-live"],["Schedule a stream","schedule",[["Repeating streams","repeat"],["Wake the phone for your stream","wake"]]],["The stream form, field by field","stream-form"],["Pause a stream","pause",[["Start, pause and stop with snaps or claps","sound-control"]]],["Live chat","chat"],["When the internet is bad","bad-internet"],["Stream videos from your library","from-file"],["Use another phone as the camera","another-phone",[["Stream from the other phone's camera","another-phone-camera"],["Corner picture: two cameras at once","picture-in-picture"],["No Wi-Fi nearby","no-wifi"],["If something goes wrong","another-phone-problems"]]],["Stream your computer screen","computer-screen",[["Start","computer-screen-start"],["Video from: choose the picture beforehand","video-from"],["The Emdalex Screen panel","computer-screen-mac"],["If something goes wrong","computer-screen-problems"]]],["Always on: a stream with no end","always-on",[["Recordings","always-on-recordings"],["Watch an Always on stream","always-on-watch"]]],["Templates: texts, a logo and music on your stream","templates"],["Make your own background music","make-music"],["Finish a stream","finish",[["Tell about the stream by voice","voice"]]],["Thumbnails: the stream's cover picture","thumbnail"],["Watch streams and recordings","watch",[["Recordings you have not watched yet","unseen"],["Find recordings by category","categories"],["Send a recording to your subscribers","subscribers"]]],["Notifications when a stream starts","notifications"],["The web dashboard","dashboard"],["Limits on streaming","limits",[["The app's limits","limits-app"],["Limits you can raise in Settings","limits-settings"],["YouTube's limits on a channel","limits-youtube"],["What gives a channel higher limits","limits-raise"],["What makes the limits stricter","limits-penalties"],["What you can do","limits-around"]]],["Questions and problems","faq",[["Can I open a stream from a YouTube link?","can-i-open-a-stream-from-a-youtube-link"],["The app says “This Google account has no YouTube channel yet”","no-channel"],["I created a channel for my group, but the app still says there is no channel","i-created-a-channel-for-my-group-but-the-app-still-says-there-is-no-channel"],["The app says “Live streaming is not enabled yet”","the-app-says-live-streaming-is-not-enabled-yet"],["I don't see the group channel when signing in","i-dont-see-the-group-channel-when-signing-in"],["My phone is full — can I film with the app instead?","my-phone-is-full-can-i-film-with-the-app-instead"],["Where are my videos?","where-are-my-videos"],["Who can see my streams?","who-can-see-my-streams"],["A stream did not start at its scheduled time","a-stream-did-not-start-at-its-scheduled-time"],["The connection dropped during a stream","the-connection-dropped-during-a-stream"],["The viewer count shows fewer people than are watching — or none","viewers"],["My stream is not marked as mine on another phone","my-stream-is-not-marked-as-mine-on-another-phone"],["The thumbnail was not saved","the-thumbnail-was-not-saved"],["I deleted a stream in the app — is it gone from YouTube?","i-deleted-a-stream-in-the-app-is-it-gone-from-youtube"],["Sign-in keeps failing","sign-in-keeps-failing"],["The app opened on the sign-in screen by itself","the-app-opened-on-the-sign-in-screen-by-itself"]]],["Remove the app's access to your Google Account","revoke-access"]]]
  ],
  "/streams/support/share-video/":[
    ["Why it is useful","why"],
    ["On iPhone","iphone"],
    ["On Android","android"],
    ["What happens in the app","what-happens"],
    ["Good to know","good-to-know"],
    ["For developers: send videos from your app","developers",[["iOS (Swift)","ios-swift"],["Android (Kotlin)","android-kotlin"],["The rules","the-rules"]]]
  ],
  "/streams/support/open-from-youtube/":[
    ["Why it is useful","why"],
    ["On iPhone","iphone"],
    ["On Android","android"],
    ["What happens in the app","what-happens"],
    ["Which links work","links"],
    ["For developers: the emdalex:// link","developers",[["iOS (Swift)","ios-swift"],["Android (Kotlin)","android-kotlin"],["Web page or QR code","web-page-or-qr-code"]]]
  ],
  "/streams/support/sound-control/":[
    ["Turn it on","turn-on"],
    ["The commands","commands"],
    ["How to snap so the phone hears you","how"],
    ["What the sounds mean","signals"],
    ["When the phone listens","when"],
    ["Good to know","good-to-know"],
    ["Your privacy","privacy"]
  ],
  "/streams/support/channel/":[
    ["1. A Google account","account"],
    ["2. Create the channel","create-channel",[["The easiest way: from Emdalex Streams","the-easiest-way-from-emdalex-streams"],["On the phone, in the YouTube app","on-the-phone-in-the-youtube-app"],["Or on a computer","or-on-a-computer"]]],
    ["3. Enable live streaming","enable-streaming",[["If it still does not work after 24 hours","if-it-still-does-not-work-after-24-hours"]]],
    ["4. Check in the app","check"]
  ],
  "/streams/support/group/":[
    ["How it works","how"],
    ["Step 1 — Create the group channel","create"],
    ["Step 2 — Enable live streaming","enable"],
    ["Step 3 — Check how members are managed","managers"],
    ["Step 4 — Invite the members","invite"],
    ["For members: accept and sign in","members"],
    ["Later: add, remove, change roles","manage"]
  ],
  "/privacy-policy/":[
    ["1. Information the app accesses","information-the-app-accesses",[["1.1 Google account information (via Google Sign-In)","google-account-information-via-google-sign-in"],["1.2 YouTube data (via the YouTube Data API)","youtube-data-via-the-youtube-data-api"],["1.3 Camera and microphone","camera-and-microphone"],["1.4 Location","location"],["1.5 Notifications, alarms and calendar","notifications-alarms-and-calendar"],["1.6 Web dashboard","web-dashboard"],["1.7 Google Photos (Emdalex Studio for iPhone)","google-photos-emdalex-studio-for-iphone"],["1.8 Pages for students","pages-for-students"],["1.9 Things you make in the app","things-you-make-in-the-app"]]],
    ["2. Information we collect","information-we-collect"],
    ["3. How information is shared","how-information-is-shared"],
    ["4. Data retention and deletion","data-retention-and-deletion"],
    ["5. Your choices and controls","your-choices-and-controls"],
    ["6. Google API Services — Limited Use","google-api-services-limited-use"],
    ["7. Security","security"],
    ["8. Children","children"],
    ["9. Changes to this policy","changes-to-this-policy"],
    ["10. Contact","contact"]
  ],
  "/studio/":[
    ["Good to know","good-to-know"],
    ["How it works with Google","how-it-works-with-google"],
    ["Availability","availability"]
  ],
  "/studio/support/":[
    ["Clips and videos","words"],
    ["Before you start","before"],
    ["The main screen","screen"],
    ["Record a clip","clip",[["From Google Photos","google-photos"]]],
    ["Your other phone as a second camera","use-as-camera"],
    ["Edit Clip — trim, cut, replace, repeat, speed","edit-clip",[["Tags","tag"],["Description","clip-description"]]],
    ["Video Builder","video",[["Transition, trailer and frame rate","video-settings"]]],
    ["The video's cover","cover"],
    ["Video Clips: order and turning clips off","clips-page"],
    ["Video Description","description"],
    ["Edit Video — text, pictures, music and voice","edit-video"],
    ["How to add music to a video","add-music"],
    ["Create Video and share it","export",[["Share on YouTube","share-on-youtube"],["Upload to Channel","save-to-youtube"],["Schedule Stream","schedule-stream"],["Go Live right now","stream-now"],["Save to Photos","save-to-photos"],["Resulting Video","resulting-video"]]],
    ["The Media tab: clips, sounds and images","media",[["Clips","media-clips"],["Sounds","sounds-tab"],["Images","images-tab"]]],
    ["iCloud: your videos on all your iPhones","icloud",[["Web dashboard","dashboard"],["More → iCloud: turn it on or off, see what it takes","icloud-settings"]]],
    ["Streams and My Channel","streams"],
    ["Questions and problems","faq",[["Where are my clips and videos kept?","where-are-my-clips-and-videos-kept"],["I added a video from Photos — is it moved out of Photos?","i-added-a-video-from-photos-is-it-moved-out-of-photos"],["Do my clips go to YouTube?","do-my-clips-go-to-youtube"],["A video on my other iPhone has no clips yet","a-video-on-my-other-iphone-has-no-clips-yet"],["Recording stopped by itself","recording-stopped-by-itself"],["The video says “In progress”","the-video-says-in-progress"],["The second camera is not in the list","the-second-camera-is-not-in-the-list"],["I deleted the sample video","i-deleted-the-sample-video"],["The check mark next to the title is greyed out","the-check-mark-next-to-the-title-is-greyed-out"],["The app says “This Google account has no YouTube channel yet”","the-app-says-this-google-account-has-no-youtube-channel-yet"],["The app says “Live streaming is not enabled yet”","the-app-says-live-streaming-is-not-enabled-yet"],["The app opened on the sign-in screen by itself","the-app-opened-on-the-sign-in-screen-by-itself"]]],
    ["Remove the app's access to your Google Account","revoke-access"]
  ],
  "/studio/gallery/":[
    ["Pictures","pictures",[["Flowers","flowers"],["Dolls","dolls"],["Toy Cars","toy-cars"]]],
    ["Music","music",[["Calm","calm"],["Happy","happy"]]],
    ["Videos","videos",[["Backgrounds","backgrounds"]]]
  ],
  "/studio/privacy-policy/":[
    ["1. Data the app uses","data-the-app-uses",[["Your Google / YouTube account","your-google-youtube-account"],["Google Photos","google-photos"],["Camera, microphone, Photos and Files","camera-microphone-photos-and-files"],["iCloud","icloud"],["Web dashboard","web-dashboard"],["Second camera (local network)","second-camera-local-network"],["Free music and pictures","free-music-and-pictures"],["Speech and Apple Intelligence","speech-and-apple-intelligence"],["Location","location"],["Contacts and e-mail addresses","contacts-and-e-mail-addresses"],["Notifications and alarms","notifications-and-alarms"],["App Store","app-store"]]],
    ["2. Data we collect","data-we-collect"],
    ["3. Google API Services — Limited Use","google-api-services-limited-use"],
    ["4. Third parties","third-parties"],
    ["5. Your control","your-control"],
    ["6. Families and children","families-and-children"],
    ["7. Changes","changes"],
    ["8. Contact","contact"]
  ],
  "/android/":[
    ["Emdalex Streams","streams"],
    ["Emdalex Studio","studio"]
  ],
  "/delete-data/":[
    ["1. Delete your streams and recordings","streams"],
    ["2. Remove the app's access to your Google Account","access"],
    ["3. Delete the data on your phone","device"],
    ["What is deleted and what is kept","what"]
  ]
};
/* SECTIONS:end */

const LOCK = '<svg class="lock" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-label="Sign-in required"><path d="M12 2a5 5 0 0 0-5 5v3H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8a2 2 0 0 0-2-2h-1V7a5 5 0 0 0-5-5zm-3 8V7a3 3 0 0 1 6 0v3z"/></svg>';
const esc = s => String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const here = location.pathname.replace(/index\.html$/,"");
const cur = u => u === here ? ' aria-current="page"' : "";
const pico = p => `<span class="pico" style="background:${PRODUCTS[p].color}">${PRODUCTS[p].icon}</span>`;

window.Emdalex = {PRODUCTS, esc, pico};

const top = document.getElementById("top");
if (top) top.innerHTML = `
  <button class="burger" id="burger" aria-label="Menu" aria-controls="side" aria-expanded="true">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></svg>
  </button>
  <a class="brand" href="/"><span class="logo" aria-hidden="true">E</span><span>Emdalex</span></a>
  <nav class="dash" aria-label="Dashboards">${DASHBOARDS.map(d=>`<a href="${d.u}"${cur(d.u)}>${esc(d.t)}<span class="long">Dashboard</span> ${LOCK}</a>`).join("")}</nav>
  <span class="sp"></span>
  <a class="ext" href="/streams/support/">Help</a>`;

const side = document.getElementById("side");
if (side) {
  const CHEV = '<svg class="chev" width="18" height="18" viewBox="6 6.5 12 12" fill="currentColor" aria-hidden="true"><path d="M7 10l5 5 5-5z"/></svg>';
  let open = {};
  try { open = JSON.parse(localStorage.getItem("emdalex.side") || "{}") || {} } catch (e) {}
  const save = () => { try { localStorage.setItem("emdalex.side", JSON.stringify(open)) } catch (e) {} };

  /* One line of the tree: {t, u, lock, kids}. A line without u is only a name for its branch. */
  const section = page => ([t, id, kids = []]) => ({t, u:id && `${page}#${id}`, key:`${page}#${id || t}`, kids:kids.map(section(page))});
  const pageNode = i => ({...i, key:i.u, kids:(SECTIONS[i.u] || []).map(section(i.u))});
  const row = (n, depth) => {
    const kids = n.kids.length > 0, o = kids && (open[n.key] ?? (!!n.open || n.u === here));
    const lock = n.lock ? LOCK : "";
    const line = !n.u ? `<button class="name" data-toggle aria-expanded="${o}">${esc(n.t)}${CHEV}</button>`
      : `<a href="${esc(n.u)}"${cur(n.u)}>${esc(n.t)}${lock}</a>` +
        (kids ? `<button class="tog" data-toggle aria-expanded="${o}" aria-label="Sections of ${esc(n.t)}">${CHEV}</button>` : "");
    return `<li data-key="${esc(n.key)}"${kids ? ` data-open="${o}"` : ""}><div class="row" style="--d:${depth}">${line}</div>${kids ? list(n.kids, depth + 1) : ""}</li>`;
  };
  const list = (nodes, depth) => `<ul>${nodes.map(n => row(n, depth)).join("")}</ul>`;

  side.innerHTML =
    `<div class="sidehead"><h3>All products</h3><button class="all" id="sideall"></button></div>` +
    TREE.map(g => {
      const o = open[g.p] !== false || g.items.some(i => i.u === here);
      return `<div class="grp" data-key="${g.p}" data-open="${o}">
       <button data-toggle aria-expanded="${o}">${pico(g.p)}${esc(PRODUCTS[g.p].name)}${CHEV}</button>
       ${list(g.items.map(pageNode), 0)}
     </div>`;
    }).join("") +
    `<hr><div class="extras">${list(MORE.map(pageNode), 0)}</div>`;

  const set = (el, o, keep = true) => {
    el.dataset.open = o;
    el.querySelector("[data-toggle]").setAttribute("aria-expanded", o);
    if (keep) open[el.dataset.key] = o;
  };
  const branches = () => [...side.querySelectorAll("li[data-open]")];
  const all = document.getElementById("sideall");
  const syncAll = () => { all.textContent = branches().every(b => b.dataset.open === "true") ? "Collapse all" : "Expand all"; };

  /* Marks the section from the address, opens its branches and brings it into view in the menu. */
  const mark = () => {
    side.querySelector('[aria-current="location"]')?.removeAttribute("aria-current");
    const a = location.hash && [...side.querySelectorAll("a")].find(x => x.getAttribute("href") === here + location.hash);
    side.classList.toggle("insection", !!a);
    if (a) {
      a.setAttribute("aria-current", "location");
      for (let el = a.closest("li").parentElement.closest("[data-open]"); el; el = el.parentElement.closest("[data-open]")) set(el, true, false);
    }
    const now = a || side.querySelector('[aria-current="page"]');
    if (now) {
      const r = now.getBoundingClientRect(), s = side.getBoundingClientRect();
      if (r.top < s.top || r.bottom > s.bottom) side.scrollTop += r.top - s.top - s.height / 3;
    }
    syncAll();
  };

  side.addEventListener("click", e => {
    if (e.target.closest("#sideall")) {
      const o = all.textContent === "Expand all";
      if (o) side.querySelectorAll(".grp").forEach(g => set(g, true));
      branches().forEach(b => set(b, o));
      save(); syncAll();
      return;
    }
    const b = e.target.closest("[data-toggle]"); if (!b) return;
    const el = b.closest("[data-open]");
    set(el, el.dataset.open !== "true");
    save(); syncAll();
  });
  addEventListener("hashchange", mark);
  mark();
  if (!document.getElementById("scrim")) side.insertAdjacentHTML("afterend", '<div class="scrim" id="scrim"></div>');
}

const burger = document.getElementById("burger");
if (burger) {
  const body = document.body;
  const mobile = () => matchMedia("(max-width:860px)").matches;
  const sync = () => burger.setAttribute("aria-expanded", mobile() ? body.classList.contains("open") : !body.classList.contains("closed"));
  const close = () => { body.classList.remove("open"); sync(); };
  burger.addEventListener("click", () => { body.classList.toggle(mobile() ? "open" : "closed"); sync(); });
  document.getElementById("scrim")?.addEventListener("click", close);
  side?.addEventListener("click", e => { if (e.target.closest("a")) close(); });
  addEventListener("keydown", e => { if (e.key === "Escape" && body.classList.contains("open")) close(); });
  sync();
}
}
