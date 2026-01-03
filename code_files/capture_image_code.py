import cv2
import time

def capture_image():
    """
    Using opencv module to capture image
    :return:
    """
    # Initialize the video capture object for the first camera (index 0)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open the camera.")
        return None

    print("Camera will remain open for 4 seconds.")
    start_time = time.time()

    captured_frame = None

    while True:
        ret, frame = cap.read()
        cv2.imshow("Camera Feed", frame)
        cv2.waitKey(1)  # Refresh the display
        if not ret:
            print("Failed to capture video frame.")
            break



        # Capture the image automatically after 3 seconds
        if time.time() - start_time > 4:

            captured_frame = frame
            print("Image captured automatically after 3 seconds.")
            # Save the captured image to a file
            if captured_frame is not None:
               break

    cap.release()
    cv2.destroyAllWindows()

    if captured_frame is None:
        print("No image was captured.")
    return captured_frame

