
const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const startBtn = document.getElementById('start-btn');
const stopBtn = document.getElementById('stop-btn');
const charOutput = document.getElementById('char-output');
const sentenceOutput = document.getElementById('sentence-output');
const statusDot = document.getElementById('status-dot');
const statusText = document.getElementById('status-text');
const latencyVal = document.getElementById('latency-val');
const latencyBar = document.getElementById('latency-bar');
const clearBtn = document.getElementById('clear-btn');

let stream = null;
let isStarted = false;
let inferenceInterval = null;
let currentWord = "";
let currentSentence = "";
let lastPrediction = "";
let frameCounter = 0;

// Configuration
const INFERENCE_FREQ_MS = 200; // Capture frame every 200ms
const API_URL = 'http://localhost:8000/predict';

async function startSystem() {
    try {
        stream = await navigator.mediaDevices.getUserMedia({ 
            video: { 
                facingMode: 'user',
                width: { ideal: 1280 },
                height: { ideal: 720 }
            } 
        });
        video.srcObject = stream;
        
        statusDot.classList.replace('bg-red-500', 'bg-green-500');
        statusText.innerText = "System Active";
        startBtn.innerText = "Active";
        startBtn.disabled = true;
        isStarted = true;
        
        // Start Inference Loop
        inferenceInterval = setInterval(processFrame, INFERENCE_FREQ_MS);
        console.log("[App] System initialized successfully.");
    } catch (err) {
        console.error("[App] Camera access denied:", err);
        alert("Camera access is required for this system to function.");
    }
}

function stopSystem() {
    if (stream) {
        stream.getTracks().forEach(track => track.stop());
    }
    clearInterval(inferenceInterval);
    video.srcObject = null;
    statusDot.classList.replace('bg-green-500', 'bg-red-500');
    statusText.innerText = "System Offline";
    startBtn.innerText = "Initialize System";
    startBtn.disabled = false;
    isStarted = false;
    console.log("[App] System stopped.");
}

async function processFrame() {
    if (!isStarted) return;

    const startTime = performance.now();

    // 1. Prepare Canvas
    const ctx = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    
    // Draw current video frame to hidden canvas
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    
    // 2. Extract ROI (Simulate the right-half crop of desktop app)
    // Desktop ROI was roughly the right half of the frame
    const roiWidth = canvas.width / 2;
    const roiHeight = canvas.height / 2;
    const roiX = canvas.width - roiWidth - 10;
    const roiY = 10;

    const roiCanvas = document.createElement('canvas');
    roiCanvas.width = roiWidth;
    roiCanvas.height = roiHeight;
    roiCanvas.getContext('2d').drawImage(canvas, roiX, roiY, roiWidth, roiHeight, 0, 0, roiWidth, roiHeight);

    // 3. Convert to Blob and send
    roiCanvas.toBlob(async (blob) => {
        const formData = new FormData();
        formData.append('file', blob, 'frame.jpg');

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                body: formData
            });
            const data = await response.json();
            
            if (data.prediction) {
                updateOutput(data.prediction);
            }

            // Update Metrics
            const endTime = performance.now();
            const latency = Math.round(endTime - startTime);
            latencyVal.innerText = `${latency}ms`;
            latencyBar.style.width = `${Math.min(latency / 5, 100)}%`;
            
        } catch (err) {
            console.error("[App] Prediction failed:", err);
        }
    }, 'image/jpeg', 0.8);
}

function updateOutput(pred) {
    if (pred === "blank") {
        if (lastPrediction !== "blank" && currentWord.length > 0) {
            currentSentence += " " + currentWord;
            currentWord = "";
            sentenceOutput.innerText = currentSentence;
        }
        charOutput.innerText = "—";
    } else {
        charOutput.innerText = pred;
        
        // Simple smoothing: only add if current prediction is stable (seen twice) 
        // or just add directly for responsiveness
        if (pred !== lastPrediction) {
            currentWord += pred;
            sentenceOutput.innerText = (currentSentence + " " + currentWord).trim();
        }
    }
    lastPrediction = pred;
}

startBtn.addEventListener('click', startSystem);
stopBtn.addEventListener('click', stopSystem);
clearBtn.addEventListener('click', () => {
    currentWord = "";
    currentSentence = "";
    sentenceOutput.innerText = "Waiting for input...";
    charOutput.innerText = "—";
});
