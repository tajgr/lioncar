"""
Osgar driver WAVE ROVER - The LionCar
"""
from datetime import timedelta

from osgar.node import Node


class Go(Node):

    def __init__(self, config, bus):
        super().__init__(config, bus)
        bus.register('desired_speed')
        self.timeout = timedelta(seconds=config['timeout'])

    def on_tick(self, data):
        pass

    def run(self):
        self.update()
        start_time = self.time
        self.publish('desired_speed', (0.4, 0))
        while self.time - start_time < self.timeout:
            self.update()
        self.publish('desired_speed', (0, 0))
