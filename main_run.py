import traceback
from code_files.capture_image_code import capture_image
from code_files.text_to_speech_code import text_to_speech
from code_files.voice_record_code import listen_to_voice
from db_codes.db_connection import connect_to_db
from deepface import DeepFace
import numpy as np
import cv2


# To use the VGG-Face model
model = DeepFace.build_model('Facenet512')

# Function to compare images
def compare_images(db_image, captured_image_path):
    """
    1. Compare_images function capture the user image and search in user database, if there is match in image
    then, it will redirect to 4th floor when the user says yes
    2. Model used for comparison is Facenet512
    :param db_image:
    :param captured_image_path:
    :return:
    """

    try:
        # Convert the db_image from bytea to an OpenCV image
        np_image = np.frombuffer(db_image, dtype=np.uint8)  # Convert bytea to numpy array
        db_image_decoded = cv2.imdecode(np_image, cv2.IMREAD_COLOR)  # Decode the numpy array to an image

        if db_image_decoded is None:
            print("Error decoding db_image.")
            return False

        result = DeepFace.verify(captured_image_path, db_image_decoded, distance_metric='cosine',
                                 enforce_detection=False)
        print(result)
        return result['verified']
    except Exception as e:
        error_message = traceback.format_exc()
        print(error_message)
        print("Error comparing images:", e)
        return False


# Main function to add or verify user
def main():
    conn = connect_to_db(db_config)
    if not conn:
        return

    cursor = conn.cursor()

    # Capture a new user image
    captured_image = capture_image()
    if captured_image is None:
        print("No image captured. Exiting.")
        return

    # Fetch all user data from the database
    cursor.execute("SELECT id, name, floor, image FROM users")
    users = cursor.fetchall()

    for user_id, name, floor, db_image in users:
        if compare_images(db_image, captured_image) == True:
            print(f"User Found: Name: {name}, Floor: {floor}")
            text = f'Welcome {name}, Would you like to go to default floor then say YES'
            text_to_speech(text)
            user_response = listen_to_voice()
            if "yes" in user_response.lower():
                text_to_speech(f"Redirecting to the default floor: {floor}")
                # Add your logic to allow access to the default floor
                return
            else:
                text_to_speech("Please enter the floor number manually.")
                # Add logic to handle manual floor number input here

            conn.close()
            return
        else:
            continue
    text_to_speech("Unknown user please register when you use lift")

if __name__ == "__main__":
    # Database connection details
    db_config = {
        "host": "localhost",
        "database": "smart_lift",
        "user": "postgres",
        "password": "12345"
    }

    main()

