def get_compass_point(angle: number):
    global index
    # Each direction covers 22.5 degrees
    index = int((angle + 11.25) / 22.5) % 16
    return compass_points[index]

def on_button_pressed_a():
    global direction, point
    direction = input.compass_heading()
    point = get_compass_point(direction)
    # Show compass point
    basic.show_string("" + (point))
    # Log direction to data logger
    datalogger.log(datalogger.create_cv("direction", direction))
    # Show numeric heading
    basic.show_number(direction)
input.on_button_pressed(Button.A, on_button_pressed_a)

point = ""
direction = 0
index = 0
compass_points: List[str] = []
# 16-point compass directions
compass_points = ["N",
    "NNE",
    "NE",
    "ENE",
    "E",
    "ESE",
    "SE",
    "SSE",
    "S",
    "SSW",
    "SW",
    "WSW",
    "W",
    "WNW",
    "NW",
    "NNW"]
# Calibrate compass once at start
input.calibrate_compass()