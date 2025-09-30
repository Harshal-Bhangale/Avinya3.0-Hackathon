import cv2
import json
import time
import threading
from collections import Counter

import numpy as np
from deepface import DeepFace
from flask import Flask, jsonify
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

mood_history = []
current_emotion = "Neutral"
webcam_running = False


def detect_emotion(frame):
    try:
        result = DeepFace.analyze(frame, actions=["emotion"], enforce_detection=False)
        return result[0]["dominant_emotion"]
    except Exception:
        return "No face detected"


def analyze_mood():
    if len(mood_history) == 0:
        return "No data yet."

    mood_counts = Counter(mood_history)
    most_common_mood = mood_counts.most_common(1)[0][0]

    stress_indicators = ["angry", "fear", "sad"]
    calm_indicators = ["happy", "neutral"]

    if most_common_mood in stress_indicators:
        return f"High stress detected! Your common mood: {most_common_mood}"
    if most_common_mood in calm_indicators:
        return f"Stable mood detected! Your common mood: {most_common_mood}"
    return f"Mood analysis: {most_common_mood}"


def start_webcam():
    global current_emotion, webcam_running
    if webcam_running:
        return {"message": "Webcam is already running!"}

    webcam_running = True
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        webcam_running = False
        return {"error": "Error: Could not access the webcam."}

    start_time = time.time()
    while time.time() - start_time < 10:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        emotion = detect_emotion(frame)
        mood_history.append(emotion)
        current_emotion = emotion

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    with open("mood_log.json", "w") as f:
        json.dump(mood_history, f)

    webcam_running = False
    return {"message": "Webcam analysis completed!"}


@app.route('/emotion', methods=['GET'])
def get_emotion():
    return jsonify({"current_emotion": current_emotion})


@app.route('/mood-history', methods=['GET'])
def get_mood_history():
    return jsonify({"mood_history": mood_history, "summary": analyze_mood()})


@app.route('/start-webcam', methods=['POST'])
def trigger_webcam():
    webcam_thread = threading.Thread(target=start_webcam)
    webcam_thread.start()
    return jsonify({"message": "Webcam analysis started!"})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

