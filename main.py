import cv2
import mediapipe as mp
import tkinter as tk
import math
import threading
import time


# ============================================================
# MEDIAPIPE
# ============================================================

MODEL_PATH = "hand_landmarker.task"

base_options = mp.tasks.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = mp.tasks.vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)

landmarker = mp.tasks.vision.HandLandmarker.create_from_options(
    options
)


# ============================================================
# WINDOW
# ============================================================

root = tk.Tk()

root.title("NEO-X | AI HAND CONTROL ROBOT")

root.geometry("1200x800")

root.configure(
    bg="#050914"
)


# ============================================================
# CANVAS
# ============================================================

canvas = tk.Canvas(
    root,
    width=1200,
    height=800,
    bg="#050914",
    highlightthickness=0
)

canvas.pack()


# ============================================================
# ROBOT VARIABLES
# ============================================================

robot_x = 600
robot_y = 430

target_x = 600

target_left_arm = 25
target_right_arm = 155

left_arm = 25
right_arm = 155

finger_count = 0

gesture_name = "NO HAND"

tracking = False

fps = 0


# ============================================================
# SMOOTHING
# ============================================================

def smooth(current, target, speed=0.12):

    return current + (
        target - current
    ) * speed


# ============================================================
# FINGER DETECTION
# ============================================================

def count_fingers(hand):

    count = 0

    # Index

    if hand[8].y < hand[6].y:
        count += 1

    # Middle

    if hand[12].y < hand[10].y:
        count += 1

    # Ring

    if hand[16].y < hand[14].y:
        count += 1

    # Pinky

    if hand[20].y < hand[18].y:
        count += 1

    # Thumb

    if hand[4].x > hand[3].x:
        count += 1

    return count


# ============================================================
# DRAW GRID
# ============================================================

def draw_background():

    canvas.delete("background")

    # Grid

    for x in range(0, 1200, 40):

        canvas.create_line(
            x,
            0,
            x,
            800,
            fill="#0b1830",
            tags="background"
        )

    for y in range(0, 800, 40):

        canvas.create_line(
            0,
            y,
            1200,
            y,
            fill="#0b1830",
            tags="background"
        )

    # Horizontal scanning lines

    for y in range(0, 800, 80):

        canvas.create_line(
            0,
            y,
            1200,
            y,
            fill="#102544",
            tags="background"
        )


# ============================================================
# ROBOT
# ============================================================

def draw_robot():

    canvas.delete("robot")

    # ========================================================
    # SHADOW
    # ========================================================

    canvas.create_oval(
        robot_x - 180,
        680,
        robot_x + 180,
        715,
        fill="#02040a",
        outline="",
        tags="robot"
    )

    # ========================================================
    # LEGS
    # ========================================================

    canvas.create_line(
        robot_x - 45,
        545,
        robot_x - 80,
        665,
        fill="#16d9ff",
        width=28,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_line(
        robot_x + 45,
        545,
        robot_x + 80,
        665,
        fill="#16d9ff",
        width=28,
        capstyle=tk.ROUND,
        tags="robot"
    )

    # Feet

    canvas.create_oval(
        robot_x - 115,
        650,
        robot_x - 45,
        690,
        fill="#087da0",
        outline="#19e5ff",
        width=3,
        tags="robot"
    )

    canvas.create_oval(
        robot_x + 45,
        650,
        robot_x + 115,
        690,
        fill="#087da0",
        outline="#19e5ff",
        width=3,
        tags="robot"
    )

    # ========================================================
    # BODY
    # ========================================================

    canvas.create_rectangle(
        robot_x - 115,
        350,
        robot_x + 115,
        550,
        fill="#0b1629",
        outline="#19e5ff",
        width=4,
        tags="robot"
    )

    # Inner body

    canvas.create_rectangle(
        robot_x - 95,
        370,
        robot_x + 95,
        530,
        outline="#123b55",
        width=2,
        tags="robot"
    )

    # ========================================================
    # CHEST CORE
    # ========================================================

    pulse = 15 + int(
        math.sin(time.time() * 5) * 5
    )

    canvas.create_oval(
        robot_x - pulse,
        425 - pulse,
        robot_x + pulse,
        425 + pulse,
        fill="#00eaff",
        outline="",
        tags="robot"
    )

    canvas.create_text(
        robot_x,
        480,
        text="NEO-X",
        fill="#19e5ff",
        font=("Consolas", 18, "bold"),
        tags="robot"
    )

    # ========================================================
    # HEAD
    # ========================================================

    canvas.create_rectangle(
        robot_x - 95,
        180,
        robot_x + 95,
        330,
        fill="#0d1d33",
        outline="#19e5ff",
        width=4,
        tags="robot"
    )

    # Head inner

    canvas.create_rectangle(
        robot_x - 75,
        200,
        robot_x + 75,
        310,
        outline="#14425e",
        width=2,
        tags="robot"
    )

    # ========================================================
    # EYES
    # ========================================================

    eye_glow = "#00ffcc"

    canvas.create_oval(
        robot_x - 60,
        235,
        robot_x - 25,
        270,
        fill=eye_glow,
        outline="",
        tags="robot"
    )

    canvas.create_oval(
        robot_x + 25,
        235,
        robot_x + 60,
        270,
        fill=eye_glow,
        outline="",
        tags="robot"
    )

    # ========================================================
    # ANTENNA
    # ========================================================

    canvas.create_line(
        robot_x,
        180,
        robot_x,
        135,
        fill="#19e5ff",
        width=5,
        tags="robot"
    )

    canvas.create_oval(
        robot_x - 12,
        120,
        robot_x + 12,
        144,
        fill="#ff2e63",
        outline="",
        tags="robot"
    )

    # ========================================================
    # ARMS
    # ========================================================

    arm_length = 145

    # LEFT

    angle = math.radians(left_arm)

    lx = (
        robot_x - 115
        + math.cos(angle) * arm_length
    )

    ly = (
        390
        + math.sin(angle) * arm_length
    )

    canvas.create_line(
        robot_x - 115,
        390,
        lx,
        ly,
        fill="#16d9ff",
        width=25,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_oval(
        lx - 23,
        ly - 23,
        lx + 23,
        ly + 23,
        fill="#087da0",
        outline="#19e5ff",
        width=3,
        tags="robot"
    )

    # RIGHT

    angle = math.radians(right_arm)

    rx = (
        robot_x + 115
        + math.cos(angle) * arm_length
    )

    ry = (
        390
        + math.sin(angle) * arm_length
    )

    canvas.create_line(
        robot_x + 115,
        390,
        rx,
        ry,
        fill="#16d9ff",
        width=25,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_oval(
        rx - 23,
        ry - 23,
        rx + 23,
        ry + 23,
        fill="#087da0",
        outline="#19e5ff",
        width=3,
        tags="robot"
    )


# ============================================================
# HUD
# ============================================================

def draw_hud():

    canvas.delete("hud")

    # Top title

    canvas.create_text(
        600,
        35,
        text="N E O - X",
        fill="#19e5ff",
        font=("Consolas", 28, "bold"),
        tags="hud"
    )

    canvas.create_text(
        600,
        70,
        text="AI HAND GESTURE CONTROL SYSTEM",
        fill="#6387a6",
        font=("Consolas", 12),
        tags="hud"
    )

    # Left panel

    canvas.create_rectangle(
        25,
        130,
        280,
        330,
        fill="#07111f",
        outline="#123d59",
        width=2,
        tags="hud"
    )

    canvas.create_text(
        50,
        160,
        text="SYSTEM STATUS",
        anchor="w",
        fill="#19e5ff",
        font=("Consolas", 14, "bold"),
        tags="hud"
    )

    status = "● ONLINE" if tracking else "○ WAITING"

    canvas.create_text(
        50,
        200,
        text=status,
        anchor="w",
        fill="#00ffcc",
        font=("Consolas", 15, "bold"),
        tags="hud"
    )

    canvas.create_text(
        50,
        240,
        text=f"FINGERS : {finger_count}",
        anchor="w",
        fill="#b6d8ed",
        font=("Consolas", 13),
        tags="hud"
    )

    canvas.create_text(
        50,
        275,
        text=f"FPS     : {fps}",
        anchor="w",
        fill="#b6d8ed",
        font=("Consolas", 13),
        tags="hud"
    )

    # Right panel

    canvas.create_rectangle(
        920,
        130,
        1175,
        330,
        fill="#07111f",
        outline="#123d59",
        width=2,
        tags="hud"
    )

    canvas.create_text(
        945,
        160,
        text="GESTURE",
        anchor="w",
        fill="#19e5ff",
        font=("Consolas", 14, "bold"),
        tags="hud"
    )

    canvas.create_text(
        945,
        215,
        text=gesture_name,
        anchor="w",
        fill="#00ffcc",
        font=("Consolas", 16, "bold"),
        tags="hud"
    )

    # Bottom

    canvas.create_text(
        600,
        760,
        text="MOVE YOUR HAND  •  SHOW 0-5 FINGERS  •  ROBOT FOLLOWS",
        fill="#46677f",
        font=("Consolas", 11),
        tags="hud"
    )


# ============================================================
# GESTURE ACTION
# ============================================================

def update_robot():

    global left_arm
    global right_arm
    global robot_x

    left_arm = smooth(
        left_arm,
        target_left_arm,
        0.10
    )

    right_arm = smooth(
        right_arm,
        target_right_arm,
        0.10
    )

    robot_x = smooth(
        robot_x,
        target_x,
        0.08
    )

    draw_background()

    draw_robot()

    draw_hud()

    root.after(
        16,
        update_robot
    )


# ============================================================
# CAMERA
# ============================================================

def camera_loop():

    global target_x
    global target_left_arm
    global target_right_arm
    global finger_count
    global gesture_name
    global tracking
    global fps

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():

        print("Camera not found")

        return

    timestamp = 0

    last_time = time.time()

    frames = 0

    while True:

        success, frame = camera.read()

        if not success:
            break

        frame = cv2.flip(
            frame,
            1
        )

        h, w, _ = frame.shape

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp += 33

        result = landmarker.detect_for_video(
            mp_image,
            timestamp
        )

        tracking = False

        if result.hand_landmarks:

            tracking = True

            hand = result.hand_landmarks[0]

            # Finger count

            fingers = count_fingers(
                hand
            )

            finger_count = fingers

            gesture_name = (
                f"{fingers} FINGER"
                if fingers == 1
                else f"{fingers} FINGERS"
            )

            # ------------------------------------------------
            # HAND POSITION
            # ------------------------------------------------

            wrist = hand[0]

            target_x = (
                300
                + wrist.x * 600
            )

            # ------------------------------------------------
            # ROBOT ARM ACTIONS
            # ------------------------------------------------

            if fingers == 0:

                target_left_arm = 20
                target_right_arm = 160

            elif fingers == 1:

                target_left_arm = -80
                target_right_arm = 160

            elif fingers == 2:

                target_left_arm = -100
                target_right_arm = 100

            elif fingers == 3:

                target_left_arm = -120
                target_right_arm = 60

            elif fingers == 4:

                target_left_arm = -140
                target_right_arm = 40

            elif fingers == 5:

                target_left_arm = -150
                target_right_arm = -30

            # ------------------------------------------------
            # DRAW HAND
            # ------------------------------------------------

            for point in hand:

                x = int(
                    point.x * w
                )

                y = int(
                    point.y * h
                )

                cv2.circle(
                    frame,
                    (x, y),
                    5,
                    (0, 255, 255),
                    -1
                )

            # Hand center

            cx = int(
                wrist.x * w
            )

            cy = int(
                wrist.y * h
            )

            cv2.circle(
                frame,
                (cx, cy),
                12,
                (0, 255, 0),
                2
            )

        else:

            finger_count = 0

            gesture_name = "NO HAND"

        # ----------------------------------------------------
        # FPS
        # ----------------------------------------------------

        frames += 1

        current_time = time.time()

        if current_time - last_time >= 1:

            fps = frames

            frames = 0

            last_time = current_time

        # ----------------------------------------------------
        # CAMERA WINDOW
        # ----------------------------------------------------

        cv2.putText(
            frame,
            "NEO-X HAND TRACKING",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Fingers: {finger_count}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "Camera Tracking",
            frame
        )

        if (
            cv2.waitKey(1)
            & 0xFF
            == ord("q")
        ):

            break

    camera.release()

    cv2.destroyAllWindows()


# ============================================================
# START
# ============================================================

draw_background()

draw_robot()

draw_hud()


thread = threading.Thread(
    target=camera_loop,
    daemon=True
)

thread.start()


update_robot()


root.mainloop()


landmarker.close()