import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self._pub = self.create_publisher(Float32, '/sensor_data', 10)
        self._timer = self.create_timer(0.1, self._publish)  # 10 Hz
        self._mean = 5.0
        self._std = 1.5
        self.get_logger().info(
            f'Sensor Publisher démarré — 10 Hz sur /sensor_data\n'
            f'Distribution gaussienne : moyenne={self._mean}, ecart-type={self._std}'
        )

    def _publish(self):
        msg = Float32()
        msg.data = float(max(0.0, min(10.0, random.gauss(self._mean, self._std))))
        self._pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = SensorPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
