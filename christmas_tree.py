
import os
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<meta name="theme-color" content="#07151f">
<title>圣诞快乐 🎄</title>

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
    background: radial-gradient(
        ellipse at 50% 40%,
        #174238 0%,
        #0b2530 45%,
        #06121e 100%
    );
    color: white;
    font-family: "Microsoft YaHei", sans-serif;
    text-align: center;
}

h1 {
    padding-top: 35px;
    font-size: clamp(28px, 8vw, 46px);
    color: #ffe6a0;
    letter-spacing: 5px;
    text-shadow: 0 0 15px gold, 0 0 30px orange;
    animation: titleGlow 2s infinite alternate;
}

.subtitle {
    margin-top: 12px;
    color: #d8e8dc;
    font-size: 14px;
    letter-spacing: 4px;
}

@keyframes titleGlow {
    from {
        opacity: .8;
    }
    to {
        opacity: 1;
        text-shadow: 0 0 25px gold, 0 0 45px orange;
    }
}

/* 圣诞树区域 */
.scene {
    position: relative;
    height: min(67vh, 540px);
    min-height: 380px;
    display: flex;
    justify-content: center;
    align-items: center;
}

.tree {
    position: relative;
    width: 300px;
    height: 410px;
    transform: scale(.9);
}

.layer {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    width: 0;
    height: 0;
    border-left: var(--w) solid transparent;
    border-right: var(--w) solid transparent;
    border-bottom: var(--h) solid var(--color);
    filter: drop-shadow(0 0 7px #16834d);
}

.l1 {
    top: 20px;
    --w: 48px;
    --h: 105px;
    --color: #18834c;
}

.l2 {
    top: 78px;
    --w: 83px;
    --h: 135px;
    --color: #126c41;
}

.l3 {
    top: 145px;
    --w: 118px;
    --h: 150px;
    --color: #105b39;
}

.l4 {
    top: 220px;
    --w: 151px;
    --h: 155px;
    --color: #0b4932;
}

/* 树顶星星 */
.star {
    position: absolute;
    top: -32px;
    left: 50%;
    transform: translateX(-50%);
    color: #ffe66b;
    font-size: 55px;
    z-index: 10;
    animation: starGlow 1.3s infinite alternate;
}

@keyframes starGlow {
    from {
        filter: drop-shadow(0 0 5px gold);
        transform: translateX(-50%) scale(.9);
    }
    to {
        filter: drop-shadow(0 0 25px yellow);
        transform: translateX(-50%) scale(1.1);
    }
}

/* 树干 */
.trunk {
    position: absolute;
    top: 365px;
    left: 132px;
    width: 36px;
    height: 45px;
    background: linear-gradient(90deg, #63351e, #a56a3e, #63351e);
    border-radius: 4px;
}

/* 彩灯 */
.light {
    position: absolute;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    z-index: 5;
    box-shadow: 0 0 13px currentColor;
    animation: blink 1s infinite alternate;
}

@keyframes blink {
    from {
        opacity: .3;
        transform: scale(.7);
    }
    to {
        opacity: 1;
        transform: scale(1.4);
    }
}

/* 圣诞礼物 */
.gift {
    position: absolute;
    bottom: -5px;
    width: 48px;
    height: 43px;
    border: 2px solid #ffe29a;
    border-radius: 3px;
    background: #c82e43;
    z-index: 8;
}

.gift::before {
    content: "";
    position: absolute;
    left: 18px;
    top: 0;
    width: 7px;
    height: 100%;
    background: #ffd66d;
}

.g1 {
    left: 15px;
}

.g2 {
    right: 15px;
    background: #27835d;
    transform: scale(1.15);
}

.g3 {
    left: 125px;
    bottom: -15px;
    background: #d69c32;
    transform: scale(.8);
}

/* 飘雪 */
.snow {
    position: fixed;
    top: -25px;
    color: white;
    pointer-events: none;
    z-index: 20;
    animation: snowfall linear infinite;
}

@keyframes snowfall {
    to {
        transform: translate3d(45px, 110vh, 0) rotate(360deg);
    }
}

/* 从顶部飘落的祝福文字 */
.falling-wish {
    position: fixed;
    top: -50px;
    left: 0;
    z-index: 30;
    pointer-events: none;
    white-space: nowrap;
    font-weight: bold;
    text-shadow: 0 0 8px currentColor, 0 0 16px currentColor;
    animation: wishFall linear forwards;
}

@keyframes wishFall {
    0% {
        transform: translate3d(0, 0, 0) rotate(-8deg);
        opacity: 0;
    }
    10% {
        opacity: 1;
    }
    50% {
        transform: translate3d(35px, 50vh, 0) rotate(4deg);
    }
    90% {
        opacity: 1;
    }
    100% {
        transform: translate3d(-20px, 110vh, 0) rotate(8deg);
        opacity: 0;
    }
}

/* 中间祝福 */
.message {
    position: absolute;
    bottom: 12%;
    left: 0;
    width: 100%;
    padding: 0 15px;
    color: #ffe8a4;
    font-size: 17px;
    letter-spacing: 2px;
    text-shadow: 0 0 12px gold;
    z-index: 25;
}

/* 按钮 */
button {
    position: absolute;
    bottom: 4%;
    left: 50%;
    transform: translateX(-50%);
    padding: 13px 28px;
    border: 1px solid #ffe6a0;
    border-radius: 30px;
    background: rgba(255,255,255,.1);
    color: #ffe6a0;
    font-size: 15px;
    white-space: nowrap;
    cursor: pointer;
    backdrop-filter: blur(8px);
    -webkit-tap-highlight-color: transparent;
    z-index: 40;
}

button:active {
    background: rgba(255,215,100,.25);
}

@media(max-height:650px) {
    h1 {
        padding-top: 15px;
    }

    .scene {
        height: 65vh;
        min-height: 340px;
    }

    .tree {
        transform: scale(.82);
    }

    .message {
        bottom: 11%;
    }
}

@media(max-width:360px) {
    .tree {
        transform: scale(.85);
    }

    h1 {
        letter-spacing: 2px;
    }

    .falling-wish {
        font-size: 12px !important;
    }
}

@media(prefers-reduced-motion: reduce) {
    .falling-wish,
    .snow {
        animation-duration: 15s;
    }
}
</style>
</head>

<body>

<h1>Merry Christmas</h1>
<div class="subtitle">愿所有美好如约而至 ✨</div>

<div class="scene">
    <div class="tree" id="tree">
        <div class="star">★</div>
        <div class="layer l1"></div>
        <div class="layer l2"></div>
        <div class="layer l3"></div>
        <div class="layer l4"></div>
        <div class="trunk"></div>
        <div class="gift g1"></div>
        <div class="gift g2"></div>
        <div class="gift g3"></div>
    </div>
</div>

<div class="message" id="message">
    愿你平安喜乐，圣诞快乐 ❤️
</div>

<button onclick="wish()">点击收获圣诞祝福</button>

<script>
const tree = document.getElementById("tree");

/* 生成圣诞树彩灯 */
const colors = [
    "#ffdf55",
    "#ff5270",
    "#55eaff",
    "#ffffff",
    "#ff9d35"
];

for (let i = 0; i < 48; i++) {
    const light = document.createElement("div");
    light.className = "light";

    const y = 55 + Math.random() * 300;
    const maxWidth = Math.min(145, (y - 10) * 0.42);
    const x = 150 + (Math.random() * 2 - 1) * maxWidth;

    const color = colors[i % colors.length];

    light.style.left = x + "px";
    light.style.top = y + "px";
    light.style.background = color;
    light.style.color = color;
    light.style.animationDelay = Math.random() * 2 + "s";
    light.style.animationDuration =
        (0.6 + Math.random() * 1.5) + "s";

    tree.appendChild(light);
}

/* 生成飘雪 */
for (let i = 0; i < 65; i++) {
    const snow = document.createElement("div");

    snow.className = "snow";
    snow.textContent = "❄";

    snow.style.left = Math.random() * 100 + "vw";
    snow.style.fontSize =
        (8 + Math.random() * 15) + "px";
    snow.style.opacity =
        0.3 + Math.random() * 0.7;
    snow.style.animationDuration =
        (5 + Math.random() * 10) + "s";
    snow.style.animationDelay =
        (-Math.random() * 12) + "s";

    document.body.appendChild(snow);
}

/* 点击按钮显示的祝福 */
const wishes = [
    "愿你所念皆如愿，所行皆坦途 ❤️",
    "新的一年，平安喜乐，万事胜意 ✨",
    "愿所有温柔与美好都奔向你 🎁",
    "愿你的每一天都闪闪发光 🌟",
    "Merry Christmas！永远开心快乐 🎄",
    "愿冬日的每一份温暖都属于你 ❤️"
];

function wish() {
    const message = document.getElementById("message");

    const index = Math.floor(
        Math.random() * wishes.length
    );

    message.innerText = wishes[index];
}

/* 从屏幕顶部飘落的祝福语 */
const fallingWishes = [
    "圣诞快乐 🎄",
    "愿你平安喜乐 ❤️",
    "愿所有美好如约而至 ✨",
    "愿你所念皆如愿 🎁",
    "新的一年万事胜意 🌟",
    "愿温暖常伴左右 ❤️",
    "Merry Christmas!",
    "愿每天都有好心情 ☀️",
    "幸福快乐每一天 🎅",
    "愿你的梦想都能实现 ⭐",
    "愿好运一直陪伴着你 💖",
    "冬日温暖，岁岁平安 ❄"
];

const wishColors = [
    "#ffe6a0",
    "#ff7185",
    "#ffffff",
    "#ffd700",
    "#ffb6c1"
];

function createFallingWish() {
    const item = document.createElement("div");

    item.className = "falling-wish";

    item.textContent =
        fallingWishes[
            Math.floor(Math.random() * fallingWishes.length)
        ];

    const color =
        wishColors[
            Math.floor(Math.random() * wishColors.length)
        ];

    item.style.left = Math.random() * 75 + "vw";
    item.style.color = color;

    item.style.fontSize =
        (13 + Math.random() * 9) + "px";

    item.style.animationDuration =
        (7 + Math.random() * 6) + "s";

    document.body.appendChild(item);

    setTimeout(() => {
        item.remove();
    }, 14000);
}

/* 每隔一段时间生成一条祝福 */
createFallingWish();
setInterval(createFallingWish, 900);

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

    server = ChristmasServer(
        ("0.0.0.0", port),
        ChristmasHandler
    )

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
