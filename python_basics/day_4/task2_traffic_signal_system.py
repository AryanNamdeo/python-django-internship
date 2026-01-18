# Traffic Signal System using match-case

def traffic_action(color):
    match color.lower():        # Convert to lowercase to handle case insensitivity
        case "red":
            return "Stop"
        case "yellow":
            return "Ready"
        case "green":
            return "Go"
        case _:
            return "Invalid signal"