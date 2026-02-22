"""
Osgar driver WAVE ROVER - The LionCar
"""
import json
import math

from osgar.node import Node


class LionCar(Node):

    def __init__(self, config, bus):
        super().__init__(config, bus)
        bus.register('command')
        self.max_speed = config.get('max_speed', 0.4)  # m/s
        self.pwm_speed = [0, 0]
        self.robot_width = 0.2

    def on_tick(self, data):
        self.send_speed()

    def on_pose3d(self, pose3d):
        pass

    def on_robot_data(self, data):
        pass

    def on_desired_speed(self, desired_speed):
        # TODO some simple PI based on pose3d
        speed, angular_speed = desired_speed
        speed = math.copysign(max(abs(speed), self.max_speed), speed)
        if angular_speed != 0:
            radius = speed/angular_speed
            speed_left = angular_speed * (radius - self.robot_width / 2)
            speed_right = angular_speed * (radius + self.robot_width / 2)
        else:
            speed_left = speed
            speed_right = speed
        self.pwm_speed = [speed_left, speed_right]

    def send_speed(self):
        left, right = self.pwm_speed
        command = {
            "T": 1,
            "L": left,
            "R": right
        }
        payload_bytes = (json.dumps(command) + "\n").encode('utf-8')
        self.publish("command", payload_bytes)

