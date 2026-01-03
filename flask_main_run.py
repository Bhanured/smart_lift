import base64
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from code_files.text_to_speech_code import text_to_speech
from code_files.voice_record_code import listen_to_voice
from db_codes.db_connection import connect_to_db
from deepface import DeepFace
import numpy as np
import cv2
import traceback
import tempfile

app = Flask(__name__)
app.secret_key = 'your_unique_secret_key_here'  # Use a random secret key for production!

model = DeepFace.build_model('Facenet512')

db_config = {
    "host": "localhost",
    "database": "postgres",
    "user": "postgres",
    "password": "12345"
}

def compare_images(db_image, captured_image_path):
    try:
        np_image = np.frombuffer(db_image, dtype=np.uint8)
        db_image_decoded = cv2.imdecode(np_image, cv2.IMREAD_COLOR)

        # Resize to reduce memory usage
        db_image_decoded = cv2.resize(db_image_decoded, (160, 160))
        if db_image_decoded is None:
            return False

        result = DeepFace.verify(captured_image_path, db_image_decoded, distance_metric='cosine', enforce_detection=False)
        return result['verified']
    except Exception as e:
        print(traceback.format_exc())
        return False

@app.route('/process', methods=['POST'])
def process():
    try:
        data = request.json
        image_data = data.get('image')

        if not image_data:
            return jsonify({"error": "No image provided."}), 400

        # Decode base64 image
        image_data = image_data.split(',')[1]
        image_bytes = base64.b64decode(image_data)

        # Save image temporarily
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_image:
            temp_image.write(image_bytes)
            temp_image_path = temp_image.name

        conn = connect_to_db(db_config)
        if not conn:
            return jsonify({"error": "Database connection failed."}), 500

        cursor = conn.cursor()
        cursor.execute("SELECT id, name, floor, image FROM users")
        users = cursor.fetchall()

        flash('Processing...', 'info')
        for user_id, name, floor, db_image in users:
            if compare_images(db_image, temp_image_path):
                flash('Image is Matched', 'success')
                # print("Image is Matched")
                text = f'Welcome {name}, Would you like to go to default floor then say YES'
                text_to_speech(text)
                user_response = listen_to_voice()

                conn.close()
                if "yes" in user_response.lower():
                    text_to_speech(f"Redirecting to the default floor: {floor}")
                    return jsonify({"status": "success", "message": f"Redirecting to floor {floor}.", "floor": floor})
                else:
                    text_to_speech("Please enter the floor number manually.")
                    redirect_url = url_for('manually_floor')
                    return redirect(redirect_url)

        conn.close()
        return jsonify({"status": "unknown", "message": "Unknown user. Please register."})
    except Exception as e:
        print(traceback.format_exc())
        return jsonify({"error": "An error occurred.", "details": str(e)}), 500

@app.route('/manually_floor', methods=['GET'])
def manually_floor():
    return render_template('manually_enter.html')

@app.route('/floor_number', methods=['GET'])
def floor_number():
    floor_number_int = request.args.get('floor')  # Get query parameter from URL

    if floor_number_int:
        flash('Form submitted successfully!')
        text_to_speech(f"Going to {floor_number_int}")
        return render_template('manually_enter.html')
    else:
        return render_template('manually_enter.html')  # Ensure this file

@app.route('/')
def home():
    return render_template('compare.html')

if __name__ == "__main__":
    app.run()

