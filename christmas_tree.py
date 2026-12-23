
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Merry Christmas</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Noto+Serif+SC:wght@400;500;600;700&display=swap" rel="stylesheet">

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
    position: relative;
    background:
        radial-gradient(ellipse at 50% 38%, #174c50 0%, transparent 55%),
        linear-gradient(180deg, #071c2a 0%, #0b3038 55%, #102e35 100%);
    font-family: "Noto Serif SC", serif;
    color: #f9e8c4;
}

.scene {
    position: relative;
    width: 100%;
    height: 100vh;
    min-height: 600px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.title {
    z-index: 3;
    margin-top: 35px;
    text-align: center;
    font-family: "Great Vibes", cursive;
    font-size: clamp(48px, 8vw, 76px);
    font-weight: normal;
    color: #f7dca1;
    letter-spacing: 2px;
}

.subtitle {
    z-index: 3;
    margin-top: 2px;
    font-size: clamp(15px, 2.5vw, 19px);
    letter-spacing: 5px;
    color: #e8d9b8;
}

.tree-container {
    position: relative;
    z-index: 2;
    width: min(440px, 92vw);
    height: min(600px, 68vh);
    min-height: 390px;
    margin-top: 8px;
}

.tree-container svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}

.snow-ground {
    fill: #e8e7d8;
    opacity: 0.9;
}

.snow {
    position: absolute;
    top: -15px;
    border-radius: 50%;
    background: #fff;
    opacity: 0.75;
    pointer-events: none;
    animation: snowFall linear infinite;
}

@keyframes snowFall {
    0% {
        transform: translateY(-10px) translateX(0);
    }
    100% {
        transform: translateY(110vh) translateX(35px);
    }
}

/* 祝福语 */
.wish {
    position: absolute;
    z-index: 5;
    top: -65px;
    white-space: nowrap;
    pointer-events: none;
    font-family: "Great Vibes", "Noto Serif SC", cursive, serif;
    font-size: clamp(24px, 3.8vw, 31px);
    font-weight: 500;
    line-height: 1.5;
    color: #f7e5bc;
    text-shadow: none;
    will-change: transform;
    animation: wishFall linear forwards;
}

.wish.chinese {
    font-family: "Noto Serif SC", serif;
    font-size: clamp(19px, 3vw, 25px);
    letter-spacing: 1px;
}

@keyframes wishFall {
    from {
        transform: translateY(-70px);
    }
    to {
        transform: translateY(calc(100vh + 100px));
    }
}

@media (max-width: 600px) {
    .title {
        margin-top: 28px;
    }

    .subtitle {
        letter-spacing: 3px;
    }

    .tree-container {
        margin-top: 22px;
        height: 60vh;
    }

    .wish {
        font-size: 25px;
    }

    .wish.chinese {
        font-size: 20px;
    }
}
</style>
</head>

<body>
<div class="scene">

    <div class="title">Merry Christmas</div>
    <div class="subtitle">愿所有美好如约而至 ✨</div>

    <div class="tree-container">
        <svg viewBox="0 0 440 600" xmlns="http://www.w3.org/2000/svg">

            <defs>
                <linearGradient id="treeGreen" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#397d59"/>
                    <stop offset="45%" stop-color="#15543e"/>
                    <stop offset="100%" stop-color="#07382f"/>
                </linearGradient>

                <linearGradient id="branchGreen" x1="0" y1="0" x2="0.8" y2="1">
                    <stop offset="0%" stop-color="#438b61"/>
                    <stop offset="100%" stop-color="#0b4635"/>
                </linearGradient>

                <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#fff1bd"/>
                    <stop offset="50%" stop-color="#d9a94f"/>
                    <stop offset="100%" stop-color="#a9782c"/>
                </linearGradient>

                <radialGradient id="redBall">
                    <stop offset="0%" stop-color="#ffb4a0"/>
                    <stop offset="45%" stop-color="#d94c42"/>
                    <stop offset="100%" stop-color="#761b25"/>
                </radialGradient>

                <radialGradient id="goldBall">
                    <stop offset="0%" stop-color="#fff4cb"/>
                    <stop offset="55%" stop-color="#e6bd68"/>
                    <stop offset="100%" stop-color="#9e692b"/>
                </radialGradient>

                <filter id="softShadow" x="-50%" y="-50%" width="200%" height="200%">
                    <feGaussianBlur stdDeviation="4"/>
                </filter>
            </defs>

            <!-- 星星 -->
            <path d="M220 10 L230 34 L255 36 L236 53 L242 78 L220 65 L198 78 L204 53 L185 36 L210 34 Z"
                  fill="url(#gold)" stroke="#fff0be" stroke-width="1.5"/>
            <circle cx="216" cy="38" r="3" fill="#fff8dc"/>

            <!-- 树干 -->
            <path d="M194 422 L246 422 L253 515 L187 515 Z"
                  fill="#754a2b"/>
            <path d="M205 430 L219 430 L216 510 L202 510 Z"
                  fill="#a66d3e" opacity="0.55"/>

            <!-- 树体整体轮廓 -->
            <path d="
                M220 45
                C205 85 190 112 175 143
                C153 175 126 210 91 245
                C120 239 143 235 158 232
                C130 274 98 310 58 347
                C100 338 135 329 157 323
                C123 367 91 401 45 442
                C107 430 156 418 191 407
                L220 450
                L249 407
                C284 418 333 430 395 442
                C349 401 317 367 283 323
                C305 329 340 338 382 347
                C342 310 310 274 282 232
                C297 235 320 239 349 245
                C314 210 287 175 265 143
                C250 112 235 85 220 45 Z"
                fill="url(#treeGreen)" stroke="#6da77a" stroke-width="2"/>

            <!-- 树枝层次 -->
            <path d="M220 65 C200 115 175 155 125 207
                     C166 196 198 178 220 153
                     C242 178 274 196 315 207
                     C265 155 240 115 220 65Z"
                  fill="url(#branchGreen)"/>

            <path d="M220 145 C193 199 158 237 93 290
                     C145 278 188 255 220 223
                     C252 255 295 278 347 290
                     C282 237 247 199 220 145Z"
                  fill="url(#branchGreen)"/>

            <path d="M220 225 C185 281 145 325 65 387
                     C130 376 184 345 220 308
                     C256 345 310 376 375 387
                     C295 325 255 281 220 225Z"
                  fill="url(#branchGreen)"/>

            <path d="M220 305 C185 354 147 392 53 438
                     C121 431 180 412 220 378
                     C260 412 319 431 387 438
                     C293 392 255 354 220 305Z"
                  fill="url(#branchGreen)"/>

            <!-- 树枝上的细节 -->
            <g fill="none" stroke="#75a77a" stroke-width="2" opacity="0.55">
                <path d="M220 91 Q195 150 140 190"/>
                <path d="M220 91 Q245 150 300 190"/>
                <path d="M220 173 Q177 240 110 276"/>
                <path d="M220 173 Q263 240 330 276"/>
                <path d="M220 252 Q160 332 82 374"/>
                <path d="M220 252 Q280 332 358 374"/>
                <path d="M220 333 Q150 411 70 425"/>
                <path d="M220 333 Q290 411 370 425"/>
            </g>

            <!-- 金色丝带 -->
            <path d="M173 180 Q220 215 270 185
                     M115 290 Q220 330 325 290
                     M85 386 Q220 430 355 386"
                  fill="none" stroke="url(#gold)" stroke-width="4"
                  stroke-linecap="round" opacity="0.9"/>

            <!-- 彩灯 -->
            <g fill="#ffe7a1">
                <circle cx="203" cy="115" r="4"/>
                <circle cx="241" cy="139" r="3.5"/>
                <circle cx="170" cy="210" r="4"/>
                <circle cx="275" cy="224" r="4"/>
                <circle cx="130" cy="300" r="4"/>
                <circle cx="305" cy="318" r="4"/>
                <circle cx="190" cy="355" r="4"/>
                <circle cx="260" cy="390" r="4"/>
                <circle cx="115" cy="395" r="3.5"/>
                <circle cx="330" cy="400" r="3.5"/>
            </g>

            <!-- 红色装饰球 -->
            <g stroke="#f5d6a1" stroke-width="1">
                <circle cx="220" cy="125" r="10" fill="url(#redBall)"/>
                <circle cx="165" cy="230" r="11" fill="url(#redBall)"/>
                <circle cx="277" cy="255" r="10" fill="url(#redBall)"/>
                <circle cx="112" cy="340" r="11" fill="url(#redBall)"/>
                <circle cx="330" cy="350" r="11" fill="url(#redBall)"/>
                <circle cx="220" cy="390" r="12" fill="url(#redBall)"/>
            </g>

            <!-- 金色装饰球 -->
            <g stroke="#fff0c4" stroke-width="0.8">
                <circle cx="245" cy="185" r="8" fill="url(#goldBall)"/>
                <circle cx="190" cy="280" r="9" fill="url(#goldBall)"/>
                <circle cx="250" cy="320" r="8" fill="url(#goldBall)"/>
                <circle cx="165" cy="380" r="9" fill="url(#goldBall)"/>
                <circle cx="290" cy="410" r="8" fill="url(#goldBall)"/>
            </g>

            <!-- 小装饰 -->
            <g fill="#f6e9ce">
                <circle cx="200" cy="170" r="3"/>
                <circle cx="240" cy="240" r="3"/>
                <circle cx="150" cy="310" r="3"/>
                <circle cx="290" cy="370" r="3"/>
                <circle cx="220" cy="340" r="3"/>
            </g>

            <!-- 地面 -->
            <ellipse cx="220" cy="516" rx="155" ry="15"
                     fill="#e9eee7" opacity="0.85"/>

            <!-- 礼物盒 -->
            <g>
                <rect x="95" y="464" width="75" height="54" rx="3" fill="#a63839"/>
                <rect x="126" y="464" width="13" height="54" fill="#e9c57e"/>
                <rect x="90" y="458" width="85" height="12" rx="3" fill="#c94c47"/>
                <path d="M132 458 C105 438 104 426 120 430
                         C132 433 132 446 132 458
                         C145 433 161 427 164 438
                         C168 450 148 456 132 458Z"
                      fill="#e9c57e"/>

                <rect x="270" y="466" width="75" height="52" rx="3" fill="#1e6370"/>
                <rect x="300" y="466" width="13" height="52" fill="#e9c57e"/>
                <rect x="265" y="460" width="85" height="12" rx="3" fill="#347f86"/>
                <path d="M306 460 C282 440 280 429 296 432
                         C308 435 307 448 306 460
                         C319 435 337 430 340 441
                         C343 452 321 458 306 460Z"
                      fill="#e9c57e"/>

                <rect x="180" y="480" width="80" height="40" rx="3" fill="#d5a34e"/>
                <rect x="213" y="480" width="13" height="40" fill="#f7e5b4"/>
                <rect x="175" y="474" width="90" height="11" rx="3" fill="#e7bd70"/>
            </g>

        </svg>
    </div>
</div>

<script>
/* ---------- 飘雪效果 ---------- */
const snowCount = 65;

for (let i = 0; i < snowCount; i++) {
    const snow = document.createElement("div");
    snow.className = "snow";

    const size = Math.random() * 4 + 2;

    snow.style.width = size + "px";
    snow.style.height = size + "px";
    snow.style.left = Math.random() * 100 + "vw";
    snow.style.opacity = Math.random() * 0.6 + 0.25;
    snow.style.animationDuration = (Math.random() * 9 + 8) + "s";
    snow.style.animationDelay = (-Math.random() * 15) + "s";

    document.body.appendChild(snow);
}

/* ---------- 祝福语错峰下落 ---------- */

const wishes = [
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

const activeWishes = [];
const laneLastSpawn = [];

let previousWishIndex = -1;

/*
 * 根据屏幕宽度计算下落通道。
 * 手机通常只有一个通道，电脑则自动增加通道。
 */
function getLaneCount() {
    const width = window.innerWidth;

    if (width < 600) return 1;
    if (width < 900) return 2;
    if (width < 1250) return 3;

    return 4;
}

/* 获取一个尽量不重复的祝福语 */
function getRandomWish() {
    let index;

    do {
        index = Math.floor(Math.random() * wishes.length);
    } while (index === previousWishIndex && wishes.length > 1);

    previousWishIndex = index;
    return wishes[index];
}

/*
 * 每条通道独立计算出现时间。
 * 同一通道需要等待足够长的时间，
 * 保证前一条祝福已经下落一段距离。
 */
function chooseLane() {
    const count = getLaneCount();
    const now = Date.now();

    while (laneLastSpawn.length < count) {
        laneLastSpawn.push(0);
    }

    while (laneLastSpawn.length > count) {
        laneLastSpawn.pop();
    }

    const available = [];

    for (let i = 0; i < count; i++) {
        if (now - laneLastSpawn[i] >= 3000) {
            available.push(i);
        }
    }

    if (available.length === 0) {
        return -1;
    }

    /*
     * 优先选择等待时间最长的通道，
     * 避免祝福语集中在同一个位置。
     */
    available.sort((a, b) => laneLastSpawn[a] - laneLastSpawn[b]);

    const lane = available[0];
    laneLastSpawn[lane] = now;

    return lane;
}

/* 创建祝福语 */
function createWish() {
    const lane = chooseLane();

    if (lane === -1) {
        return;
    }

    const wish = document.createElement("div");
    const text = getRandomWish();

    wish.className = "wish";

    if (text !== "Merry Christmas") {
        wish.classList.add("chinese");
    }

    wish.textContent = text;

    const laneCount = getLaneCount();
    const laneWidth = window.innerWidth / laneCount;

    /*
     * 在通道中间显示文字。
     * 根据文字实际宽度限制左右位置，
     * 防止文字跑出屏幕。
     */
    wish.style.visibility = "hidden";
    wish.style.left = "0px";

    document.body.appendChild(wish);

    const wishWidth = wish.getBoundingClientRect().width;

    let center = laneWidth * (lane + 0.5);
    let left = center - wishWidth / 2;

    left = Math.max(8, Math.min(
        left,
        window.innerWidth - wishWidth - 8
    ));

    wish.style.left = left + "px";
    wish.style.visibility = "visible";

    /*
     * 下落时间略有不同，
     * 但不会让同一通道的祝福语追得太近。
     */
    const duration = 11 + Math.random() * 3;

    wish.style.animationDuration = duration + "s";

    const item = {
        element: wish,
        lane: lane
    };

    activeWishes.push(item);

    wish.addEventListener("animationend", () => {
        wish.remove();

        const index = activeWishes.indexOf(item);
        if (index !== -1) {
            activeWishes.splice(index, 1);
        }
    });
}

/*
 * 定时生成祝福语。
 * 每次间隔约 3.2 秒，
 * 同一通道还会额外检查冷却时间。
 */
function startWishes() {
    createWish();

    setInterval(() => {
        createWish();
    }, 3200);
}

startWishes();

/* 页面尺寸变化时，后续祝福自动适配 */
window.addEventListener("resize", () => {
    const count = getLaneCount();

    while (laneLastSpawn.length < count) {
        laneLastSpawn.push(0);
    }
});
</script>

</body>
</html>
"""


class ChristmasHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            content = HTML.encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(content)

        elif self.path == "/health":
            content = b"OK"

            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        elif self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()

        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        print(
            "[HTTP]",
            self.address_string(),
            format % args
        )


class ChristmasServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    port = int(os.environ.get("PORT", 10000))

    server = ChristmasServer(
        ("0.0.0.0", port),
        ChristmasHandler
    )

    print(f"Christmas Tree server running on port {port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Server stopping...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
