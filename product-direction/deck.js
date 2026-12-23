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

  function show(next) {
    index = Math.max(0, Math.min(slides.length - 1, next));
    slides.forEach(function (slide, slideIndex) {
      slide.classList.toggle("active", slideIndex === index);
    });
    progress.textContent = bn(index + 1) + " / " + bn(slides.length);
    audio.pause();
    audio.removeAttribute("src");
    if (playing) startNarration();
    else status.textContent = "ন্যারেশন বন্ধ";
  }

  function startNarration() {
    const slide = slides[index];
    const src = "audio/slide-" + String(index + 1).padStart(2, "0") + ".mp3";
    playing = true;
    status.textContent = "ন্যারেশন চলছে";
    if (audio.getAttribute("src") !== src) {
      audio.src = src;
    }
    const attempt = audio.play();
    if (attempt && attempt.catch) {
      attempt.catch(function () {
        speakFallback(slide.getAttribute("data-narration") || slide.innerText);
      });
    }
  }

  function speakFallback(text) {
    if (!window.speechSynthesis) {
      status.textContent = "এই ব্রাউজারে ন্যারেশন চালানো যায়নি";
      playing = false;
      return;
    }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = "bn-BD";
    utterance.onend = function () { if (playing) advanceAfterNarration(); };
    window.speechSynthesis.speak(utterance);
  }

  function pauseNarration() {
    playing = false;
    audio.pause();
    if (window.speechSynthesis) window.speechSynthesis.cancel();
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

  audio.addEventListener("ended", advanceAfterNarration);
  audio.addEventListener("error", function () {
    if (playing) speakFallback(slides[index].getAttribute("data-narration") || "");
  });

  playButton.addEventListener("click", function () {
    if (audio.src && audio.paused && audio.currentTime > 0 && !audio.ended) {
      playing = true;
      status.textContent = "ন্যারেশন চলছে";
      audio.play();
      return;
    }
    startNarration();
  });
  pauseButton.addEventListener("click", pauseNarration);
  document.getElementById("jump-builder").addEventListener("click", function () { show(5); });
  document.getElementById("back-top").addEventListener("click", function () { show(0); });
  document.getElementById("prev").addEventListener("click", function () { show(index - 1); });
  document.getElementById("next").addEventListener("click", function () { show(index + 1); });
  document.addEventListener("keydown", function (event) {
    if (event.target && ["INPUT", "TEXTAREA", "BUTTON"].indexOf(event.target.tagName) !== -1 && event.key === " ") return;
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
