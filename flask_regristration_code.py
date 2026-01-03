from flask import Flask, render_template, request, redirect, url_for, flash
import base64
from db_codes.db_connection import connect_to_db

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Database configuration
db_config = {
    "host": "localhost",
    "database": "postgres",
    "user": "postgres",
    "password": "12345"
}


@app.route('/')
def index():
    return render_template('register.html')


@app.route('/register', methods=['POST'])
def register():
    name = request.form.get('name')
    floor = request.form.get('floor')
    image_data = request.form.get('image')  # Captured image from the frontend

    if not name or not floor or not image_data:
        flash("All fields are required!")
        return redirect(url_for('index'))

    # Decode the base64 image
    image_data = base64.b64decode(image_data.split(',')[1])

    # Save the user data to the database
    try:
        conn = connect_to_db(db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, floor, image) VALUES (%s, %s, %s)",
            (name, floor, image_data)
        )
        conn.commit()
        flash(f"User '{name}' registered successfully!")
    except Exception as e:

        flash(f"Error: {str(e)}")
    finally:
        conn.close()

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)


