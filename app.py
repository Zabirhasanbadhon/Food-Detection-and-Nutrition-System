"""
Food Detection & Nutrition System — Backend
===========================================
- YOLOv8n auto-downloads on first launch (no best.pt required).
- Nutrition comes from the local `nutrition_db.py` (fast, offline).
- Optional LLM fallback (Llama) is used ONLY for unknown labels, and results
  are cached so each label triggers at most one LLM call.
- Video processing samples frames instead of running on every frame.

"""

import os
import json
import base64
import tempfile
import threading
import uuid
from io import BytesIO
from typing import List, Tuple, Optional

import cv2
import numpy as np
from PIL import Image
from flask import Flask, request, jsonify, render_template

from ultralytics import YOLO

from nutrition_db import (
    lookup_or_empty,
    is_food,
    EMPTY_NUTRITION,
)


# ====================================================================
# App setup
# ====================================================================
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024  # 32 MB


# ====================================================================
# YOLO model — auto-downloads yolov8n.pt on first run
# ====================================================================
print("[startup] Loading YOLOv8n (auto-download if missing)...")
try:
    MODEL = YOLO("yolov8n.pt")
    print(f"[startup] YOLO ready — {len(MODEL.names)} classes.")
except Exception as e:
    print(f"[startup] YOLO failed to load: {e}")
    MODEL = None


# ====================================================================
# Optional LLM fallback (disabled by default)
# --------------------------------------------------------------------
# Set ENABLE_LLM = True and provide HF_TOKEN to enable Llama-generated
# nutrition for labels NOT present in nutrition_db.py.
# Leaving this disabled keeps the app fast and fully offline.
# ====================================================================
ENABLE_LLM = os.getenv("ENABLE_LLM", "false").lower() == "true"
LLM = None
LLM_TOKENIZER = None

if ENABLE_LLM:
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        hf_token = os.getenv("HF_TOKEN")
        if not hf_token:
            print("[startup] ENABLE_LLM=true but HF_TOKEN missing — skipping LLM.")
        else:
            _name = "meta-llama/Llama-3.2-1B-Instruct"
            LLM_TOKENIZER = AutoTokenizer.from_pretrained(_name, token=hf_token)
            LLM = AutoModelForCausalLM.from_pretrained(
                _name,
                torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
                device_map="auto" if torch.cuda.is_available() else "cpu",
                token=hf_token,
            )
            print("[startup] Llama loaded as optional fallback.")
    except Exception as e:
        print(f"[startup] LLM disabled due to error: {e}")
        LLM = None


# ====================================================================
# Nutrition cache + LLM fallback
# ====================================================================
_nutrition_cache: dict = {}
_nutrition_lock = threading.Lock()

CONF_THRESHOLD = 0.25       # lower a bit — UI shows confidence anyway
VIDEO_FRAME_STEP = 15       # process ~2 frames/sec at 30fps (fast enough)
VIDEO_MAX_FRAMES = 300      # hard cap on processed frames


def _llm_nutrition(label: str) -> Optional[dict]:
    """Query the LLM once for an unknown label. Returns None on failure."""
    if LLM is None or LLM_TOKENIZER is None:
        return None

    prompt = (
        f"You are a nutrition expert. Return ONLY a JSON object inside a "
        f"```json``` block for 100g of '{label}' with keys: "
        f"calories (int), carbohydrates{{total,sugars,fiber}}, "
        f"fats{{total,saturated,unsaturated}}, "
        f"proteins{{total,amino_acids{{lysine,methionine}}}}, "
        f"vitamins{{vitamin_a,vitamin_c,vitamin_d}}, "
        f"minerals{{calcium,iron,potassium}}, "
        f"sterols{{cholesterol,phytosterols}}. "
        f"All values numeric. No explanations."
    )

    try:
        import torch
        inputs = LLM_TOKENIZER(prompt, return_tensors="pt").to(LLM.device)
        with torch.no_grad():
            outputs = LLM.generate(
                **inputs,
                max_new_tokens=400,
                do_sample=False,
                pad_token_id=LLM_TOKENIZER.eos_token_id,
            )
        text = LLM_TOKENIZER.decode(outputs[0], skip_special_tokens=True)

        start = text.find("```json")
        end = text.find("```", start + 7)
        if start == -1 or end == -1:
            return None
        parsed = json.loads(text[start + 7:end].strip())
        return parsed
    except Exception as e:
        print(f"[LLM] Failed for '{label}': {e}")
        return None


def get_nutrition(label: str) -> dict:
    """
    Nutrition lookup order:
      1. In-memory cache
      2. Local nutrition database
      3. Optional LLM fallback (only for unknown labels)
      4. Empty structure
    """
    key = label.strip().lower()

    with _nutrition_lock:
        if key in _nutrition_cache:
            return _nutrition_cache[key]

    # Local DB first
    local = lookup_or_empty(key)
    if local != EMPTY_NUTRITION:
        with _nutrition_lock:
            _nutrition_cache[key] = local
        return local

    # Optional LLM fallback
    if LLM is not None:
        generated = _llm_nutrition(label)
        if generated:
            with _nutrition_lock:
                _nutrition_cache[key] = generated
            return generated

    # Fall back to empty structure
    with _nutrition_lock:
        _nutrition_cache[key] = dict(EMPTY_NUTRITION)
    return dict(EMPTY_NUTRITION)


# ====================================================================
# Image processing
# ====================================================================
def _detect(image_pil: Image.Image) -> Tuple[np.ndarray, List[dict]]:
    """Run YOLO and return (annotated BGR frame, list of food detections)."""
    if MODEL is None:
        arr = np.array(image_pil.convert("RGB"))[:, :, ::-1].copy()
        cv2.putText(arr, "Model unavailable", (40, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
        return arr, []

    results = MODEL.predict(source=image_pil, conf=CONF_THRESHOLD,
                            imgsz=640, verbose=False)
    r = results[0]
    annotated = r.plot()  # BGR

    detections: List[dict] = []
    if r.boxes is not None:
        for box in r.boxes:
            label = MODEL.names[int(box.cls[0])]
            if not is_food(label):
                continue
            detections.append({
                "label": label,
                "confidence": float(box.conf[0]),
                "box": [int(v) for v in box.xyxy[0].tolist()],
                "nutrition": get_nutrition(label),
            })
    return annotated, detections


def _encode_jpeg_b64(bgr: np.ndarray, quality: int = 85) -> str:
    ok, buf = cv2.imencode(".jpg", bgr, [cv2.IMWRITE_JPEG_QUALITY, quality])
    if not ok:
        return ""
    return base64.b64encode(buf.tobytes()).decode("ascii")


# ====================================================================
# Video processing (frame-sampled)
# ====================================================================
def _process_video(video_path: str) -> Tuple[List[str], List[dict]]:
    """
    Sample frames, annotate them, and collect unique food detections.
    Returns (list of base64 JPEG frames, list of aggregated detections).
    """
    if MODEL is None:
        return [], []

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return [], []

    frames_b64: List[str] = []
    best_conf: dict = {}   # label -> best confidence
    frame_idx = 0
    sampled = 0

    try:
        while sampled < VIDEO_MAX_FRAMES:
            ok, frame = cap.read()
            if not ok:
                break

            if frame_idx % VIDEO_FRAME_STEP == 0:
                pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                annotated_bgr, dets = _detect(pil)
                frames_b64.append(_encode_jpeg_b64(annotated_bgr, quality=80))
                for d in dets:
                    prev = best_conf.get(d["label"], 0.0)
                    if d["confidence"] > prev:
                        best_conf[d["label"]] = d["confidence"]
                sampled += 1

            frame_idx += 1
    finally:
        cap.release()

    aggregated = [
        {
            "label": label,
            "confidence": conf,
            "box": [0, 0, 0, 0],
            "nutrition": get_nutrition(label),
        }
        for label, conf in sorted(best_conf.items(), key=lambda kv: -kv[1])
    ]
    return frames_b64, aggregated


# ====================================================================
# Routes
# ====================================================================
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    if not file.filename:
        return jsonify({"error": "No file selected"}), 400

    mime = file.mimetype or ""

    # ------------------------ Image ------------------------
    if mime.startswith("image"):
        try:
            image = Image.open(file.stream).convert("RGB")
            annotated_bgr, detections = _detect(image)
            return jsonify({
                "image": _encode_jpeg_b64(annotated_bgr, quality=88),
                "detections": detections,
                "type": "image",
            })
        except Exception as e:
            print(f"[image] {e}")
            return jsonify({"error": f"Invalid image: {e}"}), 400

    # ------------------------ Video ------------------------
    if mime.startswith("video"):
        tmp_path = os.path.join(
            tempfile.gettempdir(), f"upload_{uuid.uuid4().hex}.mp4"
        )
        try:
            file.save(tmp_path)
            frames_b64, detections = _process_video(tmp_path)
            if not frames_b64:
                return jsonify({"error": "Could not process video"}), 400
            return jsonify({
                "frames": frames_b64,
                "detections": detections,
                "type": "video",
            })
        except Exception as e:
            print(f"[video] {e}")
            return jsonify({"error": f"Invalid video: {e}"}), 400
        finally:
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass

    return jsonify({"error": "Unsupported file type"}), 400


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": MODEL is not None,
        "llm_enabled": LLM is not None,
        "cached_labels": len(_nutrition_cache),
    })


# ====================================================================
# Entrypoint
# ====================================================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)