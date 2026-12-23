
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
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=LXGW+WenKai:wght@400;700&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    min-height: 100vh;
    overflow: hidden;
    position: relative;
    font-family: 'LXGW WenKai', sans-serif;
    background:
        radial-gradient(ellipse at 50% 40%, rgba(31, 91, 82, .45), transparent 55%),
        linear-gradient(145deg, #071c25, #102e35 48%, #071922);
    color: #fff4df;
}

.scene {
    min-height: 100vh;
    width: 100%;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    overflow: hidden;
    isolation: isolate;
}

.scene::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 15% 25%, rgba(255, 218, 157, .08), transparent 22%),
        radial-gradient(circle at 85% 35%, rgba(164, 215, 219, .08), transparent 25%);
    pointer-events: none;
    z-index: -1;
}

.header {
    position: relative;
    z-index: 3;
    text-align: center;
    padding: 27px 12px 0;
}

.title {
    font-family: 'Great Vibes', cursive;
    font-size: clamp(44px, 7vw, 76px);
    line-height: 1.15;
    font-weight: 400;
    color: #f8dfaa;
    text-shadow: 0 3px 18px rgba(255, 215, 143, .2);
}

.subtitle {
    margin-top: 5px;
    font-size: clamp(15px, 2.2vw, 21px);
    letter-spacing: 3px;
    color: #e7d8bd;
}

.tree-area {
    position: relative;
    width: min(92vw, 560px);
    height: min(72vh, 650px);
    min-height: 390px;
    margin-top: 4px;
    z-index: 2;
}

.tree-svg {
    width: 100%;
    height: 100%;
    overflow: visible;
    filter: drop-shadow(0 8px 20px rgba(0, 0, 0, .2));
}

.ground-glow {
    position: absolute;
    bottom: 7%;
    left: 50%;
    width: 78%;
    height: 35px;
    transform: translateX(-50%);
    border-radius: 50%;
    background: rgba(225, 197, 139, .13);
    filter: blur(18px);
}

.snow {
    position: absolute;
    top: -15px;
    border-radius: 50%;
    background: #fff;
    opacity: .75;
    pointer-events: none;
    z-index: 4;
    animation: snowFall linear infinite;
}

@keyframes snowFall {
    0% { transform: translate3d(0, -10px, 0); }
    100% { transform: translate3d(35px, 110vh, 0); }
}

/* 祝福语 */
.wish-layer {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
    z-index: 5;
}

.wish {
    position: absolute;
    top: -80px;
    width: max-content;
    max-width: 88vw;
    white-space: nowrap;
    text-align: center;
    opacity: 0;
    will-change: transform, opacity;
    transform: translateX(-50%);
    animation: wishFall linear forwards;
    user-select: none;
}

.wish.chinese {
    font-family: 'LXGW WenKai', sans-serif;
    font-weight: 700;
    letter-spacing: 1px;
}

.wish.english {
    font-family: 'Great Vibes', cursive;
    font-weight: 400;
    letter-spacing: .5px;
}

@keyframes wishFall {
    0% {
        transform: translate3d(calc(-50% - 15px), -5vh, 0) rotate(-3deg);
        opacity: 0;
    }
    8% {
        opacity: 1;
    }
    48% {
        transform: translate3d(calc(-50% + var(--sway)), 48vh, 0) rotate(2deg);
        opacity: 1;
    }
    88% {
        opacity: .95;
    }
    100% {
        transform: translate3d(calc(-50% + 12px), 112vh, 0) rotate(-2deg);
        opacity: 0;
    }
}

.footer {
    position: absolute;
    bottom: 17px;
    z-index: 3;
    font-size: 13px;
    letter-spacing: 2px;
    color: rgba(239, 222, 192, .55);
    text-align: center;
}

@media (max-width: 600px) {
    .header {
        padding-top: 24px;
    }

    .tree-area {
        width: 96vw;
        height: 66vh;
        min-height: 360px;
        margin-top: 15px;
    }

    .subtitle {
        letter-spacing: 1.5px;
    }

    .footer {
        bottom: 10px;
        font-size: 11px;
    }

    .wish {
        max-width: 94vw;
    }
}

@media (max-height: 650px) {
    .header {
        padding-top: 10px;
    }

    .title {
        font-size: 48px;
    }

    .tree-area {
        height: 68vh;
        min-height: 300px;
    }
}
</style>
</head>

<body>
<div class="scene">

    <div class="header">
        <div class="title">Merry Christmas</div>
        <div class="subtitle">愿所有美好如约而至 ✨</div>
    </div>

    <div class="tree-area">
        <div class="ground-glow"></div>

        <svg class="tree-svg" viewBox="0 0 500 620"
             xmlns="http://www.w3.org/2000/svg">

            <defs>
                <linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#367d61"/>
                    <stop offset="45%" stop-color="#176044"/>
                    <stop offset="100%" stop-color="#093b31"/>
                </linearGradient>

                <linearGradient id="leafLight" x1="0" y1="0" x2="1" y2="1">
                    <stop offset="0%" stop-color="#559675"/>
                    <stop offset="100%" stop-color="#174e3c"/>
                </linearGradient>

                <linearGradient id="trunk" x1="0" y1="0" x2="1" y2="0">
                    <stop offset="0%" stop-color="#70442b"/>
                    <stop offset="50%" stop-color="#b17a48"/>
                    <stop offset="100%" stop-color="#65402c"/>
                </linearGradient>

                <radialGradient id="gold">
                    <stop offset="0%" stop-color="#fff4c9"/>
                    <stop offset="55%" stop-color="#f4cf78"/>
                    <stop offset="100%" stop-color="#b77a31"/>
                </radialGradient>

                <radialGradient id="red">
                    <stop offset="0%" stop-color="#ffb2a0"/>
                    <stop offset="65%" stop-color="#c94743"/>
                    <stop offset="100%" stop-color="#7c2029"/>
                </radialGradient>

                <filter id="glow">
                    <feGaussianBlur stdDeviation="3" result="blur"/>
                    <feMerge>
                        <feMergeNode in="blur"/>
                        <feMergeNode in="SourceGraphic"/>
                    </feMerge>
                </filter>
            </defs>

            <!-- 树顶星星 -->
            <g transform="translate(250 43)" filter="url(#glow)">
                <path d="M0 -27 L7 -8 L27 -8 L11 4 L17 24 L0 12 L-17 24 L-11 4 L-27 -8 L-7 -8 Z"
                      fill="#f8d98e" stroke="#fff1c8" stroke-width="1.5"/>
                <circle cx="0" cy="0" r="5" fill="#fff8d8"/>
            </g>

            <!-- 树干 -->
            <path d="M222 426 L278 426 L289 510 Q250 523 211 510 Z"
                  fill="url(#trunk)"/>
            <path d="M239 438 L246 506" stroke="#d49b64"
                  stroke-width="3" opacity=".4"/>

            <!-- 连续树体 -->
            <path d="
                M250 76
                C235 105 221 128 201 151
                C216 145 227 142 238 140
                C214 174 187 203 151 230
                C174 224 190 220 207 217
                C172 256 134 288 91 319
                C124 311 151 305 177 300
                C136 349 91 383 48 414
                C109 404 158 400 199 394
                C181 416 160 435 140 450
                Q250 475 360 450
                C340 435 319 416 301 394
                C342 400 391 404 452 414
                C409 383 364 349 323 300
                C349 305 376 311 409 319
                C366 288 328 256 293 217
                C310 220 326 224 349 230
                C313 203 286 174 262 140
                C273 142 284 145 299 151
                C279 128 265 105 250 76 Z"
                fill="url(#leaf)" stroke="#4e9471" stroke-width="2"/>

            <!-- 树枝层次 -->
            <g fill="url(#leafLight)" stroke="#5b9b78" stroke-width="1.2">
                <path d="M250 88 Q224 130 190 151 Q223 148 250 128 Q277 148 310 151 Q276 130 250 88Z"/>
                <path d="M250 133 Q215 181 163 218 Q210 208 250 179 Q290 208 337 218 Q285 181 250 133Z"/>
                <path d="M250 190 Q197 247 126 297 Q191 282 250 246 Q309 282 374 297 Q303 247 250 190Z"/>
                <path d="M250 258 Q184 327 75 394 Q166 379 250 330 Q334 379 425 394 Q316 327 250 258Z"/>
                <path d="M250 330 Q198 387 119 442 Q191 448 250 419 Q309 448 381 442 Q302 387 250 330Z"/>
            </g>

            <!-- 树叶细节 -->
            <g fill="#80b18a" opacity=".55">
                <path d="M250 100 Q237 124 224 135 Q244 128 250 100Z"/>
                <path d="M250 155 Q225 188 194 207 Q229 196 250 155Z"/>
                <path d="M250 220 Q213 265 167 286 Q214 274 250 220Z"/>
                <path d="M250 290 Q201 345 128 379 Q204 360 250 290Z"/>
                <path d="M250 356 Q219 397 173 425 Q224 413 250 356Z"/>
            </g>

            <!-- 金色丝带 -->
            <g fill="none" stroke="#e6bd70" stroke-width="4"
               stroke-linecap="round" opacity=".9">
                <path d="M232 153 Q286 181 229 219 Q180 252 251 276"/>
                <path d="M251 276 Q320 303 247 344 Q182 378 252 409"/>
            </g>

            <g fill="none" stroke="#fff0bd" stroke-width="1.3" opacity=".7">
                <path d="M232 153 Q286 181 229 219 Q180 252 251 276"/>
                <path d="M251 276 Q320 303 247 344 Q182 378 252 409"/>
            </g>

            <!-- 彩灯 -->
            <g filter="url(#glow)">
                <g fill="#ffe8a2">
                    <circle cx="250" cy="121" r="4"/>
                    <circle cx="217" cy="175" r="4"/>
                    <circle cx="283" cy="197" r="4"/>
                    <circle cx="166" cy="271" r="4"/>
                    <circle cx="333" cy="279" r="4"/>
                    <circle cx="116" cy="369" r="4"/>
                    <circle cx="386" cy="372" r="4"/>
                    <circle cx="210" cy="389" r="4"/>
                    <circle cx="294" cy="405" r="4"/>
                </g>
                <g fill="#e8a4a0">
                    <circle cx="275" cy="143" r="3.5"/>
                    <circle cx="194" cy="229" r="3.5"/>
                    <circle cx="304" cy="248" r="3.5"/>
                    <circle cx="148" cy="329" r="3.5"/>
                    <circle cx="350" cy="346" r="3.5"/>
                </g>
                <g fill="#a9dce5">
                    <circle cx="229" cy="252" r="3.5"/>
                    <circle cx="272" cy="321" r="3.5"/>
                    <circle cx="184" cy="358" r="3.5"/>
                    <circle cx="319" cy="389" r="3.5"/>
                </g>
            </g>

            <!-- 圣诞球 -->
            <g>
                <circle cx="250" cy="174" r="10" fill="url(#gold)"/>
                <path d="M246 164 L254 164 L254 168 L246 168Z" fill="#e8c77c"/>

                <circle cx="193" cy="278" r="11" fill="url(#red)"/>
                <path d="M189 267 L197 267 L197 271 L189 271Z" fill="#e7c17a"/>

                <circle cx="306" cy="300" r="10" fill="url(#gold)"/>
                <path d="M302 290 L310 290 L310 294 L302 294Z" fill="#e7c17a"/>

                <circle cx="124" cy="370" r="10" fill="url(#gold)"/>
                <circle cx="377" cy="385" r="11" fill="url(#red)"/>
                <circle cx="246" cy="370" r="10" fill="url(#red)"/>
                <circle cx="329" cy="420" r="9" fill="url(#gold)"/>
            </g>

            <!-- 雪花装饰 -->
            <g fill="#f7f1df" opacity=".85">
                <circle cx="210" cy="115" r="2"/>
                <circle cx="289" cy="166" r="2"/>
                <circle cx="151" cy="245" r="2"/>
                <circle cx="355" cy="257" r="2"/>
                <circle cx="96" cy="348" r="2"/>
                <circle cx="404" cy="350" r="2"/>
                <circle cx="230" cy="310" r="2"/>
                <circle cx="275" cy="438" r="2"/>
            </g>

            <!-- 地面 -->
            <ellipse cx="250" cy="512" rx="190" ry="17"
                     fill="#dce8df" opacity=".15"/>
            <path d="M65 512 Q250 492 435 512"
                  fill="none" stroke="#dce8df" stroke-width="2" opacity=".5"/>

            <!-- 礼物盒 -->
            <g transform="translate(92 458)">
                <rect x="0" y="25" width="68" height="48" rx="4" fill="#a63e42"/>
                <rect x="29" y="25" width="11" height="48" fill="#e9c47a"/>
                <rect x="-3" y="18" width="74" height="12" rx="3" fill="#c85b53"/>
                <path d="M34 19 C5 -5 9 -10 25 1 Q35 9 34 19 C52 -8 69 -4 57 8 Q48 17 34 19Z" fill="#e9c47a"/>
                <path d="M12 40 L24 40 M12 49 L24 49" stroke="#efb6a0" stroke-width="2" opacity=".6"/>
            </g>

            <g transform="translate(340 464)">
                <rect x="0" y="22" width="70" height="48" rx="4" fill="#315d55"/>
                <rect x="29" y="22" width="12" height="48" fill="#e9c47a"/>
                <rect x="-3" y="15" width="76" height="12" rx="3" fill="#477b68"/>
                <path d="M35 16 C6 -8 12 -13 26 -1 Q35 6 35 16 C53 -11 69 -6 58 6 Q48 15 35 16Z" fill="#e9c47a"/>
            </g>

            <g transform="translate(180 482)">
                <rect x="0" y="15" width="45" height="32" rx="3" fill="#d4a34e"/>
                <rect x="18" y="15" width="8" height="32" fill="#f6e6bc"/>
                <rect x="-2" y="10" width="49" height="8" rx="2" fill="#e8bd6f"/>
            </g>

            <g transform="translate(278 483)">
                <rect x="0" y="15" width="45" height="32" rx="3" fill="#a64b50"/>
                <rect x="18" y="15" width="8" height="32" fill="#e9c47a"/>
                <rect x="-2" y="10" width="49" height="8" rx="2" fill="#c9685e"/>
            </g>
        </svg>
    </div>

    <div class="footer">✦ MAY YOUR CHRISTMAS BE FILLED WITH LOVE ✦</div>
</div>

<div class="wish-layer" id="wishLayer"></div>

<script>
/* 飘雪效果 */
const scene = document.querySelector('.scene');

for (let i = 0; i < 65; i++) {
    const snow = document.createElement('i');
    snow.className = 'snow';

    const size = Math.random() * 3 + 1;
    snow.style.width = size + 'px';
    snow.style.height = size + 'px';
    snow.style.left = Math.random() * 100 + 'vw';
    snow.style.opacity = (Math.random() * 0.55 + 0.25).toFixed(2);
    snow.style.animationDuration = (Math.random() * 10 + 8) + 's';
    snow.style.animationDelay = (-Math.random() * 18) + 's';

    scene.appendChild(snow);
}

/* 丰富的圣诞祝福语 */
const wishes = [
    { text: '圣诞快乐，愿你平安喜乐', type: 'chinese' },
    { text: '愿你的每一天都有小惊喜', type: 'chinese' },
    { text: '愿所有美好都如期而至', type: 'chinese' },
    { text: '愿冬日温暖，岁月安然', type: 'chinese' },
    { text: '愿你眼里有光，心中有爱', type: 'chinese' },
    { text: '愿新的一年闪闪发光', type: 'chinese' },
    { text: '愿快乐与好运常伴左右', type: 'chinese' },
    { text: '把温柔和浪漫送给你', type: 'chinese' },
    { text: '愿你所遇皆美好', type: 'chinese' },
    { text: '愿每一个愿望都能实现', type: 'chinese' },
    { text: '愿生活充满鲜花与惊喜', type: 'chinese' },
    { text: '愿岁岁常欢愉，年年皆胜意', type: 'chinese' },
    { text: '愿所有等待都有答案', type: 'chinese' },
    { text: '愿你心中有梦，脚下有路', type: 'chinese' },
    { text: '愿好运悄悄降临在你身边', type: 'chinese' },
    { text: '愿每个平凡的日子都闪闪发光', type: 'chinese' },
    { text: '愿你被世界温柔以待', type: 'chinese' },
    { text: '愿未来的日子温柔又明亮', type: 'chinese' },
    { text: '愿烦恼清零，快乐加倍', type: 'chinese' },
    { text: '愿所有美好都奔向你', type: 'chinese' },
    { text: '愿心有所期，忙而不茫', type: 'chinese' },
    { text: '愿生活有甜，岁月有暖', type: 'chinese' },
    { text: '愿你一路繁花，前程似锦', type: 'chinese' },
    { text: '愿每一次相遇都充满温暖', type: 'chinese' },
    { text: '愿幸福像雪花一样悄悄落下', type: 'chinese' },
    { text: '愿你的世界永远有光', type: 'chinese' },
    { text: '愿所念之人平安喜乐', type: 'chinese' },
    { text: '愿每一份努力都有收获', type: 'chinese' },
    { text: '愿冬天的浪漫如约而至', type: 'chinese' },
    { text: '愿你永远拥有热爱与勇气', type: 'chinese' },
    { text: '愿你每天都有好心情', type: 'chinese' },
    { text: '愿每个清晨都充满希望', type: 'chinese' },
    { text: '愿幸福与惊喜不期而遇', type: 'chinese' },
    { text: '愿你的生活甜甜蜜蜜', type: 'chinese' },
    { text: '愿温暖和快乐一直陪伴你', type: 'chinese' },
    { text: '愿所有美梦都能成真', type: 'chinese' },
    { text: '愿你的世界永远春暖花开', type: 'chinese' },
    { text: '愿未来的每一步都坚定从容', type: 'chinese' },
    { text: '愿平凡日子也有浪漫', type: 'chinese' },
    { text: '愿你永远被爱与幸福包围', type: 'chinese' },

    { text: 'Merry Christmas', type: 'english' },
    { text: 'Love & Peace', type: 'english' },
    { text: 'Warmest Wishes', type: 'english' },
    { text: 'Believe in Miracles', type: 'english' },
    { text: 'Have a Wonderful Christmas', type: 'english' },
    { text: 'Let Your Dreams Come True', type: 'english' },
    { text: 'Joy to the World', type: 'english' },
    { text: 'All Is Bright', type: 'english' },
    { text: 'Season of Love', type: 'english' },
    { text: 'Shine Like a Star', type: 'english' },
    { text: 'Make a Wish', type: 'english' },
    { text: 'Peace and Happiness', type: 'english' },
    { text: 'A Little Christmas Magic', type: 'english' },
    { text: 'Dreams Come True', type: 'english' },
    { text: 'Full of Love', type: 'english' },
    { text: 'Stay Happy and Bright', type: 'english' },
    { text: 'Wonderful Winter', type: 'english' },
    { text: 'Sending You Warm Hugs', type: 'english' },
    { text: 'Sweet Christmas Dreams', type: 'english' },
    { text: 'Magic Is Everywhere', type: 'english' }
];

const colors = [
    '#F6DFA6',
    '#FFF4DE',
    '#E9A9B5',
    '#A9DCEB',
    '#E8C7F0',
    '#F4C58B',
    '#D8E9D1',
    '#F3B7A9',
    '#FFD6E0',
    '#D9C7FF'
];

const layer = document.getElementById('wishLayer');

/*
 * 轨道数量增加。
 * 每条轨道不再等待上一条完整落出屏幕，
 * 而是在间隔一段时间后就可以继续生成新祝福。
 */
let laneLastUsed = [];
let laneNext = 0;

function getLaneCount() {
    const width = window.innerWidth;

    if (width < 480) return 5;
    if (width < 800) return 6;
    return 7;
}

function resetLanes() {
    const count = getLaneCount();

    if (laneLastUsed.length !== count) {
        laneLastUsed = Array(count).fill(0);
        laneNext = 0;
    }
}

function createWish() {
    resetLanes();

    const now = Date.now();
    const count = laneLastUsed.length;

    let chosenLane = -1;

    // 轮流寻找可以使用的轨道
    for (let i = 0; i < count; i++) {
        const lane = (laneNext + i) % count;

        if (now >= laneLastUsed[lane]) {
            chosenLane = lane;
            break;
        }
    }

    if (chosenLane === -1) return;

    const wishData = wishes[Math.floor(Math.random() * wishes.length)];
    const wish = document.createElement('div');

    wish.className = 'wish ' + wishData.type;
    wish.textContent = wishData.text;

    const color = colors[Math.floor(Math.random() * colors.length)];

    // 不同祝福语有不同的大小和下落速度
    const duration = 15 + Math.random() * 4;

    const fontSize = wishData.type === 'chinese'
        ? 19 + Math.random() * 9
        : 28 + Math.random() * 13;

    const laneWidth = 100 / count;
    const leftPosition = laneWidth * (chosenLane + 0.5);

    // 每条祝福语都有不同的左右摆动幅度
    const sway = (Math.random() * 50 - 25).toFixed(0) + 'px';

    // 起点高低错开，避免全部从同一水平线出现
    const startY = -40 - Math.random() * 420;

    wish.style.color = color;
    wish.style.fontSize = fontSize + 'px';
    wish.style.left = leftPosition + '%';
    wish.style.top = startY + 'px';
    wish.style.setProperty('--sway', sway);

    wish.style.animation = 'none';
    layer.appendChild(wish);

    // 强制浏览器读取布局，保证动画重新启动
    void wish.offsetHeight;

    wish.style.animation = `wishFall ${duration}s linear forwards`;

    /*
     * 关键调整：
     * 不再锁定整段15-19秒。
     * 每条轨道约2.8秒后就可以再次使用，
     * 让同一时间有更多祝福语同时飘落。
     */
    laneLastUsed[chosenLane] = now + 2800;
    laneNext = (chosenLane + 1) % count;

    setTimeout(() => {
        wish.remove();
    }, duration * 1000 + 500);
}

/* 页面打开后快速铺开第一批祝福语 */
resetLanes();

for (let i = 0; i < 12; i++) {
    setTimeout(createWish, i * 350);
}

/* 持续生成新祝福语 */
setInterval(createWish, 800);

/* 屏幕尺寸变化时重新计算轨道 */
window.addEventListener('resize', resetLanes);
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
        print("%s - %s" % (self.address_string(), format % args))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    server = ThreadingHTTPServer(("0.0.0.0", port), ChristmasHandler)

    print(f"Christmas Tree server running on port {port}")

    server.serve_forever()
