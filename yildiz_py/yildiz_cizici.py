import math
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


class Temizlik(Node):
    def __init__(self):
        super().__init__('turtlesim_cleaner')
        self.declare_parameter('kenar', 4.0)
        self.kenar = float(self.get_parameter('kenar').value)

        self.pub = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10)
        self.clear_client = self.create_client(Empty, '/clear')
        self.x = self.y = self.yaw = 0.0

    def pose_callback(self, msg):
        self.x = msg.x
        self.y = msg.y
        self.yaw = msg.theta

    def bekle(self, sure=0.1):
        bitis = time.monotonic() + sure
        while True:
            kalan = bitis - time.monotonic()
            if kalan <= 0:
                break
            rclpy.spin_once(self, timeout_sec=kalan)

    def clear_ekran(self):
        while rclpy.ok() and not self.clear_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('/clear servisi bekleniyor...')
        future = self.clear_client.call_async(Empty.Request())
        while rclpy.ok() and not future.done():
            rclpy.spin_once(self, timeout_sec=0.1)

    def move(self, speed, distance, is_forward):
        msg = Twist()
        msg.linear.x = abs(speed) if is_forward else -abs(speed)
        x0, y0 = self.x, self.y
        while rclpy.ok():
            self.pub.publish(msg)
            self.bekle(0.05)
            if math.hypot(self.x - x0, self.y - y0) >= distance:
                break
        msg.linear.x = 0.0
        self.pub.publish(msg)

    def rotate(self, hiz_derece, goreli_derece, saat_yonu):
        msg = Twist()
        hiz = math.radians(abs(hiz_derece))
        msg.angular.z = -hiz if saat_yonu else hiz
        t0 = time.monotonic()
        while rclpy.ok():
            self.pub.publish(msg)
            self.bekle(0.05)
            donen = (time.monotonic() - t0) * abs(hiz_derece)
            if donen >= goreli_derece:
                break
        msg.angular.z = 0.0
        self.pub.publish(msg)

    def go_to_goal(self, x_goal, y_goal):
        msg = Twist()
        while rclpy.ok():
            mesafe = math.hypot(x_goal - self.x, y_goal - self.y)
            istenen = math.atan2(y_goal - self.y, x_goal - self.x)
            hata = istenen - self.yaw
            hata = math.atan2(math.sin(hata), math.cos(hata))
            msg.linear.x = min(2.0, max(0.3, 1.2 * mesafe))
            msg.angular.z = 3.0 * hata
            self.pub.publish(msg)
            self.bekle(0.05)
            if mesafe < 0.05:
                break
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        self.pub.publish(msg)

    def set_desired_orientation(self, hiz_derece, hedef_derece):
        goreli = math.radians(hedef_derece) - self.yaw
        goreli = math.atan2(math.sin(goreli), math.cos(goreli))
        saat_yonu = goreli < 0
        self.rotate(hiz_derece, abs(math.degrees(goreli)), saat_yonu)

    def yildiz_ciz(self):
        for _ in range(5):
            self.move(2.0, self.kenar, True)
            self.rotate(45.0, 144.0, False)


def main(args=None):
    rclpy.init(args=args)
    node = Temizlik()
    node.bekle(1.0)
    node.clear_ekran()
    node.go_to_goal(3.0, 3.0)
    node.set_desired_orientation(45.0, 0.0)
    node.yildiz_ciz()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
