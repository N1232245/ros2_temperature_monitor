#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class TemperatureSensorNode(Node):
    """Node that simulates a temperature sensor."""

    def __init__(self):
        super().__init__('temperature_sensor')
        self.publisher = self.create_publisher(Float32, 'temperature', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Temperature sensor node initialised')

    def timer_callback(self):
        temp = Float32()
        temp.data = random.uniform(15.0, 35.0)
        self.publisher.publish(temp)
        self.get_logger().info(f'Publishing temperature: {temp.data:.1f}°C')

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSensorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
