import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, DurabilityPolicy
from std_msgs.msg import String

class RosLink(Node):
    def __init__(self, robot, me, other):
        super().__init__(me)
        self.robot = robot
        self.timestep = int(robot.getBasicTimeStep())
        self.inbox = []
        qos = QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL)
        self.pub = self.create_publisher(String, f'/{me}/status', qos)
        self.create_subscription(
            String, f'/{other}/status',
            lambda m: self.inbox.append(m.data), qos)

    def step(self):
        if self.robot.step(self.timestep) == -1:
            raise SystemExit
        rclpy.spin_once(self, timeout_sec=0)

    def send(self, text):
        self.pub.publish(String(data=text))

    def wait_for(self, event):
        while True:
            for msg in self.inbox:
                if msg.startswith(event + ':'):
                    self.inbox.remove(msg)
                    return msg.split(':', 1)[1]
            self.step()