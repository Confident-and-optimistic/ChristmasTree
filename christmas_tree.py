
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<meta name="theme-color" content="#07151f">
<title>Merry Christmas 🎄</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Noto+Serif+SC:wght@500;600;700&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    width: 100%;
    min-height: 100vh;
    overflow: hidden;
    background:
        radial-gradient(ellipse at 50% 35%, #254b42 0%, transparent 48%),
        linear-gradient(180deg, #102c32 0%, #091c29 60%, #06121e 100%);
    color: white;
    font-family: "Noto Serif SC", serif;
    text-align: center;
}

h1 {
    padding-top: 28px;
    font-family: "Great Vibes", cursive;
    font-size: clamp(48px, 11vw, 76px);
    font-weight: normal;
    color: #f6dfaa;
    letter-spacing: 3px;
    text-shadow: 0 2px 12px rgba(255, 211, 126, .2);
    animation: titleGlow 3s infinite alternate;
}

.subtitle {
    margin-top: 0;
    color: #e7dfc9;
    font-size: 14px;
    letter-spacing: 5px;
}

@keyframes titleGlow {
    from { opacity: .85; }
    to { opacity: 1; }
}

/* 圣诞树舞台 */
.scene {
    position: relative;
    height: min(69vh, 590px);
    min-height: 380px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.tree-svg {
    position: relative;
    width: min(88vw, 430px);
    height: auto;
    max-height: 570px;
    overflow: visible;
    animation: treeAppear 2s ease-out both;
}

@keyframes treeAppear {
    from {
        opacity: 0;
        transform: translateY(18px) scale(.94);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

/* 树顶星星 */
.top-star {
    transform-box: fill-box;
    transform-origin: center;
    animation: starTwinkle 2s ease-in-out infinite alternate;
}

@keyframes starTwinkle {
    from { opacity: .85; }
    to { opacity: 1; }
}

/* 彩灯 */
.bulb {
    animation: bulbBlink 1.8s ease-in-out infinite alternate;
}

.bulb:nth-of-type(2n) {
    animation-delay: .6s;
}

.bulb:nth-of-type(3n) {
    animation-delay: 1.1s;
}

@keyframes bulbBlink {
    from { opacity: .55; }
    to { opacity: 1; }
}

/* 飘雪 */
.snow {
    position: fixed;
    top: -25px;
    color: #fff;
    pointer-events: none;
    z-index: 20;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    to {
        transform: translate3d(45px, 110vh, 0) rotate(360deg);
    }
}

/* 飘落祝福文字 */
.falling-wish {
    position: fixed;
    top: -70px;
    left: 0;
    z-index: 30;
    pointer-events: none;
    white-space: nowrap;
    font-family: "Great Vibes", "Noto Serif SC", cursive, serif;
    font-size: 30px;
    font-weight: 600;
    letter-spacing: 1px;
    text-shadow: none;
    animation: wishFall linear forwards;
}

@keyframes wishFall {
    0% {
        transform: translate3d(0, 0, 0) rotate(-5deg);
        opacity: 0;
    }
    10% { opacity: 1; }
    50% {
        transform: translate3d(30px, 50vh, 0) rotate(3deg);
    }
    90% { opacity: 1; }
    100% {
        transform: translate3d(-15px, 110vh, 0) rotate(5deg);
        opacity: 0;
    }
}

/* 手机适配 */
@media(max-width: 600px) {
    h1 {
        padding-top: 22px;
        font-size: 54px;
    }

    .subtitle {
        font-size: 12px;
        letter-spacing: 3px;
    }

    .tree-svg {
        width: min(96vw, 390px);
    }

    .falling-wish {
        font-size: 25px;
    }
}

@media(max-height: 650px) {
    h1 { padding-top: 10px; }
    .scene { height: 66vh; min-height: 320px; }
    .tree-svg { width: min(75vw, 350px); }
}

</style>
</head>

<body>

<h1>Merry Christmas</h1>
<div class="subtitle">愿所有美好如约而至 ✨</div>

<div class="scene">

<svg class="tree-svg" viewBox="0 0 420 570"
     xmlns="http://www.w3.org/2000/svg">

<defs>
    <linearGradient id="leaf1" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#39845c"/>
        <stop offset="45%" stop-color="#176443"/>
        <stop offset="100%" stop-color="#073b2d"/>
    </linearGradient>

    <linearGradient id="leaf2" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#317e52"/>
        <stop offset="55%" stop-color="#105638"/>
        <stop offset="100%" stop-color="#073a2b"/>
    </linearGradient>

    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#fff0b3"/>
        <stop offset="50%" stop-color="#e8b957"/>
        <stop offset="100%" stop-color="#a66b28"/>
    </linearGradient>

    <linearGradient id="red" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ff9b8e"/>
        <stop offset="45%" stop-color="#c83c4a"/>
        <stop offset="100%" stop-color="#751d32"/>
    </linearGradient>

    <linearGradient id="white" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#ffffff"/>
        <stop offset="55%" stop-color="#e9e0c8"/>
        <stop offset="100%" stop-color="#aaa18c"/>
    </linearGradient>

    <radialGradient id="lightGold">
        <stop offset="0%" stop-color="#fffbdc"/>
        <stop offset="100%" stop-color="#eabf61"/>
    </radialGradient>

    <filter id="softGlow">
        <feGaussianBlur stdDeviation="3" result="blur"/>
        <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
        </feMerge>
    </filter>
</defs>

<!-- 树干 -->
<rect x="188" y="430" width="44" height="75"
      rx="5" fill="#75452b"/>
<path d="M190 438 L230 438 M190 455 L230 455"
      stroke="#a16b43" stroke-width="3" opacity=".5"/>

<!-- 树体：多层枝叶 -->
<path d="M210 32
L173 113 L191 108 L140 184
L165 177 L112 258 L143 249
L77 346 L145 326 L106 391
L180 370 L210 400 L240 370
L314 391 L275 326 L343 346
L277 249 L308 258 L255 177
L280 184 L229 108 L247 113 Z"
fill="url(#leaf1)" stroke="#4d9a6b" stroke-width="2"/>

<path d="M210 95
L157 189 L183 177 L119 276
L158 259 L96 348 L171 318
L142 383 L210 401 L278 383
L249 318 L324 348 L262 259
L301 276 L237 177 L263 189 Z"
fill="url(#leaf2)" opacity=".94"/>

<!-- 枝叶纹理 -->
<g fill="none" stroke="#69a87b" stroke-width="2" opacity=".35">
    <path d="M210 54 L185 121 L210 111"/>
    <path d="M210 112 L158 204 L202 184"/>
    <path d="M210 166 L130 287 L195 257"/>
    <path d="M210 218 L104 350 L191 313"/>
    <path d="M210 278 L151 373 L207 352"/>
    <path d="M210 55 L235 121 L210 111"/>
    <path d="M210 112 L262 204 L218 184"/>
    <path d="M210 166 L290 287 L225 257"/>
    <path d="M210 218 L316 350 L229 313"/>
    <path d="M210 278 L269 373 L213 352"/>
</g>

<!-- 金色丝带 -->
<g fill="none" stroke="url(#gold)" stroke-width="5"
   stroke-linecap="round">
    <path d="M175 147 Q235 165 180 210
             Q120 260 198 285
             Q280 310 190 355"/>
    <path d="M245 147 Q185 165 240 210
             Q300 260 222 285
             Q140 310 230 355"
          opacity=".7"/>
</g>

<!-- 丝带高光 -->
<g fill="none" stroke="#fff0bd" stroke-width="1.4" opacity=".65">
    <path d="M175 147 Q235 165 180 210"/>
    <path d="M245 147 Q185 165 240 210"/>
</g>

<!-- 星星 -->
<path class="top-star"
      d="M210 4 L220 29 L247 30 L226 47
         L234 73 L210 58 L186 73 L194 47
         L173 30 L200 29 Z"
      fill="url(#gold)" stroke="#fff0bd" stroke-width="2"
      filter="url(#softGlow)"/>

<circle cx="210" cy="39" r="5" fill="#fff8d8"/>

<!-- 挂饰：金色 -->
<g stroke="#f6d68b" stroke-width="1.5">
    <circle cx="180" cy="157" r="10" fill="url(#gold)"/>
    <circle cx="245" cy="196" r="11" fill="url(#gold)"/>
    <circle cx="148" cy="275" r="12" fill="url(#gold)"/>
    <circle cx="271" cy="302" r="11" fill="url(#gold)"/>
    <circle cx="205" cy="348" r="12" fill="url(#gold)"/>
</g>

<!-- 挂饰：红色 -->
<g stroke="#ffb4a5" stroke-width="1.5">
    <circle cx="231" cy="129" r="10" fill="url(#red)"/>
    <circle cx="197" cy="235" r="12" fill="url(#red)"/>
    <circle cx="302" cy="260" r="10" fill="url(#red)"/>
    <circle cx="115" cy="338" r="10" fill="url(#red)"/>
    <circle cx="250" cy="373" r="9" fill="url(#red)"/>
</g>

<!-- 挂饰：珍珠白 -->
<g stroke="#fff7df" stroke-width="1">
    <circle cx="205" cy="100" r="7" fill="url(#white)"/>
    <circle cx="160" cy="220" r="8" fill="url(#white)"/>
    <circle cx="266" cy="237" r="8" fill="url(#white)"/>
    <circle cx="178" cy="317" r="7" fill="url(#white)"/>
    <circle cx="291" cy="345" r="7" fill="url(#white)"/>
</g>

<!-- 小彩灯 -->
<g class="bulb" fill="#ffe8a1" filter="url(#softGlow)">
    <circle cx="190" cy="130" r="3"/>
    <circle cx="235" cy="158" r="3"/>
    <circle cx="145" cy="244" r="3"/>
    <circle cx="275" cy="270" r="3"/>
    <circle cx="185" cy="290" r="3"/>
    <circle cx="235" cy="330" r="3"/>
    <circle cx="125" cy="320" r="3"/>
    <circle cx="300" cy="365" r="3"/>
</g>

<g class="bulb" fill="#fff4c9">
    <circle cx="218" cy="180" r="3"/>
    <circle cx="165" cy="300" r="3"/>
    <circle cx="260" cy="340" r="3"/>
    <circle cx="205" cy="385" r="3"/>
</g>

<!-- 树下雪地 -->
<ellipse cx="210" cy="505" rx="155" ry="17"
         fill="#e8eee8" opacity=".85"/>
<ellipse cx="210" cy="505" rx="110" ry="9"
         fill="#ffffff" opacity=".65"/>

<!-- 礼物盒 -->
<g>
    <rect x="75" y="449" width="66" height="53"
          rx="4" fill="#a92e43"/>
    <rect x="101" y="449" width="13" height="53"
          fill="url(#gold)"/>
    <rect x="68" y="443" width="80" height="12"
          rx="3" fill="#d84b59"/>
    <path d="M107 443 C80 418 72 442 107 448
             C140 416 139 442 107 448"
          fill="none" stroke="#f2ce80" stroke-width="5"/>

    <rect x="273" y="459" width="68" height="43"
          rx="4" fill="#276b52"/>
    <rect x="300" y="459" width="12" height="43"
          fill="#e8bd65"/>
    <rect x="267" y="453" width="80" height="12"
          rx="3" fill="#368666"/>
    <path d="M306 453 C280 429 275 452 306 458
             C337 428 337 452 306 458"
          fill="none" stroke="#f3d38b" stroke-width="5"/>
</g>

</svg>

</div>

<script>
/* 圣诞雪花 */
for (let i = 0; i < 65; i++) {
    const snow = document.createElement("div");
    snow.className = "snow";
    snow.textContent = "❄";

    snow.style.left = Math.random() * 100 + "vw";
    snow.style.fontSize = (8 + Math.random() * 15) + "px";
    snow.style.opacity = 0.3 + Math.random() * 0.7;
    snow.style.animationDuration = (6 + Math.random() * 10) + "s";
    snow.style.animationDelay = (-Math.random() * 12) + "s";

    document.body.appendChild(snow);
}

/* 飘落祝福语 */
const fallingWishes = [
    "Merry Christmas",
    "圣诞快乐",
    "愿你平安喜乐",
    "愿所有美好如约而至",
    "愿你所念皆如愿",
    "愿新的一年万事胜意",
    "愿温暖常伴左右",
    "愿每天都有好心情",
    "幸福快乐每一天",
    "愿你的梦想都能实现",
    "愿好运一直陪伴着你",
    "冬日温暖，岁岁平安",
    "愿你被这个世界温柔以待"
];

const wishColors = [
    "#ffe6a0",
    "#fff8e7",
    "#e8b7a0",
    "#f4d58d",
    "#f5c6cb"
];

function createFallingWish() {
    const item = document.createElement("div");
    item.className = "falling-wish";

    item.textContent =
        fallingWishes[Math.floor(Math.random() * fallingWishes.length)];

    item.style.left = Math.random() * 75 + "vw";

    item.style.color =
        wishColors[Math.floor(Math.random() * wishColors.length)];

    item.style.fontSize = (26 + Math.random() * 12) + "px";
    item.style.animationDuration = (8 + Math.random() * 5) + "s";

    document.body.appendChild(item);

    setTimeout(() => item.remove(), 14000);
}

createFallingWish();
setInterval(createFallingWish, 1200);
</script>

</body>
</html>
"""


class ChristmasHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if self.path not in ("/", "/index.html", "/health"):
            self.send_error(404, "Page Not Found")
            return

        if self.path == "/health":
            body = b"OK"
            content_type = "text/plain; charset=utf-8"
        else:
            body = HTML.encode("utf-8")
            content_type = "text/html; charset=utf-8"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("[HTTP]", format % args)


class ChristmasServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ChristmasServer(("0.0.0.0", port), ChristmasHandler)

    print("=" * 45)
    print("Christmas Tree Server Started!")
    print(f"Port: {port}")
    print("Health check: /health")
    print("=" * 45)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Server stopping...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
