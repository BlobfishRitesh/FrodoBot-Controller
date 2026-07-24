# FrodoBot Python Controller

A terminal-based Python controller for the FrodoBot Earth Rover using its local HTTP API.

This project allows the rover to be controlled directly from a computer terminal without using the original browser interface. It was created to explore the rover's local API, automate movement, and experiment with autonomous navigation.

---

## Features

- Terminal-based rover control
- Forward, backward, left, right, and stop commands
- Lamp on/off control
- Programmed movement routes
- Automatic retry handling for failed network requests
- Packet loss testing and experimentation
- Built entirely with Python's standard library

---

## Terminal-Based Control

The rover is controlled directly from the command line.

Simply open a terminal, navigate to the project folder, and run one of the following commands.

Turn the lamp on:

```bash
python3 bot.py lamp-on
```

Turn the lamp off:

```bash
python3 bot.py lamp-off
```

Move forward:

```bash
python3 bot.py forward
```

Move backward:

```bash
python3 bot.py back
```

Turn left:

```bash
python3 bot.py left
```

Turn right:

```bash
python3 bot.py right
```

Stop:

```bash
python3 bot.py stop
```

Run a programmed route:

```bash
python3 bot.py route
```

---

## How It Works

The controller communicates with the rover over its local Wi-Fi network using HTTP POST requests.

The rover is accessible at (if connected to robots network):

```text
http://192.168.11.1
```

Primary API endpoints:

```text
POST /api/v1/control
POST /api/v1/lamp
```

Example movement payload:

```json
{
  "x": -0.06,
  "y": -0.92
}
```

The controller continuously sends movement commands while the rover is driving and issues a stop command when movement is complete.

---

## Requirements

- Python 3
- FrodoBot Earth Rover
- Computer connected to the rover's Wi-Fi network

No third-party Python packages are required.

---

## Project Structure

```text
.
├── bot.py
└── README.md
```

---

## Network Reliability

During testing, it was discovered that rover movement is highly dependent on network reliability.

The rover requires continuous control packets while moving. If packets are lost, the rover immediately stops for safety until another command is received.

This can result in:

- Inconsistent travel distance
- Inconsistent turning angles
- Stop-and-start movement
- Route inaccuracies

The controller retries failed requests, but successful HTTP responses do not guarantee identical physical movement.

---

## Current Limitations

The controller currently uses open-loop control.

Movement is based on sending timed control commands rather than measuring the rover's actual position.

Because of this, factors such as:

- Wi-Fi packet loss
- Battery level
- Floor surface
- Wheel slip
- Motor acceleration

can all affect movement accuracy.

Future versions could improve accuracy by using:

- Wheel encoders
- IMU / gyroscope
- Camera localization
- AprilTags
- LiDAR
- GPS (outdoor navigation)

---

## Future Improvements

- Keyboard controls
- Graphical user interface
- Custom route editor
- Sensor-based navigation
- Automatic path following
- Obstacle avoidance
- Better network recovery
- Autonomous exploration

---

## Safety

This project is intended for educational purposes and should only be used with hardware that you own or have permission to control.

---

## License

This project is released under the MIT License.