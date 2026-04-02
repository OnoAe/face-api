from flask import Flask, request, jsonify
import face_recognition

app = Flask(__name__)

@app.route("/")
def home():
    return "Face API jalan"

@app.route("/recognize", methods=["POST"])
def recognize():
    file = request.files["image"]
    img = face_recognition.load_image_file(file)

    encodings = face_recognition.face_encodings(img)

    if len(encodings) == 0:
        return jsonify({"status": "no_face"})

    return jsonify({
        "status": "ok",
        "name": "dummy_user"
    })