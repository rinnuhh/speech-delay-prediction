/**
 * SproutSpeech — Browser Microphone Recorder & Audio Upload Handler
 */

document.addEventListener("DOMContentLoaded", () => {
  const recordBtn = document.getElementById("recordBtn");
  const stopBtn = document.getElementById("stopBtn");
  const timerEl = document.getElementById("recordTimer");
  const statusEl = document.getElementById("recordStatus");
  const audioPreview = document.getElementById("audioPreview");
  const dropzone = document.getElementById("dropzone");
  const fileInput = document.getElementById("audioFileInput");
  const selectedFileLabel = document.getElementById("selectedFileName");
  const submitBtn = document.getElementById("submitAudioBtn");
  const canvas = document.getElementById("waveformCanvas");

  if (!recordBtn || !submitBtn) return;

  let mediaRecorder = null;
  let audioChunks = [];
  let recordedBlob = null;
  let timerInterval = null;
  let secondsElapsed = 0;
  let animationId = null;

  function formatTime(sec) {
    const mins = String(Math.floor(sec / 60)).padStart(2, "0");
    const secs = String(sec % 60).padStart(2, "0");
    return `${mins}:${secs}`;
  }

  function drawIdleWave() {
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#0f172a";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = "#22c55e";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, canvas.height / 2);
    ctx.lineTo(canvas.width, canvas.height / 2);
    ctx.stroke();
  }

  function startVisualizer(stream) {
    if (!canvas || !window.AudioContext) return;
    const audioCtx = new AudioContext();
    const source = audioCtx.createMediaStreamSource(stream);
    const analyser = audioCtx.createAnalyser();
    analyser.fftSize = 128;
    source.connect(analyser);

    const bufferLength = analyser.frequencyBinCount;
    const dataArray = new Uint8Array(bufferLength);
    const ctx = canvas.getContext("2d");

    function render() {
      animationId = requestAnimationFrame(render);
      analyser.getByteTimeDomainData(dataArray);
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = "#4ade80";
      ctx.beginPath();

      const sliceWidth = canvas.width / bufferLength;
      let x = 0;
      for (let i = 0; i < bufferLength; i++) {
        const v = dataArray[i] / 128.0;
        const y = (v * canvas.height) / 2;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
        x += sliceWidth;
      }
      ctx.lineTo(canvas.width, canvas.height / 2);
      ctx.stroke();
    }
    render();
  }

  drawIdleWave();

  recordBtn.addEventListener("click", async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      audioChunks = [];
      recordedBlob = null;
      secondsElapsed = 0;
      timerEl.textContent = "00:00";

      mediaRecorder = new MediaRecorder(stream);
      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) audioChunks.push(e.data);
      };
      mediaRecorder.onstop = () => {
        recordedBlob = new Blob(audioChunks, { type: "audio/webm" });
        const url = URL.createObjectURL(recordedBlob);
        audioPreview.src = url;
        audioPreview.style.display = "block";
        selectedFileLabel.textContent = `Recorded sample (${formatTime(secondsElapsed)})`;
        stream.getTracks().forEach((t) => t.stop());
        if (animationId) cancelAnimationFrame(animationId);
        drawIdleWave();
      };

      mediaRecorder.start();
      startVisualizer(stream);
      recordBtn.disabled = true;
      stopBtn.disabled = false;
      statusEl.textContent = "Recording in progress...";
      timerInterval = setInterval(() => {
        secondsElapsed += 1;
        timerEl.textContent = formatTime(secondsElapsed);
      }, 1000);
    } catch (err) {
      window.showToast("Microphone access unavailable. You can upload an audio file or run a sample screening.", true);
    }
  });

  stopBtn.addEventListener("click", () => {
    if (mediaRecorder && mediaRecorder.state !== "inactive") {
      mediaRecorder.stop();
    }
    clearInterval(timerInterval);
    recordBtn.disabled = false;
    stopBtn.disabled = true;
    statusEl.textContent = "Recording ready for screening";
  });

  if (dropzone && fileInput) {
    dropzone.addEventListener("click", () => fileInput.click());
    dropzone.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropzone.classList.add("dragover");
    });
    dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));
    dropzone.addEventListener("drop", (e) => {
      e.preventDefault();
      dropzone.classList.remove("dragover");
      if (e.dataTransfer.files.length) {
        fileInput.files = e.dataTransfer.files;
        handleFileSelected(e.dataTransfer.files[0]);
      }
    });
    fileInput.addEventListener("change", () => {
      if (fileInput.files.length) handleFileSelected(fileInput.files[0]);
    });
  }

  function handleFileSelected(file) {
    recordedBlob = null;
    selectedFileLabel.textContent = `Selected file: ${file.name}`;
    audioPreview.src = URL.createObjectURL(file);
    audioPreview.style.display = "block";
  }

  submitBtn.addEventListener("click", async () => {
    const childId = document.getElementById("childSelect")?.value || "1";
    const promptUsed = document.getElementById("promptSelect")?.value || "Free speech sample";
    const formData = new FormData();
    formData.append("child_id", childId);
    formData.append("prompt_used", promptUsed);
    formData.append("duration_seconds", String(secondsElapsed || 18));

    if (fileInput && fileInput.files.length) {
      formData.append("audio", fileInput.files[0]);
      formData.append("source_type", "upload");
    } else if (recordedBlob) {
      formData.append("audio", recordedBlob, `recording_${Date.now()}.webm`);
      formData.append("source_type", "microphone");
    } else {
      formData.append("source_type", "microphone");
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Running Placeholder Screening...";

    try {
      const res = await window.apiRequest("/api/recordings/upload", {
        method: "POST",
        body: formData,
      });
      window.showToast(res.message);
      setTimeout(() => {
        window.location.href = res.redirect || "/prediction";
      }, 650);
    } catch (err) {
      window.showToast(err.message, true);
      submitBtn.disabled = false;
      submitBtn.textContent = "Analyze Speech Sample";
    }
  });
});
