import os
from html import escape
import urllib.request

from flask import Flask, Response, request

app = Flask(__name__, static_folder=None)

# ---- EDIT THESE ----
BRAND = "PROTECTOR"
DEV = "RUSHAN"  # leave as "" to hide the developer name
MESSAGE = "This script is protected. Source code is encrypted and locked."

# Paste your real LuaProtect loader link here:
PROTECTED_LOADER = "https://cdn.luaprotect.dev/u/dff02f/FcR0fQg8a8O2EsrY"
# --------------------

BASE_URL = os.environ.get("PUBLIC_URL", "https://rushan-app.onrender.com")

PAGE = r"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="referrer" content="no-referrer">
<title>__BRAND__ | Protected</title>
<style>
  *{box-sizing:border-box}
  body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
       background:#05050c;color:#d9e6ff;font-family:ui-monospace,Menlo,Consolas,monospace;overflow-x:hidden}
  #bg{position:fixed;inset:0;z-index:0}
  body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:3;
       background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0,rgba(0,0,0,.18) 1px,transparent 1px,transparent 3px)}
  .frame{position:relative;z-index:2;width:min(92vw,440px);margin:24px 0;border-radius:24px;padding:2px;overflow:hidden}
  .frame::before{content:"";position:absolute;inset:-60%;
       background:conic-gradient(from 0deg,transparent,#19f3ff,transparent 30%,#ff2e93,transparent 60%,#8a4dff,transparent);
       animation:spin 5s linear infinite}
  @keyframes spin{to{transform:rotate(360deg)}}
  .card{position:relative;border-radius:22px;background:rgba(7,7,18,.93);padding:26px 20px;text-align:center}
  .shield{width:74px;height:74px;margin:0 auto 10px;filter:drop-shadow(0 0 12px #19f3ff);animation:float 3s ease-in-out infinite}
  @keyframes float{50%{transform:translateY(-6px)}}
  .glitch{position:relative;display:inline-block;font-size:32px;font-weight:900;letter-spacing:4px;color:#fff}
  .glitch::before,.glitch::after{content:attr(data-t);position:absolute;left:0;top:0;width:100%}
  .glitch::before{color:#ff2e93;clip-path:inset(0 0 55% 0);animation:g1 2.2s infinite linear alternate-reverse}
  .glitch::after{color:#19f3ff;clip-path:inset(55% 0 0 0);animation:g2 1.8s infinite linear alternate-reverse}
  @keyframes g1{0%{transform:translate(0)}20%{transform:translate(-3px,1px)}40%{transform:translate(3px,-1px)}
                60%{transform:translate(-2px,0)}80%{transform:translate(2px,1px)}100%{transform:translate(0)}}
  @keyframes g2{0%{transform:translate(0)}25%{transform:translate(3px,-1px)}50%{transform:translate(-3px,1px)}
                75%{transform:translate(2px,0)}100%{transform:translate(0)}}
  .sub{margin:8px 0 18px;font-size:12px;letter-spacing:7px;color:#19f3ff}
  .chips{display:flex;gap:10px;margin-bottom:16px}
  .chip{flex:1;padding:10px;border-radius:12px;border:1px solid #19f3ff33;background:#19f3ff0d;font-size:11px;text-align:left;color:#8fa6c8}
  .chip b{display:block;margin-top:4px;font-size:13px;color:#fff}
  .dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#2dff8a;margin-right:6px;
       box-shadow:0 0 8px #2dff8a;animation:pulse 1.4s infinite}
  @keyframes pulse{50%{opacity:.25}}
  .msg{font-size:13px;line-height:1.6;color:#b8c7e6;margin:0 0 16px}
  #term{min-height:104px;text-align:left;font-size:12px;line-height:1.9;padding:12px;border-radius:12px;
        background:#020208;border:1px solid #ffffff14;margin-bottom:16px}
  #term .p{color:#8a4dff}
  #term b.ok{color:#2dff8a}#term b.warn{color:#ffd24a}#term b.bad{color:#ff3b6b}
  .cur{display:inline-block;width:8px;height:14px;background:#19f3ff;vertical-align:middle;animation:pulse 1s infinite}
  .label{text-align:left;font-size:10px;letter-spacing:4px;color:#6f84a8;margin-bottom:6px}
  pre{margin:0 0 14px;text-align:left;white-space:pre-wrap;word-break:break-all;font-size:12.5px;
      padding:14px;border-radius:12px;background:#020208;border:1px solid #19f3ff44;color:#7df9ff;font-family:inherit}
  button{width:100%;padding:16px;border:0;border-radius:14px;font-family:inherit;font-weight:800;
         letter-spacing:3px;font-size:14px;color:#05050c;cursor:pointer;
         background:linear-gradient(90deg,#19f3ff,#8a4dff,#ff2e93);background-size:200% 100%;
         animation:slide 4s linear infinite;box-shadow:0 0 24px #19f3ff55}
  button:active{transform:scale(.98)}
  @keyframes slide{to{background-position:200% 0}}
  .foot{margin-top:16px;font-size:10px;letter-spacing:3px;color:#5a6b8c}
</style></head>
<body>
<canvas id="bg"></canvas>
<div class="frame"><div class="card">
  <svg class="shield" viewBox="0 0 64 64" fill="none">
    <path d="M32 4 8 13v17c0 15 10 26 24 30 14-4 24-15 24-30V13L32 4Z" stroke="#19f3ff" stroke-width="2.5" fill="#19f3ff14"/>
    <rect x="22" y="29" width="20" height="15" rx="3" fill="#8a4dff"/>
    <path d="M25 29v-5a7 7 0 0 1 14 0v5" stroke="#ff2e93" stroke-width="3" stroke-linecap="round"/>
    <circle cx="32" cy="36" r="2.5" fill="#05050c"/>
  </svg>
  <div class="glitch" data-t="ACCESS DENIED">ACCESS DENIED</div>
  <div class="sub">PROTECTED SCRIPT</div>

  <div class="chips">
    <div class="chip">SERVER<b><span class="dot"></span>ONLINE</b></div>
    <div class="chip">SHIELD<b><span class="dot"></span>ACTIVE</b></div>
  </div>

  <p class="msg">__MESSAGE__</p>

  <div id="term"></div>

  <div class="label">SCRIPT ENDPOINT</div>
  <pre id="code">loadstring(game:HttpGet("__ENDPOINT__"))()</pre>
  <button id="copy">COPY SCRIPT</button>
  <div class="foot">__FOOTER__</div>
</div></div>

<script>
  /* matrix rain */
  var c = document.getElementById('bg'), x = c.getContext('2d'), cols, drops;
  var chars = '01ABCDEF<>/[]#$%&*+'.split('');
  function init(){
    c.width = innerWidth; c.height = innerHeight;
    cols = Math.floor(c.width / 16);
    drops = [];
    for (var i = 0; i < cols; i++) drops.push(Math.random() * -50);
  }
  init(); addEventListener('resize', init);
  setInterval(function(){
    x.fillStyle = 'rgba(5,5,12,.09)'; x.fillRect(0, 0, c.width, c.height);
    x.fillStyle = 'rgba(25,243,255,.35)'; x.font = '14px monospace';
    for (var i = 0; i < cols; i++){
      x.fillText(chars[Math.floor(Math.random() * chars.length)], i * 16, drops[i] * 16);
      if (drops[i] * 16 > c.height && Math.random() > .975) drops[i] = 0;
      drops[i]++;
    }
  }, 50);

  /* typing terminal */
  var lines = [
    ['connecting to server', 'OK', 'ok'],
    ['scanning request', 'BROWSER', 'warn'],
    ['source code', 'ENCRYPTED', 'ok'],
    ['access', 'DENIED', 'bad']
  ];
  var term = document.getElementById('term'), li = 0;
  function nextLine(){
    if (li >= lines.length){ term.insertAdjacentHTML('beforeend', '<span class="p">&gt;</span> <span class="cur"></span>'); return; }
    var l = lines[li++], d = document.createElement('div');
    d.innerHTML = '<span class="p">&gt;</span> ' + l[0] + ' ... <b class="' + l[2] + '">' + l[1] + '</b>';
    term.appendChild(d);
    setTimeout(nextLine, 700);
  }
  setTimeout(nextLine, 500);

  /* copy button */
  function fallback(t){
    var a = document.createElement('textarea'); a.value = t; document.body.appendChild(a);
    a.select(); try { document.execCommand('copy'); } catch (e) {} a.remove();
  }
  var btn = document.getElementById('copy');
  btn.addEventListener('click', function(){
    var t = document.getElementById('code').innerText;
    function done(){ btn.textContent = 'COPIED'; setTimeout(function(){ btn.textContent = 'COPY SCRIPT'; }, 1500); }
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(t).then(done, function(){ fallback(t); done(); });
    } else { fallback(t); done(); }
  });
</script>
</body></html>"""

BLOCKED_UA = ("curl", "wget", "python", "requests", "httpx", "postman",
              "insomnia", "httpie", "axios", "node-fetch", "go-http",
              "java", "okhttp", "scrapy", "bot", "spider")


def looks_like_browser(req) -> bool:
    h = req.headers
    if any(k.lower().startswith("sec-fetch-") for k in h.keys()):
        return True
    if "text/html" in h.get("Accept", ""):
        return True
    ua = h.get("User-Agent", "").lower()
    return any(bad in ua for bad in BLOCKED_UA)


def page() -> Response:
    footer = BRAND + (f"  |  by {DEV}" if DEV else "")
    html = (PAGE.replace("__MESSAGE__", escape(MESSAGE))
                .replace("__BRAND__", escape(BRAND))
                .replace("__FOOTER__", escape(footer.upper()))
                .replace("__ENDPOINT__", escape(f"{BASE_URL}/load")))
    resp = Response(html, mimetype="text/html")
    resp.headers["Cache-Control"] = "no-store"
    resp.headers["X-Robots-Tag"] = "noindex"
    return resp


def load_payload() -> str:
    try:
        req = urllib.request.Request(
            PROTECTED_LOADER,
            headers={"User-Agent": "Roblox/WinInet"}
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.read().decode("utf-8")
    except Exception as e:
        return f"-- Failed to load protected script: {e}"


@app.route("/load")
def load():
    if looks_like_browser(request):
        return page()
    resp = Response(load_payload(), mimetype="text/plain")
    resp.headers["Cache-Control"] = "no-store"
    return resp


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def catch_all(path):
    return page()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
