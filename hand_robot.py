import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import math

# =========================================================
# MEDIAPIPE SETUP
# =========================================================

MODEL_PATH = "hand_landmarker.task"

base_options = python.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)

landmarker = vision.HandLandmarker.create_from_options(options)


# =========================================================
# CAMERA
# =========================================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera could not be opened!")
    exit()

print("Camera started!")
print("Press Q to exit.")


# =========================================================
# FUNCTIONS
# =========================================================

def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) ** 2 +
        (point1.y - point2.y) ** 2
    )


def finger_is_up(hand, tip, pip):
    return hand[tip].y < hand[pip].y


def detect_gesture(hand):

    # Finger tips
    thumb_tip = 4
    index_tip = 8
    middle_tip = 12
    ring_tip = 16
    pinky_tip = 20

    # Finger PIP joints
    index_pip = 6
    middle_pip = 10
    ring_pip = 14
    pinky_pip = 18

    index_up = finger_is_up(hand, index_tip, index_pip)
    middle_up = finger_is_up(hand, middle_tip, middle_pip)
    ring_up = finger_is_up(hand, ring_tip, ring_pip)
    pinky_up = finger_is_up(hand, pinky_tip, pinky_pip)

    # Thumb
    thumb_up = hand[4].y < hand[3].y

    # -----------------------------------------------------
    # OPEN PALM
    # -----------------------------------------------------

    if (
        index_up
        and middle_up
        and ring_up
        and pinky_up
        and thumb_up
    ):
        return "OPEN PALM"

    # -----------------------------------------------------
    # FIST
    # -----------------------------------------------------

    if (
        not index_up
        and not middle_up
        and not ring_up
        and not pinky_up
    ):
        return "FIST"

    # -----------------------------------------------------
    # POINTING
    # -----------------------------------------------------

    if (
        index_up
        and not middle_up
        and not ring_up
        and not pinky_up
    ):
        return "POINTING"

    # -----------------------------------------------------
    # THUMB UP
    # -----------------------------------------------------

    if (
        thumb_up
        and not index_up
        and not middle_up
        and not ring_up
        and not pinky_up
    ):
        return "THUMBS UP"

    return "UNKNOWN"


# =========================================================
# MAIN LOOP
# =========================================================

timestamp = 0

while True:

    success, frame = camera.read()

    if not success:
        print("Could not read camera!")
        break

    # Mirror camera
    frame = cv2.flip(frame, 1)

    # Get dimensions
    height, width, _ = frame.shape

    # Convert BGR → RGB
    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    # MediaPipe image
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    # Timestamp
    timestamp += 33

    # Detect hand
    result = landmarker.detect_for_video(
        mp_image,
        timestamp
    )

    gesture = "NO HAND"

    # =====================================================
    # HAND DETECTED
    # =====================================================

    if result.hand_landmarks:

        hand = result.hand_landmarks[0]

        # Detect gesture
        gesture = detect_gesture(hand)

        # -------------------------------------------------
        # DRAW LANDMARKS
        # -------------------------------------------------

        for landmark in hand:

            x = int(landmark.x * width)
            y = int(landmark.y * height)

            cv2.circle(
                frame,
                (x, y),
                6,
                (0, 255, 0),
                -1
            )

        # -------------------------------------------------
        # DRAW CONNECTIONS
        # -------------------------------------------------

        connections = [

            # Thumb
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),

            # Index
            (0, 5),
            (5, 6),
            (6, 7),
            (7, 8),

            # Middle
            (0, 9),
            (9, 10),
            (10, 11),
            (11, 12),

            # Ring
            (0, 13),
            (13, 14),
            (14, 15),
            (15, 16),

            # Pinky
            (0, 17),
            (17, 18),
            (18, 19),
            (19, 20),

            # Palm
            (5, 9),
            (9, 13),
            (13, 17)
        ]

        for start, end in connections:

            x1 = int(hand[start].x * width)
            y1 = int(hand[start].y * height)

            x2 = int(hand[end].x * width)
            y2 = int(hand[end].y * height)

            cv2.line(
                frame,
                (x1, y1),
                (x2, y2),
                (255, 0, 0),
                2
            )

    # =====================================================
    # DISPLAY GESTURE
    # =====================================================

    cv2.rectangle(
        frame,
        (10, 10),
        (500, 110),
        (20, 20, 20),
        -1
    )

    cv2.putText(
        frame,
        "HAND GESTURE ROBOT",
        (25, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 255),
        2
    )

    cv2.putText(
        frame,
        "Gesture: " + gesture,
        (25, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "Press Q to exit",
        (20, height - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # Show window
    cv2.imshow(
        "Hand Gesture Robot",
        frame
    )

    # Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# =========================================================
# CLEANUP
# =========================================================

camera.release()
cv2.destroyAllWindows()
landmarker.close()