(function () {
  const slides = [...document.querySelectorAll(".slide")];
  const audio = document.getElementById("narration");
  const playButton = document.getElementById("play");
  const pauseButton = document.getElementById("pause");
  const replayButton = document.getElementById("replay");
  const status = document.getElementById("voice-status");
  const progress = document.getElementById("progress");
  const builder = document.getElementById("builder-panel");
  const builderTabs = document.querySelector(".tabs");
  const digits = "০১২৩৪৫৬৭৮৯";
  let index = 0;
  let playing = false;
  let playToken = 0;
  let builderBusyUntil = 0;
  let pendingAdvance = false;
  let holdTimer = 0;
  let switching = false;

  function bn(value) {
    return String(value).replace(/[0-9]/g, function (digit) { return digits[digit]; });
  }

  function slideNumber() {
    return String(index + 1).padStart(2, "0");
  }

  function narrationSrc() {
    return "audio/slide-" + slideNumber() + ".mp3";
  }

  function stopAudio() {
    playToken += 1;
    switching = true;
    audio.pause();
    audio.currentTime = 0;
    switching = false;
  }

  function builderHolding() {
    return index === 5 && Date.now() < builderBusyUntil;
  }

  function markBuilderUse() {
    if (index !== 5) return;
    builderBusyUntil = Date.now() + 2500;
    if (pendingAdvance) scheduleHeldAdvance();
  }

  function scheduleHeldAdvance() {
    window.clearTimeout(holdTimer);
    const wait = Math.max(0, builderBusyUntil - Date.now());
    holdTimer = window.setTimeout(function () {
      if (!pendingAdvance) return;
      if (builderHolding()) {
        scheduleHeldAdvance();
        return;
      }
      pendingAdvance = false;
      advanceAfterNarration();
    }, wait);
  }

  function show(next) {
    const keepPlaying = playing;
    window.clearTimeout(holdTimer);
    pendingAdvance = false;
    index = Math.max(0, Math.min(slides.length - 1, next));
    slides.forEach(function (slide, slideIndex) {
      slide.classList.toggle("active", slideIndex === index);
    });
    progress.textContent = bn(index + 1) + " / " + bn(slides.length);
    stopAudio();
    audio.src = narrationSrc();
    if (keepPlaying) startNarration();
    else status.textContent = "ন্যারেশন বন্ধ";
  }

  function startNarration() {
    const token = ++playToken;
    playing = true;
    audio.muted = false;
    audio.volume = 1;
    if (!audio.getAttribute("src") || audio.getAttribute("src") !== narrationSrc()) {
      audio.src = narrationSrc();
    }
    status.textContent = "ভয়েস চালু হচ্ছে";
    const attempt = audio.play();
    if (attempt && attempt.then) {
      attempt.then(function () {
        if (token !== playToken) return;
        status.textContent = "ন্যারেশন চলছে";
      }).catch(function () {
        if (token !== playToken) return;
        playing = false;
        status.textContent = "ভয়েস চালু হয়নি। নিচের প্লেয়ার চাপুন।";
      });
    }
  }

  function pauseNarration() {
    playToken += 1;
    playing = false;
    pendingAdvance = false;
    window.clearTimeout(holdTimer);
    switching = true;
    audio.pause();
    switching = false;
    status.textContent = "বিরতি";
  }

  function replayNarration() {
    pendingAdvance = false;
    window.clearTimeout(holdTimer);
    audio.currentTime = 0;
    startNarration();
  }

  function advanceAfterNarration() {
    if (!playing) return;
    if (builderHolding()) {
      pendingAdvance = true;
      status.textContent = "নির্বাচন চলছে, স্লাইড অপেক্ষা করছে";
      scheduleHeldAdvance();
      return;
    }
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
    if (!switching && playing && audio.paused && !audio.ended && audio.currentTime > 0) {
      playing = false;
      pendingAdvance = false;
      status.textContent = "বিরতি";
    }
  });

  playButton.addEventListener("click", function () {
    if (audio.paused && audio.currentTime > 0 && !audio.ended) {
      playing = true;
      audio.muted = false;
      audio.volume = 1;
      const token = ++playToken;
      audio.play().then(function () {
        if (token !== playToken) return;
        status.textContent = "ন্যারেশন চলছে";
      }).catch(function () {
        if (token !== playToken) return;
        playing = false;
        status.textContent = "ভয়েস চালু হয়নি। নিচের প্লেয়ার চাপুন।";
      });
      return;
    }
    startNarration();
  });
  pauseButton.addEventListener("click", pauseNarration);
  replayButton.addEventListener("click", replayNarration);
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
  if (builder) {
    builder.addEventListener("pointerdown", markBuilderUse);
    builder.addEventListener("keydown", markBuilderUse);
    builder.addEventListener("change", markBuilderUse);
  }
  if (builderTabs) {
    builderTabs.addEventListener("pointerdown", markBuilderUse);
    builderTabs.addEventListener("keydown", markBuilderUse);
  }
  document.addEventListener("keydown", function (event) {
    if (event.target && ["INPUT", "TEXTAREA", "BUTTON", "AUDIO"].indexOf(event.target.tagName) !== -1 && event.key === " ") return;
    if (event.key === "ArrowRight") show(index + 1);
    if (event.key === "ArrowLeft") show(index - 1);
    if (event.key === " ") {
      event.preventDefault();
      if (playing) pauseNarration();
      else if (audio.paused && audio.currentTime > 0 && !audio.ended) {
        playButton.click();
      } else startNarration();
    }
  });
  show(0);
})();
