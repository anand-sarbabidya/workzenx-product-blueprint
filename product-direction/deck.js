(function () {
  const slides = [...document.querySelectorAll(".slide")];
  const audio = document.getElementById("narration");
  const playButton = document.getElementById("play");
  const pauseButton = document.getElementById("pause");
  const status = document.getElementById("voice-status");
  const progress = document.getElementById("progress");
  const digits = "০১২৩৪৫৬৭৮৯";
  let index = 0;
  let playing = false;

  function bn(value) {
    return String(value).replace(/[0-9]/g, function (digit) { return digits[digit]; });
  }

  function slideNumber() {
    return String(index + 1).padStart(2, "0");
  }

  function narrationSrc() {
    return "audio/slide-" + slideNumber() + ".mp3";
  }

  function show(next) {
    const keepPlaying = playing;
    index = Math.max(0, Math.min(slides.length - 1, next));
    slides.forEach(function (slide, slideIndex) {
      slide.classList.toggle("active", slideIndex === index);
    });
    progress.textContent = bn(index + 1) + " / " + bn(slides.length);
    audio.pause();
    audio.src = narrationSrc();
    if (keepPlaying) startNarration();
    else status.textContent = "ন্যারেশন বন্ধ";
  }

  function startNarration() {
    playing = true;
    audio.muted = false;
    audio.volume = 1;
    if (!audio.src || audio.src.indexOf(narrationSrc()) === -1) audio.src = narrationSrc();
    status.textContent = "ভয়েস চালু হচ্ছে";
    const attempt = audio.play();
    if (attempt && attempt.then) {
      attempt.then(function () {
        status.textContent = "ন্যারেশন চলছে";
      }).catch(function () {
        playing = false;
        status.textContent = "ভয়েস চালু হয়নি। নিচের প্লেয়ার চাপুন।";
      });
    }
  }

  function pauseNarration() {
    playing = false;
    audio.pause();
    status.textContent = "বিরতি";
  }

  function advanceAfterNarration() {
    if (!playing) return;
    if (index >= slides.length - 1) {
      playing = false;
      status.textContent = "উপস্থাপনা শেষ";
      return;
    }
    show(index + 1);
  }

  function download(url, name) {
    const link = document.createElement("a");
    link.href = url;
    link.download = name;
    document.body.appendChild(link);
    link.click();
    link.remove();
  }

  audio.addEventListener("playing", function () {
    if (playing) status.textContent = "ন্যারেশন চলছে";
  });
  audio.addEventListener("ended", advanceAfterNarration);
  audio.addEventListener("error", function () {
    playing = false;
    status.textContent = "এই স্লাইডের ভয়েস ফাইল খোলা যায়নি";
  });
  audio.addEventListener("pause", function () {
    if (!playing && !audio.ended) status.textContent = "বিরতি";
  });

  playButton.addEventListener("click", function () {
    if (audio.paused && audio.currentTime > 0 && !audio.ended) {
      playing = true;
      audio.muted = false;
      audio.volume = 1;
      audio.play();
      return;
    }
    startNarration();
  });
  pauseButton.addEventListener("click", pauseNarration);
  document.getElementById("download-slide").addEventListener("click", function () {
    download("downloads/slide-" + slideNumber() + ".png", "workzenX-slide-" + slideNumber() + ".png");
  });
  document.getElementById("download-all").addEventListener("click", function () {
    download("downloads/workzenX-slides.pdf", "workzenX-slides.pdf");
  });
  document.getElementById("jump-builder").addEventListener("click", function () { show(5); });
  document.getElementById("back-top").addEventListener("click", function () { show(0); });
  document.getElementById("prev").addEventListener("click", function () { show(index - 1); });
  document.getElementById("next").addEventListener("click", function () { show(index + 1); });
  document.addEventListener("keydown", function (event) {
    if (event.target && ["INPUT", "TEXTAREA", "BUTTON", "AUDIO"].indexOf(event.target.tagName) !== -1 && event.key === " ") return;
    if (event.key === "ArrowRight") show(index + 1);
    if (event.key === "ArrowLeft") show(index - 1);
    if (event.key === " ") {
      event.preventDefault();
      if (playing) pauseNarration();
      else startNarration();
    }
  });
  show(0);
})();
