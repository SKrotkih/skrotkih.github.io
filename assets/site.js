/* Shared layout for emdalex.com.
   Fills <header class="top" id="top"> and <nav class="side" id="side"> on every page that has them.
   To add or move a page in the menus, edit the arrays below. */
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
    {t:"Using the app",u:"/streams/support/"},
    {t:"Choose your role",u:"/streams/support/#roles"},
    {t:"For streamers",u:"/streams/support/#streamer"},
    {t:"For teachers",u:"/streams/support/#teacher"},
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
  let open = {};
  try { open = JSON.parse(localStorage.getItem("emdalex.side") || "{}") } catch (e) {}
  side.innerHTML =
    `<h3>All products</h3>` +
    TREE.map(g => {
      const o = open[g.p] !== false || g.items.some(i => i.u === here);
      return `<div class="grp" data-p="${g.p}" data-open="${o}">
       <button aria-expanded="${o}">${pico(g.p)}${esc(PRODUCTS[g.p].name)}
         <svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M7 10l5 5 5-5z"/></svg></button>
       <div>${g.items.map(i=>`<a href="${i.u}"${cur(i.u)}>${esc(i.t)}${i.lock?LOCK:""}</a>`).join("")}</div>
     </div>`;
    }).join("") +
    `<hr>` + MORE.map(i=>`<a class="extra" href="${i.u}"${cur(i.u)}>${esc(i.t)}</a>`).join("");
  side.addEventListener("click", e => {
    const b = e.target.closest(".grp>button"); if (!b) return;
    const g = b.parentElement, o = g.dataset.open !== "true";
    g.dataset.open = o; b.setAttribute("aria-expanded", o);
    open[g.dataset.p] = o;
    try { localStorage.setItem("emdalex.side", JSON.stringify(open)) } catch (e) {}
  });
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
  addEventListener("keydown", e => { if (e.key === "Escape" && body.classList.contains("open")) close(); });
  sync();
}
}
