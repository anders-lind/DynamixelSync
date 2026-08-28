# DynamixelSync

DynamixelSync is a python module created to make it simpler to use the Dynamixel SDK to read from or send commands to one or multiple Dynamixel motors. It does this by implementing multiple methods which facilitate the most common commands such as read and write methods (which normally require multiple lines using the normal Dynamixel SDK). It is easy to work with, as it is only a single file and can therefor simply be copied to any project from where other files can import it.

## Requirements

- Ubuntu 26.04 LTS
  - It probably also works on other versions of Ubuntu and Linux, but this has not been tested.
- Installed the Dynamixel SDK
- Access to Dynamixel motor(s)
  - Use `ls /dev/ttyUSB*` to find which specific port name is used by your motors.
  - sudo chmod a+rw /dev/ttyUSB0
    - Where "/dev/ttyUSB0" is the port name of your Dynamixel Motors

## How to use

For normal use simply place the file DynamixelSync.py in any desired location and then import it whereever you want to use it. You can also see the file example.py for a reference.

A ROS2 package containing the module is available on the branch "ROS_PKG" along with an example file to see how to use it. See the readme in that branch for more information.
