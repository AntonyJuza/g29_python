import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class G29CarController(Node):

    def __init__(self):
        super().__init__('g29_car_controller')

        self.subscription = self.create_subscription(
            Joy,
            '/joy',
            self.joy_callback,
            10)

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10)

        self.get_logger().info("G29 Car Controller Started")

    def joy_callback(self, msg):
        twist = Twist()

        # ---- AXIS MAPPING ----
        steering = msg.axes[0]      # Wheel
        throttle = msg.axes[2]      # Gas pedal
        brake = msg.axes[3]         # Brake pedal

        # Convert pedals (-1 to 1) → (0 to 1)
        throttle = (throttle + 1) / 2
        brake = (brake + 1) / 2

        # Forward / Reverse logic
        speed = throttle - brake

        # ---- TUNE GAINS HERE ----
        MAX_SPEED = 1.0
        MAX_STEER = 1.0

        twist.linear.x = speed * MAX_SPEED
        twist.angular.z = steering * MAX_STEER

        self.publisher.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = G29CarController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
