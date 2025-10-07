#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class TemperatureMonitorNode(Node):
    """Node that monitors temperature and issues warnings."""

    def __init__(self):
        super().__init__('temperature_monitor')
        self.subscription = self.create_subscription(
            Float32, 'temperature', self.temperature_callback, 10
        )
        self.temperature_threshold = 30.0
        self.declare_parameter('temperature_threshold', self.temperature_threshold)
        self.temperature_threshold = self.get_parameter(
            'temperature_threshold'
        ).get_parameter_value().double_value
        self.get_logger().info('Temperature monitor node initialised')
        self.get_logger().info(f'Temperature threshold set to: {self.temperature_threshold}°C')

    def temperature_callback(self, msg):
        temperature = msg.data
        self.get_logger().info(f'Temperature received: {temperature:.1f}°C')
        if temperature > self.temperature_threshold:
            self.get_logger().warn(
                f'HIGH TEMPERATURE ALERT: {temperature:.1f}°C exceeds threshold of {self.temperature_threshold}°C'
            )

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureMonitorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
