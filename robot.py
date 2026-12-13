import tkinter as tk
import math


# =========================================================
# ROBOT WINDOW
# =========================================================

root = tk.Tk()

root.title("AI Hand Gesture Robot")
root.geometry("1000x700")
root.configure(bg="#101827")


# =========================================================
# CANVAS
# =========================================================

canvas = tk.Canvas(
    root,
    width=1000,
    height=700,
    bg="#101827",
    highlightthickness=0
)

canvas.pack()


# =========================================================
# ROBOT POSITION
# =========================================================

robot_x = 500
robot_y = 360

left_arm_angle = 0
right_arm_angle = 0


# =========================================================
# DRAW ROBOT
# =========================================================

def draw_robot():

    canvas.delete("robot")

    # -------------------------
    # Robot shadow
    # -------------------------

    canvas.create_oval(
        robot_x - 150,
        600,
        robot_x + 150,
        640,
        fill="#080c14",
        outline="",
        tags="robot"
    )

    # -------------------------
    # Legs
    # -------------------------

    canvas.create_line(
        robot_x - 45,
        510,
        robot_x - 70,
        600,
        fill="#00d9ff",
        width=25,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_line(
        robot_x + 45,
        510,
        robot_x + 70,
        600,
        fill="#00d9ff",
        width=25,
        capstyle=tk.ROUND,
        tags="robot"
    )

    # Feet

    canvas.create_oval(
        robot_x - 95,
        585,
        robot_x - 40,
        615,
        fill="#008db5",
        outline="",
        tags="robot"
    )

    canvas.create_oval(
        robot_x + 40,
        585,
        robot_x + 95,
        615,
        fill="#008db5",
        outline="",
        tags="robot"
    )

    # -------------------------
    # Body
    # -------------------------

    canvas.create_rectangle(
        robot_x - 100,
        330,
        robot_x + 100,
        520,
        fill="#18283d",
        outline="#00d9ff",
        width=4,
        tags="robot"
    )

    # Chest display

    canvas.create_rectangle(
        robot_x - 55,
        380,
        robot_x + 55,
        435,
        fill="#071018",
        outline="#00d9ff",
        width=2,
        tags="robot"
    )

    canvas.create_text(
        robot_x,
        408,
        text="AI",
        fill="#00d9ff",
        font=("Arial", 22, "bold"),
        tags="robot"
    )

    # -------------------------
    # Head
    # -------------------------

    canvas.create_rectangle(
        robot_x - 85,
        190,
        robot_x + 85,
        320,
        fill="#263b55",
        outline="#00d9ff",
        width=4,
        tags="robot"
    )

    # -------------------------
    # Eyes
    # -------------------------

    canvas.create_oval(
        robot_x - 55,
        225,
        robot_x - 20,
        260,
        fill="#00ffcc",
        outline="",
        tags="robot"
    )

    canvas.create_oval(
        robot_x + 20,
        225,
        robot_x + 55,
        260,
        fill="#00ffcc",
        outline="",
        tags="robot"
    )

    # -------------------------
    # Antenna
    # -------------------------

    canvas.create_line(
        robot_x,
        190,
        robot_x,
        150,
        fill="#00d9ff",
        width=5,
        tags="robot"
    )

    canvas.create_oval(
        robot_x - 10,
        135,
        robot_x + 10,
        155,
        fill="#ff4d6d",
        outline="",
        tags="robot"
    )

    # -------------------------
    # ARMS
    # -------------------------

    arm_length = 130

    # Left arm

    left_angle = math.radians(left_arm_angle)

    left_x = robot_x - 100 + math.cos(left_angle) * arm_length
    left_y = 380 + math.sin(left_angle) * arm_length

    canvas.create_line(
        robot_x - 100,
        380,
        left_x,
        left_y,
        fill="#00d9ff",
        width=22,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_oval(
        left_x - 20,
        left_y - 20,
        left_x + 20,
        left_y + 20,
        fill="#008db5",
        outline="#00d9ff",
        width=3,
        tags="robot"
    )

    # Right arm

    right_angle = math.radians(right_arm_angle)

    right_x = robot_x + 100 + math.cos(right_angle) * arm_length
    right_y = 380 + math.sin(right_angle) * arm_length

    canvas.create_line(
        robot_x + 100,
        380,
        right_x,
        right_y,
        fill="#00d9ff",
        width=22,
        capstyle=tk.ROUND,
        tags="robot"
    )

    canvas.create_oval(
        right_x - 20,
        right_y - 20,
        right_x + 20,
        right_y + 20,
        fill="#008db5",
        outline="#00d9ff",
        width=3,
        tags="robot"
    )


# =========================================================
# INITIAL ROBOT
# =========================================================

draw_robot()


# =========================================================
# TEST BUTTONS
# =========================================================

def open_hand():

    global left_arm_angle
    global right_arm_angle

    left_arm_angle = -120
    right_arm_angle = -60

    draw_robot()


def fist():

    global left_arm_angle
    global right_arm_angle

    left_arm_angle = 20
    right_arm_angle = 160

    draw_robot()


def point():

    global left_arm_angle
    global right_arm_angle

    left_arm_angle = 0
    right_arm_angle = 180

    draw_robot()


def celebrate():

    global left_arm_angle
    global right_arm_angle

    left_arm_angle = -140
    right_arm_angle = -40

    draw_robot()


# =========================================================
# BUTTONS
# =========================================================

canvas.create_text(
    500,
    40,
    text="AI HAND GESTURE ROBOT",
    fill="#00d9ff",
    font=("Arial", 28, "bold")
)

canvas.create_text(
    500,
    80,
    text="Virtual Robot Controller",
    fill="#9aa9bd",
    font=("Arial", 14)
)


button_y = 660

buttons = [
    ("OPEN PALM", open_hand),
    ("FIST", fist),
    ("POINT", point),
    ("THUMBS UP", celebrate)
]

x_positions = [250, 400, 600, 750]

for i in range(len(buttons)):

    text, command = buttons[i]

    button = tk.Button(
        root,
        text=text,
        command=command,
        bg="#16283d",
        fg="#00d9ff",
        activebackground="#00d9ff",
        activeforeground="#101827",
        font=("Arial", 10, "bold"),
        width=12
    )

    canvas.create_window(
        x_positions[i],
        button_y,
        window=button
    )


root.mainloop()