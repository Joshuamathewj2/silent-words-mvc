"""
emotion_model.py
----------------
Facial Emotion Recognition module for the Sign Language To Text application.

Design goals:
  - Completely independent from the hand-gesture / CNN pipeline.
  - Works on the full BGR webcam frame (NOT the thresholded ROI).
  - Gracefully degrades to ("Unknown", 0.0) if the FER library is missing
    or if no face is found in the frame.
  - Provides a smoothing buffer to reduce label flickering.
"""

from collections import deque

# ---------------------------------------------------------------------------
# Try to import FER.  If unavailable the module still loads but always returns
# ("Unknown", 0.0), so the main application is never blocked.
# ---------------------------------------------------------------------------
try:
    try:
        from fer import FER
    except ImportError:
        from fer.fer import FER
    _detector = FER(mtcnn=False)   # mtcnn=False uses faster Haar-cascade face detection
    _FER_AVAILABLE = True
    print("[EmotionModel] FER library loaded successfully.")
except Exception as _e:
    _detector = None
    _FER_AVAILABLE = False
    print(f"[EmotionModel] WARNING – FER not available ({_e}). "
          "Emotion detection will be disabled; sign recognition continues normally.")


# ---------------------------------------------------------------------------
# Rolling smoothing buffer
# ---------------------------------------------------------------------------
_BUFFER_SIZE = 5
_emotion_buffer: deque = deque(maxlen=_BUFFER_SIZE)


def _most_common(lst: list) -> str:
    """Return the most frequent element in a list."""
    if not lst:
        return "Unknown"
    return max(set(lst), key=lst.count)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def detect_emotion(frame) -> tuple:
    """
    Detect the dominant facial emotion in *frame*.

    Parameters
    ----------
    frame : numpy.ndarray
        Full BGR webcam frame (as returned by cv2.VideoCapture.read).

    Returns
    -------
    (emotion_label : str, confidence : float)
        emotion_label – e.g. "happy", "sad", "angry", "surprise",
                        "fear", "disgust", "neutral", or "Unknown".
        confidence   – value in [0.0, 1.0]; 0.0 when no face detected.
    """
    if not _FER_AVAILABLE or frame is None:
        return ("Unknown", 0.0)

    try:
        emotions = _detector.detect_emotions(frame)

        if not emotions:
            # No face detected – push "Unknown" into buffer but return immediately
            _emotion_buffer.append("Unknown")
            smoothed = _most_common(list(_emotion_buffer))
            return (smoothed, 0.0)

        # Use the first (most prominent) detected face
        face_emotions: dict = emotions[0].get("emotions", {})
        if not face_emotions:
            _emotion_buffer.append("Unknown")
            smoothed = _most_common(list(_emotion_buffer))
            return (smoothed, 0.0)

        dominant_emotion: str = max(face_emotions, key=face_emotions.get)
        confidence: float = round(float(face_emotions[dominant_emotion]), 3)

        _emotion_buffer.append(dominant_emotion)
        smoothed = _most_common(list(_emotion_buffer))

        # Return the smoothed label but the raw confidence of the current frame
        return (smoothed, confidence)

    except Exception as exc:
        # Never crash the main application
        print(f"[EmotionModel] Error during detection: {exc}")
        return ("Unknown", 0.0)
