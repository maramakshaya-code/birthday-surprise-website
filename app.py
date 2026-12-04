<<<<<<< HEAD

from flask import Flask, render_template_string, url_for
from pathlib import Path

app = Flask(__name__)

NAME = "Akshaya"
BIRTHDAY_DATE = "15 March 2027"

WISHES = """
Happy birthday to the most special person!

May your life always be filled with happiness,
love, beautiful memories and endless smiles.

You deserve all the wonderful things in this world.
Keep smiling and shining always! ❤️
"""

PHOTO_MESSAGE = """Happy birthday!!

To my favorite person,
the one who always makes
my heart feel safe and happy.

Thank you for staying,
for understanding me, and
for loving me with all your heart.

I'm beyond grateful to have you
in my life. I love you, and I hope
this year brings you more joy,
more strength, and everything
you've been praying for.

Happy birthday, my love. <33"""


PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>Happy Birthday {{ name }} ❤️</title>

<style>
* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    padding: 20px 10px;
    min-height: 100vh;
    overflow-x: hidden;
    background: linear-gradient(135deg, #ffe0ed, #dcefff, #fff0ce);
    font-family: Georgia, serif;
    color: #69465f;
}

/* GLITTER BACKGROUND */

body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;

    background-image:
        radial-gradient(circle, #ffffff 1px, transparent 2px),
        radial-gradient(circle, #ffd6ec 1.5px, transparent 3px),
        radial-gradient(circle, #ffffff 1px, transparent 2px);

    background-size: 70px 70px, 110px 110px, 150px 150px;
    animation: glitterBackground 12s linear infinite;
}

@keyframes glitterBackground {
    from {
        background-position: 0 0, 20px 30px, 50px 60px;
    }

    to {
        background-position: 70px 100px, 130px 150px, 200px 180px;
    }
}

/* FLOATING STARS */

#backgroundStars {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
    z-index: 1;
}

.star {
    position: absolute;
    color: white;
    text-shadow: 0 0 8px white, 0 0 15px #ff9ed0;
    animation: floatStar linear infinite;
    opacity: 0;
}

@keyframes floatStar {
    0% {
        transform: translateY(100vh) rotate(0deg);
        opacity: 0;
    }

    20% {
        opacity: 1;
    }

    80% {
        opacity: 1;
    }

    100% {
        transform: translateY(-15vh) rotate(360deg);
        opacity: 0;
    }
}

/* MAIN CARD */

.container {
    position: relative;
    z-index: 2;

    width: min(92vw, 560px);
    min-height: 700px;
    margin: auto;
    padding: 30px 18px;

    aspect-ratio: 4 / 5;

    border-radius: 25px;
    background: #ffffffed;
    border: 2px solid #e6c36f;

    box-shadow:
        0 10px 35px #b88da955,
        0 0 25px white;

    text-align: center;
}

h1 {
    color: #c47b9d;
    font-size: clamp(30px, 7vw, 48px);
}

h2 {
    color: #bd779d;
}

p {
    line-height: 1.9;
}

.hidden {
    display: none !important;
}

/* BUTTONS */

button {
    border: none;
    padding: 14px 25px;
    margin: 12px auto;
    border-radius: 30px;

    background: linear-gradient(120deg, #ffd6e7, #d7edff);
    color: #754d70;

    font-size: 16px;
    font-weight: bold;
    cursor: pointer;

    box-shadow: 0 5px 15px #b58aa955;
    transition: transform .2s ease;
    position: relative;
}

button:hover {
    transform: translateY(-3px) scale(1.03);
}

button:disabled {
    opacity: .6;
    cursor: default;
}

/* SECTIONS */

.section {
    margin: 25px 0;
    padding: 22px 15px;
    border-radius: 20px;

    background: linear-gradient(135deg, #fff0f6, #edf8ff);
    border: 1px solid #e4c477;

    animation: appear .8s ease;
    scroll-margin-top: 15px;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* COUNTDOWN */

#clock {
    font-size: 45px;
    color: #b779a0;
    font-weight: bold;
    font-family: monospace;
}

/* BIRTHDAY HEADING ANIMATION */

.birthday-heading {
    overflow: hidden;
}

.heading-line,
.heading-name {
    display: block;
    opacity: 0;
    animation: birthdayOpen 1.5s ease-out forwards;
}

.heading-line {
    animation-delay: .3s;
}

.heading-name {
    animation-delay: 1s;
    color: #d47ca8;
}

@keyframes birthdayOpen {
    0% {
        opacity: 0;
        transform: scale(.5) translateY(35px);
        filter: blur(10px);
    }

    60% {
        opacity: 1;
        transform: scale(1.12) translateY(-5px);
        filter: blur(0);
    }

    100% {
        opacity: 1;
        transform: scale(1) translateY(0);
        filter: blur(0);
    }
}

/* PHOTO */

#birthdayPhoto {
    display: block;
    width: auto;
    height: auto;
    max-width: 100%;
    max-height: 700px;
    margin: 15px auto;
    object-fit: contain;

    border: 8px solid #d6ad50;
    border-radius: 15px;
    box-shadow: 0 0 25px #d9b65c;
}

.message {
    white-space: pre-line;
    text-align: left;
    padding: 20px;
    border-radius: 15px;

    background: #fff8e9;
    color: #38517d;

    line-height: 2;
    font-size: 17px;
    font-family: "Segoe Print", cursive;
}

/* FLOATING MUSIC BUTTON */

.music-floating {
    position: fixed;
    top: 15px;
    right: 15px;
    z-index: 20;

    width: 48px;
    height: 48px;
    padding: 0;
    margin: 0;

    border-radius: 50%;
    font-size: 22px;
    background: #ffffffdd;
    border: 1px solid #e6c36f;
}

.music-panel {
    position: fixed;
    top: 75px;
    right: 15px;
    z-index: 20;

    width: min(300px, 90vw);
    padding: 18px;

    background: #fffafc;
    border: 2px solid #e6c36f;
    border-radius: 18px;
    box-shadow: 0 8px 25px #9d789955;
    text-align: center;
}

audio {
    width: 100%;
    margin: 15px 0;
}

input[type=file] {
    max-width: 100%;
    padding: 10px;
}

/* CAKE */

.cake {
    font-size: 90px;
    margin: 20px 0;
}

.final {
    font-size: 28px;
    color: #bd7b31;
    font-weight: bold;
    animation: appear 1s ease;
}

/* CONFETTI */

#confetti {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 30;
}

/* BUTTON SPARKLES */

.sparkle {
    position: fixed;
    pointer-events: none;
    z-index: 40;
    color: white;
    font-size: 18px;

    text-shadow:
        0 0 5px white,
        0 0 12px #ff8fc5,
        0 0 20px white;

    animation: sparklePop .8s ease-out forwards;
}

@keyframes sparklePop {
    0% {
        transform: scale(.2) rotate(0deg);
        opacity: 0;
    }

    40% {
        opacity: 1;
        transform: scale(1.5) rotate(90deg);
    }

    100% {
        transform: scale(0) rotate(180deg);
        opacity: 0;
    }
}

.footer {
    margin-top: 30px;
    color: #b18ba5;
    font-size: 13px;
}

@media(max-width: 500px) {
    body {
        padding: 10px 7px;
    }

    .container {
        padding: 22px 12px;
        min-height: 650px;
    }

    .section {
        padding: 15px 10px;
    }
}
</style>
</head>

<body>

<div id="backgroundStars"></div>
<canvas id="confetti"></canvas>

<!-- MUSIC BUTTON -->

<button class="music-floating" id="musicToggle" title="Music">
    🎵
</button>

<div id="musicPanel" class="music-panel hidden">

    <h3>Birthday Music 🎶</h3>

    <p>Choose a song from your device.</p>

    <input type="file" id="musicFile" accept="audio/*">

    <p id="songName">No song selected</p>

    <audio id="player" controls></audio>

    <button id="closeMusic">Close</button>

</div>

<div class="container">

    <!-- COUNTDOWN -->

    <div id="countdown">

        <h1>A Birthday Surprise 🎀</h1>

        <p>Something special is waiting for you!</p>

        <div id="clock">11:59:55</div>

    </div>

    <!-- BIRTHDAY SCREEN -->

    <div id="birthday" class="hidden">

        <h1 class="birthday-heading">
            <span class="heading-line">Happy Birthday</span>
            <span class="heading-name">{{ name }}! ❤️</span>
        </h1>

        <h3>{{ date }}</h3>

        <p>May your day be filled with love and happiness! ✨</p>

        <!-- STEP 1: WISHES -->

        <button id="wishesBtn">Open My Wishes ❤️</button>

        <div id="wishes" class="section hidden">

            <h2>My Special Wishes 💗</h2>

            <p>{{ wishes }}</p>

        </div>

        <!-- STEP 2: PHOTO -->

        <div id="photoControl" class="hidden">

            <button id="photoBtn">Small Surprise 🎁</button>

        </div>

        <div id="photo" class="section hidden">

            <h2>A Special Surprise For You ✨</h2>

            <img
                id="birthdayPhoto"
                src="{{ photo }}"
                alt="Birthday surprise photograph"
            >

            <div class="message">{{ photo_message }}</div>

        </div>

        <!-- STEP 3: CAKE -->

        <div id="cakeControl" class="hidden">

            <button id="cakeBtn">Birthday Cake 🎂</button>

        </div>

        <div id="cakeSection" class="section hidden">

            <h2>Make A Wish! 🎂</h2>

            <div class="cake">

                <span id="flames">🕯️🕯️🕯️</span>

                🎂

            </div>

            <button id="blowBtn">Blow Candles 🎂</button>

            <div id="finalMessage" class="hidden">

                <p class="final">
                    Once Again,<br>
                    Happy Birthday {{ name }}! ❤️
                </p>

                <p>May all your dreams come true! ✨</p>

                <h1>🎉 💖 🎊</h1>

            </div>

        </div>

        <div class="footer">
            Made with love ❤️
        </div>

    </div>

</div>

<script>

/* FIVE SECOND COUNTDOWN
   11:59:55 -> 11:59:56 -> 11:59:57
   -> 11:59:58 -> 11:59:59 -> 12:00:00
*/

let currentSecond = 55;

const clock = document.getElementById("clock");

clock.textContent = "11:59:55";

const timer = setInterval(() => {

    currentSecond++;

    if (currentSecond <= 59) {

        clock.textContent = "11:59:" + currentSecond;

    } else {

        clock.textContent = "12:00:00";

        clearInterval(timer);

        setTimeout(() => {

            document.getElementById("countdown")
                .classList.add("hidden");

            document.getElementById("birthday")
                .classList.remove("hidden");

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        }, 1000);

    }

}, 1000);


/* FLOATING BACKGROUND STARS */

const starArea = document.getElementById("backgroundStars");

const starSymbols = ["✦", "✧", "✨", "⋆", "✶"];

for (let i = 0; i < 35; i++) {

    const star = document.createElement("span");

    star.className = "star";

    star.textContent =
        starSymbols[Math.floor(Math.random() * starSymbols.length)];

    star.style.left = Math.random() * 100 + "vw";

    star.style.fontSize =
        (10 + Math.random() * 15) + "px";

    star.style.animationDuration =
        (6 + Math.random() * 10) + "s";

    star.style.animationDelay =
        (Math.random() * 10) + "s";

    starArea.appendChild(star);

}


/* BUTTON SPARKLES */

function createSparkles(x, y) {

    const symbols = ["✨", "✦", "✧", "⋆", "💖"];

    for (let i = 0; i < 14; i++) {

        const sparkle = document.createElement("span");

        sparkle.className = "sparkle";

        sparkle.textContent =
            symbols[Math.floor(Math.random() * symbols.length)];

        sparkle.style.left =
            (x + (Math.random() - .5) * 150) + "px";

        sparkle.style.top =
            (y + (Math.random() - .5) * 100) + "px";

        document.body.appendChild(sparkle);

        setTimeout(() => {
            sparkle.remove();
        }, 850);

    }

}

document.addEventListener("click", function(event) {

    if (event.target.closest("button")) {

        createSparkles(event.clientX, event.clientY);

    }

});


/* COMMON REVEAL FUNCTION */

function reveal(sectionId, nextButtonId) {

    document.getElementById(sectionId)
        .classList.remove("hidden");

    if (nextButtonId) {

        document.getElementById(nextButtonId)
            .classList.remove("hidden");

    }

    const target = nextButtonId
        ? document.getElementById(nextButtonId)
        : document.getElementById(sectionId);

    setTimeout(() => {

        target.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    }, 150);

}


/* STEP 1: WISHES */

let wishesOpened = false;

document.getElementById("wishesBtn").onclick = function() {

    if (wishesOpened) return;

    wishesOpened = true;

    reveal("wishes", "photoControl");

    this.disabled = true;

};


/* STEP 2: PHOTO SURPRISE */

let photoOpened = false;

document.getElementById("photoBtn").onclick = function() {

    if (!wishesOpened || photoOpened) return;

    photoOpened = true;

    reveal("photo", "cakeControl");

    this.disabled = true;

};


/* STEP 3: BIRTHDAY CAKE */

let cakeOpened = false;

document.getElementById("cakeBtn").onclick = function() {

    if (!photoOpened || cakeOpened) return;

    cakeOpened = true;

    reveal("cakeSection", null);

    this.disabled = true;

};


/* BLOW THE CANDLES */

let blown = false;

document.getElementById("blowBtn").onclick = function() {

    if (!cakeOpened || blown) return;

    blown = true;

    document.getElementById("flames").textContent = "💨";

    this.textContent = "Wish Made! ❤️";

    this.disabled = true;

    setTimeout(() => {

        document.getElementById("finalMessage")
            .classList.remove("hidden");

        launchConfetti(180);

        document.getElementById("finalMessage")
            .scrollIntoView({
                behavior: "smooth",
                block: "center"
            });

    }, 700);

};


/* OPTIONAL MUSIC PANEL */

document.getElementById("musicToggle").onclick = function() {

    document.getElementById("musicPanel")
        .classList.toggle("hidden");

};

document.getElementById("closeMusic").onclick = function() {

    document.getElementById("musicPanel")
        .classList.add("hidden");

};


/* MUSIC PLAYER */

const musicFile = document.getElementById("musicFile");

const player = document.getElementById("player");

let currentAudioURL = null;

musicFile.onchange = function() {

    const file = this.files[0];

    if (!file) return;

    if (!file.type.startsWith("audio/")) {

        alert("Please select an audio file.");

        this.value = "";

        return;

    }

    if (currentAudioURL) {

        URL.revokeObjectURL(currentAudioURL);

    }

    currentAudioURL = URL.createObjectURL(file);

    player.src = currentAudioURL;

    document.getElementById("songName").textContent =
        file.name;

};


/* CONFETTI CELEBRATION */

function launchConfetti(amount) {

    const canvas = document.getElementById("confetti");

    const ctx = canvas.getContext("2d");

    canvas.width = window.innerWidth;

    canvas.height = window.innerHeight;

    const pieces = [];

    for (let i = 0; i < amount; i++) {

        pieces.push({

            x: Math.random() * canvas.width,

            y: Math.random() * -canvas.height,

            size: Math.random() * 8 + 4,

            speed: Math.random() * 4 + 2,

            rotation: Math.random() * 360,

            color: [
                "#ff82b4",
                "#80caff",
                "#ffd45e",
                "#b99aff",
                "#ffffff"
            ][Math.floor(Math.random() * 5)]

        });

    }

    let frames = 0;

    function animate() {

        ctx.clearRect(
            0,
            0,
            canvas.width,
            canvas.height
        );

        pieces.forEach(p => {

            ctx.save();

            ctx.translate(p.x, p.y);

            ctx.rotate(p.rotation * Math.PI / 180);

            ctx.fillStyle = p.color;

            ctx.fillRect(
                -p.size / 2,
                -p.size / 2,
                p.size,
                p.size
            );

            ctx.restore();

            p.y += p.speed;

            p.rotation += 3;

        });

        frames++;

        if (frames < 180) {

            requestAnimationFrame(animate);

        } else {

            ctx.clearRect(
                0,
                0,
                canvas.width,
                canvas.height
            );

        }

    }

    animate();

}


/* RESIZE CONFETTI CANVAS */

window.addEventListener("resize", () => {

    const canvas = document.getElementById("confetti");

    canvas.width = window.innerWidth;

    canvas.height = window.innerHeight;

});

</script>

</body>
</html>
"""


@app.route("/")
def home():

    photo_path = Path(app.static_folder) / "photo1.jpeg"

    if not photo_path.exists():

        return (
            "Photo missing! Put your photograph "
            "inside the static folder as photo1.jpeg."
        ), 404

    return render_template_string(
        PAGE,
        name=NAME,
        date=BIRTHDAY_DATE,
        wishes=WISHES,
        photo_message=PHOTO_MESSAGE,
        photo=url_for("static", filename="photo1.jpeg")
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
=======

from flask import Flask, render_template_string, url_for
from pathlib import Path

app = Flask(__name__)

NAME = "Akshaya"
BIRTHDAY_DATE = "15 March 2027"

WISHES = """
Happy birthday to the most special person!

May your life always be filled with happiness,
love, beautiful memories and endless smiles.

You deserve all the wonderful things in this world.
Keep smiling and shining always! ❤️
"""

PHOTO_MESSAGE = """Happy birthday!!

To my favorite person,
the one who always makes
my heart feel safe and happy.

Thank you for staying,
for understanding me, and
for loving me with all your heart.

I'm beyond grateful to have you
in my life. I love you, and I hope
this year brings you more joy,
more strength, and everything
you've been praying for.

Happy birthday, my love. <33"""


PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>Happy Birthday {{ name }} ❤️</title>

<style>
* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    padding: 20px 10px;
    min-height: 100vh;
    overflow-x: hidden;
    background: linear-gradient(135deg, #ffe0ed, #dcefff, #fff0ce);
    font-family: Georgia, serif;
    color: #69465f;
}

/* GLITTER BACKGROUND */

body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;

    background-image:
        radial-gradient(circle, #ffffff 1px, transparent 2px),
        radial-gradient(circle, #ffd6ec 1.5px, transparent 3px),
        radial-gradient(circle, #ffffff 1px, transparent 2px);

    background-size: 70px 70px, 110px 110px, 150px 150px;
    animation: glitterBackground 12s linear infinite;
}

@keyframes glitterBackground {
    from {
        background-position: 0 0, 20px 30px, 50px 60px;
    }

    to {
        background-position: 70px 100px, 130px 150px, 200px 180px;
    }
}

/* FLOATING STARS */

#backgroundStars {
    position: fixed;
    inset: 0;
    overflow: hidden;
    pointer-events: none;
    z-index: 1;
}

.star {
    position: absolute;
    color: white;
    text-shadow: 0 0 8px white, 0 0 15px #ff9ed0;
    animation: floatStar linear infinite;
    opacity: 0;
}

@keyframes floatStar {
    0% {
        transform: translateY(100vh) rotate(0deg);
        opacity: 0;
    }

    20% {
        opacity: 1;
    }

    80% {
        opacity: 1;
    }

    100% {
        transform: translateY(-15vh) rotate(360deg);
        opacity: 0;
    }
}

/* MAIN CARD */

.container {
    position: relative;
    z-index: 2;

    width: min(92vw, 560px);
    min-height: 700px;
    margin: auto;
    padding: 30px 18px;

    aspect-ratio: 4 / 5;

    border-radius: 25px;
    background: #ffffffed;
    border: 2px solid #e6c36f;

    box-shadow:
        0 10px 35px #b88da955,
        0 0 25px white;

    text-align: center;
}

h1 {
    color: #c47b9d;
    font-size: clamp(30px, 7vw, 48px);
}

h2 {
    color: #bd779d;
}

p {
    line-height: 1.9;
}

.hidden {
    display: none !important;
}

/* BUTTONS */

button {
    border: none;
    padding: 14px 25px;
    margin: 12px auto;
    border-radius: 30px;

    background: linear-gradient(120deg, #ffd6e7, #d7edff);
    color: #754d70;

    font-size: 16px;
    font-weight: bold;
    cursor: pointer;

    box-shadow: 0 5px 15px #b58aa955;
    transition: transform .2s ease;
    position: relative;
}

button:hover {
    transform: translateY(-3px) scale(1.03);
}

button:disabled {
    opacity: .6;
    cursor: default;
}

/* SECTIONS */

.section {
    margin: 25px 0;
    padding: 22px 15px;
    border-radius: 20px;

    background: linear-gradient(135deg, #fff0f6, #edf8ff);
    border: 1px solid #e4c477;

    animation: appear .8s ease;
    scroll-margin-top: 15px;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(20px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* COUNTDOWN */

#clock {
    font-size: 45px;
    color: #b779a0;
    font-weight: bold;
    font-family: monospace;
}

/* BIRTHDAY HEADING ANIMATION */

.birthday-heading {
    overflow: hidden;
}

.heading-line,
.heading-name {
    display: block;
    opacity: 0;
    animation: birthdayOpen 1.5s ease-out forwards;
}

.heading-line {
    animation-delay: .3s;
}

.heading-name {
    animation-delay: 1s;
    color: #d47ca8;
}

@keyframes birthdayOpen {
    0% {
        opacity: 0;
        transform: scale(.5) translateY(35px);
        filter: blur(10px);
    }

    60% {
        opacity: 1;
        transform: scale(1.12) translateY(-5px);
        filter: blur(0);
    }

    100% {
        opacity: 1;
        transform: scale(1) translateY(0);
        filter: blur(0);
    }
}

/* PHOTO */

#birthdayPhoto {
    display: block;
    width: auto;
    height: auto;
    max-width: 100%;
    max-height: 700px;
    margin: 15px auto;
    object-fit: contain;

    border: 8px solid #d6ad50;
    border-radius: 15px;
    box-shadow: 0 0 25px #d9b65c;
}

.message {
    white-space: pre-line;
    text-align: left;
    padding: 20px;
    border-radius: 15px;

    background: #fff8e9;
    color: #38517d;

    line-height: 2;
    font-size: 17px;
    font-family: "Segoe Print", cursive;
}

/* FLOATING MUSIC BUTTON */

.music-floating {
    position: fixed;
    top: 15px;
    right: 15px;
    z-index: 20;

    width: 48px;
    height: 48px;
    padding: 0;
    margin: 0;

    border-radius: 50%;
    font-size: 22px;
    background: #ffffffdd;
    border: 1px solid #e6c36f;
}

.music-panel {
    position: fixed;
    top: 75px;
    right: 15px;
    z-index: 20;

    width: min(300px, 90vw);
    padding: 18px;

    background: #fffafc;
    border: 2px solid #e6c36f;
    border-radius: 18px;
    box-shadow: 0 8px 25px #9d789955;
    text-align: center;
}

audio {
    width: 100%;
    margin: 15px 0;
}

input[type=file] {
    max-width: 100%;
    padding: 10px;
}

/* CAKE */

.cake {
    font-size: 90px;
    margin: 20px 0;
}

.final {
    font-size: 28px;
    color: #bd7b31;
    font-weight: bold;
    animation: appear 1s ease;
}

/* CONFETTI */

#confetti {
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 30;
}

/* BUTTON SPARKLES */

.sparkle {
    position: fixed;
    pointer-events: none;
    z-index: 40;
    color: white;
    font-size: 18px;

    text-shadow:
        0 0 5px white,
        0 0 12px #ff8fc5,
        0 0 20px white;

    animation: sparklePop .8s ease-out forwards;
}

@keyframes sparklePop {
    0% {
        transform: scale(.2) rotate(0deg);
        opacity: 0;
    }

    40% {
        opacity: 1;
        transform: scale(1.5) rotate(90deg);
    }

    100% {
        transform: scale(0) rotate(180deg);
        opacity: 0;
    }
}

.footer {
    margin-top: 30px;
    color: #b18ba5;
    font-size: 13px;
}

@media(max-width: 500px) {
    body {
        padding: 10px 7px;
    }

    .container {
        padding: 22px 12px;
        min-height: 650px;
    }

    .section {
        padding: 15px 10px;
    }
}
</style>
</head>

<body>

<div id="backgroundStars"></div>
<canvas id="confetti"></canvas>

<!-- MUSIC BUTTON -->

<button class="music-floating" id="musicToggle" title="Music">
    🎵
</button>

<div id="musicPanel" class="music-panel hidden">

    <h3>Birthday Music 🎶</h3>

    <p>Choose a song from your device.</p>

    <input type="file" id="musicFile" accept="audio/*">

    <p id="songName">No song selected</p>

    <audio id="player" controls></audio>

    <button id="closeMusic">Close</button>

</div>

<div class="container">

    <!-- COUNTDOWN -->

    <div id="countdown">

        <h1>A Birthday Surprise 🎀</h1>

        <p>Something special is waiting for you!</p>

        <div id="clock">11:59:55</div>

    </div>

    <!-- BIRTHDAY SCREEN -->

    <div id="birthday" class="hidden">

        <h1 class="birthday-heading">
            <span class="heading-line">Happy Birthday</span>
            <span class="heading-name">{{ name }}! ❤️</span>
        </h1>

        <h3>{{ date }}</h3>

        <p>May your day be filled with love and happiness! ✨</p>

        <!-- STEP 1: WISHES -->

        <button id="wishesBtn">Open My Wishes ❤️</button>

        <div id="wishes" class="section hidden">

            <h2>My Special Wishes 💗</h2>

            <p>{{ wishes }}</p>

        </div>

        <!-- STEP 2: PHOTO -->

        <div id="photoControl" class="hidden">

            <button id="photoBtn">Small Surprise 🎁</button>

        </div>

        <div id="photo" class="section hidden">

            <h2>A Special Surprise For You ✨</h2>

            <img
                id="birthdayPhoto"
                src="{{ photo }}"
                alt="Birthday surprise photograph"
            >

            <div class="message">{{ photo_message }}</div>

        </div>

        <!-- STEP 3: CAKE -->

        <div id="cakeControl" class="hidden">

            <button id="cakeBtn">Birthday Cake 🎂</button>

        </div>

        <div id="cakeSection" class="section hidden">

            <h2>Make A Wish! 🎂</h2>

            <div class="cake">

                <span id="flames">🕯️🕯️🕯️</span>

                🎂

            </div>

            <button id="blowBtn">Blow Candles 🎂</button>

            <div id="finalMessage" class="hidden">

                <p class="final">
                    Once Again,<br>
                    Happy Birthday {{ name }}! ❤️
                </p>

                <p>May all your dreams come true! ✨</p>

                <h1>🎉 💖 🎊</h1>

            </div>

        </div>

        <div class="footer">
            Made with love ❤️
        </div>

    </div>

</div>

<script>

/* FIVE SECOND COUNTDOWN
   11:59:55 -> 11:59:56 -> 11:59:57
   -> 11:59:58 -> 11:59:59 -> 12:00:00
*/

let currentSecond = 55;

const clock = document.getElementById("clock");

clock.textContent = "11:59:55";

const timer = setInterval(() => {

    currentSecond++;

    if (currentSecond <= 59) {

        clock.textContent = "11:59:" + currentSecond;

    } else {

        clock.textContent = "12:00:00";

        clearInterval(timer);

        setTimeout(() => {

            document.getElementById("countdown")
                .classList.add("hidden");

            document.getElementById("birthday")
                .classList.remove("hidden");

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        }, 1000);

    }

}, 1000);


/* FLOATING BACKGROUND STARS */

const starArea = document.getElementById("backgroundStars");

const starSymbols = ["✦", "✧", "✨", "⋆", "✶"];

for (let i = 0; i < 35; i++) {

    const star = document.createElement("span");

    star.className = "star";

    star.textContent =
        starSymbols[Math.floor(Math.random() * starSymbols.length)];

    star.style.left = Math.random() * 100 + "vw";

    star.style.fontSize =
        (10 + Math.random() * 15) + "px";

    star.style.animationDuration =
        (6 + Math.random() * 10) + "s";

    star.style.animationDelay =
        (Math.random() * 10) + "s";

    starArea.appendChild(star);

}


/* BUTTON SPARKLES */

function createSparkles(x, y) {

    const symbols = ["✨", "✦", "✧", "⋆", "💖"];

    for (let i = 0; i < 14; i++) {

        const sparkle = document.createElement("span");

        sparkle.className = "sparkle";

        sparkle.textContent =
            symbols[Math.floor(Math.random() * symbols.length)];

        sparkle.style.left =
            (x + (Math.random() - .5) * 150) + "px";

        sparkle.style.top =
            (y + (Math.random() - .5) * 100) + "px";

        document.body.appendChild(sparkle);

        setTimeout(() => {
            sparkle.remove();
        }, 850);

    }

}

document.addEventListener("click", function(event) {

    if (event.target.closest("button")) {

        createSparkles(event.clientX, event.clientY);

    }

});


/* COMMON REVEAL FUNCTION */

function reveal(sectionId, nextButtonId) {

    document.getElementById(sectionId)
        .classList.remove("hidden");

    if (nextButtonId) {

        document.getElementById(nextButtonId)
            .classList.remove("hidden");

    }

    const target = nextButtonId
        ? document.getElementById(nextButtonId)
        : document.getElementById(sectionId);

    setTimeout(() => {

        target.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    }, 150);

}


/* STEP 1: WISHES */

let wishesOpened = false;

document.getElementById("wishesBtn").onclick = function() {

    if (wishesOpened) return;

    wishesOpened = true;

    reveal("wishes", "photoControl");

    this.disabled = true;

};


/* STEP 2: PHOTO SURPRISE */

let photoOpened = false;

document.getElementById("photoBtn").onclick = function() {

    if (!wishesOpened || photoOpened) return;

    photoOpened = true;

    reveal("photo", "cakeControl");

    this.disabled = true;

};


/* STEP 3: BIRTHDAY CAKE */

let cakeOpened = false;

document.getElementById("cakeBtn").onclick = function() {

    if (!photoOpened || cakeOpened) return;

    cakeOpened = true;

    reveal("cakeSection", null);

    this.disabled = true;

};


/* BLOW THE CANDLES */

let blown = false;

document.getElementById("blowBtn").onclick = function() {

    if (!cakeOpened || blown) return;

    blown = true;

    document.getElementById("flames").textContent = "💨";

    this.textContent = "Wish Made! ❤️";

    this.disabled = true;

    setTimeout(() => {

        document.getElementById("finalMessage")
            .classList.remove("hidden");

        launchConfetti(180);

        document.getElementById("finalMessage")
            .scrollIntoView({
                behavior: "smooth",
                block: "center"
            });

    }, 700);

};


/* OPTIONAL MUSIC PANEL */

document.getElementById("musicToggle").onclick = function() {

    document.getElementById("musicPanel")
        .classList.toggle("hidden");

};

document.getElementById("closeMusic").onclick = function() {

    document.getElementById("musicPanel")
        .classList.add("hidden");

};


/* MUSIC PLAYER */

const musicFile = document.getElementById("musicFile");

const player = document.getElementById("player");

let currentAudioURL = null;

musicFile.onchange = function() {

    const file = this.files[0];

    if (!file) return;

    if (!file.type.startsWith("audio/")) {

        alert("Please select an audio file.");

        this.value = "";

        return;

    }

    if (currentAudioURL) {

        URL.revokeObjectURL(currentAudioURL);

    }

    currentAudioURL = URL.createObjectURL(file);

    player.src = currentAudioURL;

    document.getElementById("songName").textContent =
        file.name;

};


/* CONFETTI CELEBRATION */

function launchConfetti(amount) {

    const canvas = document.getElementById("confetti");

    const ctx = canvas.getContext("2d");

    canvas.width = window.innerWidth;

    canvas.height = window.innerHeight;

    const pieces = [];

    for (let i = 0; i < amount; i++) {

        pieces.push({

            x: Math.random() * canvas.width,

            y: Math.random() * -canvas.height,

            size: Math.random() * 8 + 4,

            speed: Math.random() * 4 + 2,

            rotation: Math.random() * 360,

            color: [
                "#ff82b4",
                "#80caff",
                "#ffd45e",
                "#b99aff",
                "#ffffff"
            ][Math.floor(Math.random() * 5)]

        });

    }

    let frames = 0;

    function animate() {

        ctx.clearRect(
            0,
            0,
            canvas.width,
            canvas.height
        );

        pieces.forEach(p => {

            ctx.save();

            ctx.translate(p.x, p.y);

            ctx.rotate(p.rotation * Math.PI / 180);

            ctx.fillStyle = p.color;

            ctx.fillRect(
                -p.size / 2,
                -p.size / 2,
                p.size,
                p.size
            );

            ctx.restore();

            p.y += p.speed;

            p.rotation += 3;

        });

        frames++;

        if (frames < 180) {

            requestAnimationFrame(animate);

        } else {

            ctx.clearRect(
                0,
                0,
                canvas.width,
                canvas.height
            );

        }

    }

    animate();

}


/* RESIZE CONFETTI CANVAS */

window.addEventListener("resize", () => {

    const canvas = document.getElementById("confetti");

    canvas.width = window.innerWidth;

    canvas.height = window.innerHeight;

});

</script>

</body>
</html>
"""


@app.route("/")
def home():

    photo_path = Path(app.static_folder) / "photo1.jpeg"

    if not photo_path.exists():

        return (
            "Photo missing! Put your photograph "
            "inside the static folder as photo1.jpeg."
        ), 404

    return render_template_string(
        PAGE,
        name=NAME,
        date=BIRTHDAY_DATE,
        wishes=WISHES,
        photo_message=PHOTO_MESSAGE,
        photo=url_for("static", filename="photo1.jpeg")
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
>>>>>>> 9ca204111136edbe3c9ab0c5db5333825b676255
