import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class StatsSubscriber(Node):
    def __init__(self):
        super().__init__('stats_subscriber')
        self._sub = self.create_subscription(Float32, '/sensor_data', self._callback, 10)
        self._timer = self.create_timer(5.0, self._print_report)

        self._values = []
        self._last_stamp = None
        self._intervals = []

        self.get_logger().info(
            'Stats Subscriber démarré — rapport toutes les 5 secondes\n'
            'Ecoute /sensor_data — démarrer sensor_publisher dans un autre terminal'
        )

    def _callback(self, msg: Float32):
        now = self.get_clock().now()
        if self._last_stamp is not None:
            dt = (now - self._last_stamp).nanoseconds / 1e9
            if dt > 0.0:
                self._intervals.append(dt)
        self._last_stamp = now
        self._values.append(msg.data)

    def _print_report(self):
        n = len(self._values)
        if n == 0:
            self.get_logger().warn('Aucune donnée reçue — le sensor_publisher est-il démarré ?')
            return

        mean = sum(self._values) / n
        min_val = min(self._values)
        max_val = max(self._values)
        variance = sum((v - mean) ** 2 for v in self._values) / n
        std_dev = math.sqrt(variance)
        avg_freq = (1.0 / (sum(self._intervals) / len(self._intervals))
                    if self._intervals else 0.0)

        self.get_logger().info(
            f'\n======= Rapport ({n} echantillons) =======\n'
            f'  Minimum    : {min_val:.4f}\n'
            f'  Maximum    : {max_val:.4f}\n'
            f'  Moyenne    : {mean:.4f}\n'
            f'  Ecart-type : {std_dev:.4f}\n'
            f'  Frequence  : {avg_freq:.2f} Hz\n'
            f'==========================================\n'
        )

        self._values.clear()
        self._intervals.clear()


def main(args=None):
    rclpy.init(args=args)
    node = StatsSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
