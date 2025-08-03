# Decawave UWB ROS2 Package

ROS2 package for reading distance measurements from Decawave UWB radios.

## Installation

1. Clone this repository into your ROS2 workspace:
```bash
cd ~/ros2_ws/src
git clone <your-repo-url>
```

2. Install dependencies:
```bash
pip install pyserial
```

3. Build the package:
```bash
cd ~/ros2_ws
colcon build --packages-select decawave_uwb
source install/setup.bash
```

## Usage

Run the UWB reader node:
```bash
ros2 run decawave_uwb uwb_reader
```

With custom parameters:
```bash
ros2 run decawave_uwb uwb_reader --ros-args -p port:=/dev/ttyACM0 -p baud_rate:=115200
```

View published messages:
```bash
ros2 topic echo /uwb/distance
```

## Parameters

- `port`: Serial port (default: `/dev/ttyACM2`)
- `baud_rate`: Baud rate (default: `115200`)

## Topics

- `/uwb/distance` (std_msgs/Float32): Distance measurements in mm