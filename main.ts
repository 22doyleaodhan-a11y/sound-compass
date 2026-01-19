function get_compass_point(angle: number): string {
    
    //  Each direction covers 22.5 degrees
    index = Math.trunc((angle + 11.25) / 22.5) % 16
    return compass_points[index]
}

input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    direction = input.compassHeading()
    point = get_compass_point(direction)
    //  Show compass point
    basic.showString("" + point)
    //  Log direction to data logger
    datalogger.log(datalogger.createCV("direction", direction))
    //  Show numeric heading
    basic.showNumber(direction)
})
let point = ""
let direction = 0
let index = 0
let compass_points : string[] = []
//  16-point compass directions
compass_points = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
//  Calibrate compass once at start
input.calibrateCompass()
