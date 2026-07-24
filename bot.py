import sys
import json
import urllib.request
import urllib.error
import time

ROBOT_URL = "http://192.168.11.1"

COMMANDS = {
    "lamp-on": ("/api/v1/lamp", {"state": 1}),
    "lamp-off": ("/api/v1/lamp", {"state": 0}),

    "forward": ("/api/v1/control", {"x": 0, "y": -1}),
    "back": ("/api/v1/control", {"x": 0.0, "y": 1}),
    "left": ("/api/v1/control", {"x": -0.69, "y": -0.49}),
    "right": ("/api/v1/control", {"x": 0.69, "y": -0.49}),
    "stop": ("/api/v1/control", {"x": 0, "y": 0}),
}


def send_request(endpoint: str, data: dict, silent=False) -> bool:
    body = json.dumps(data).encode("utf-8")

    request = urllib.request.Request(
        url=f"{ROBOT_URL}{endpoint}",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=0.25) as response:
            response.read()  # We don't actually need the response body

            if not silent:
                print(f"Success: HTTP {response.status}")

            return True

    except urllib.error.HTTPError as error:
        print(f"HTTP error: {error.code} {error.reason}")
        return False

    except urllib.error.URLError as error:
        print(f"Connection error: {error.reason}")
        return False

    except TimeoutError:
        print("Request timed out.")
        return False

def stop_robot() -> None:
    for _ in range(5):
        send_request(
            "/api/v1/control",
            {"x": 0, "y": 0},
            silent=True,
        )
        time.sleep(0.05)


def move_steps(command: str, successful_steps: int) -> bool:
    endpoint, data = COMMANDS[command]
    completed_steps = 0
    failed_attempts = 0

    print(f"Moving {command}...")

    while completed_steps < successful_steps:
        success = send_request(endpoint, data, silent=True)
        
        if success:
            completed_steps += 1
            failed_attempts = 0
            time.sleep(0.05)
        else:
            failed_attempts += 1
            print(f"Network interruption — retrying {command}...")

            if failed_attempts >= 10:
                print("Too many network failures. Route stopped.")
                stop_robot()
                return False

            # Retry almost immediately after a failed request
            time.sleep(0.01)

    stop_robot()
    time.sleep(0.5)
    return True

def main() -> None:
    if len(sys.argv) != 2:
        print("Usage:")
        print("python3 bot.py lamp-on")
        print("python3 bot.py lamp-off")
        print("python3 bot.py forward")
        print("python3 bot.py back")
        print("python3 bot.py left")
        print("python3 bot.py right")
        print("python3 bot.py stop")
        print("python3 bot.py route")
        return

    command = sys.argv[1].lower()

    if command == "route":
        print("Starting route...")

        if not move_steps("forward", 10):
            return

        # if not move_steps("right", 10):
        #     return

        print("Route complete.")
        return

    if command not in COMMANDS:
        print(f"Unknown command: {command}")
        print("Available commands:")
        print(", ".join(COMMANDS.keys()))
        return

    endpoint, data = COMMANDS[command]

    if endpoint == "/api/v1/control":
        print(f"Executing '{command}'...")

        for i in range(20):
            send_request(endpoint, data, silent=True)
            time.sleep(0.01)

        send_request(
            "/api/v1/control",
            {"x": 0, "y": 0},
            silent=True,
        )

        print("Success: HTTP 200")
    else:
        send_request(endpoint, data)


if __name__ == "__main__":
    main()