# Import DynamixelSync, CONTROL_TABLE and OPERATING_MODES
from DynamixelSync import DynamixelSync, CONTROL_TABLE, OPERATING_MODES


# Create a DynamixelSync object with port name and baudrate of your particular Dynamixel controller
# Use `ls /dev/ttyUSB*` to find which specific port name is used by your motors.
# Use Dynamixel Wizard to find the buard rate (https://docs.robotis.com/docs/software/dynamixel_wizard_2_0/introduction/)
dmx = DynamixelSync(port_name = "/dev/ttyUSB0", buad_rate = 4000000)

# Make a list of the internal IDs of the motors
motor1ID = 2
motor2ID = 12
motors = [motor1ID, motor2ID]

# Change the operating mode of all motors to VELOCITY_CONTROL_MODE
dmx.disable_torque(motors)
dmx.write(motors, OPERATING_MODES.VELOCITY_CONTROL_MODE, CONTROL_TABLE.OPERATING_MODE)

# Set the velocity of all motors to -10
dmx.enable_torque(motors)
dmx.write(motors, [-10], CONTROL_TABLE.GOAL_VELOCITY)

# Read the current position of all motors
positions = dmx.read(motors, CONTROL_TABLE.PRESENT_POSITION)
print(positions)