import cv2
from code_files.capture_image_code import capture_image
from db_codes.db_connection import connect_to_db


def register():
    """
    1. Register function will register new user by capturing they image and floor number.
    :return:
    """
    conn = connect_to_db(db_config)
    cursor = conn.cursor()

    # Capture a new user image
    captured_image = capture_image()
    # If no match, add a new user
    new_name = input("Enter the name of the new user: ")
    new_floor = input("Enter the floor number: ")

    # Convert the captured frame to binary
    _, buffer = cv2.imencode('.jpg', captured_image)
    binary_image = buffer.tobytes()

    # Insert new user data into the database
    cursor.execute("INSERT INTO users (name, floor, image) VALUES (%s, %s, %s)", (new_name, new_floor, binary_image))
    conn.commit()

    print(f"New user added: Name: {new_name}, Floor: {new_floor}")

    conn.close()


if __name__ == "__main__":
    # Database connection details
    db_config = {
        "host": "localhost",
        "database": "postgres",
        "user": "postgres",
        "password": "12345"
    }
    register()


