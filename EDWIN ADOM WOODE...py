class TrafficDevice():
    def activate(self):
        print("The device is activated")

class TrafficLight(TrafficDevice):
    def activate(self):
        print("The traffic light is activated")

class SpeedCamera(TrafficDevice):
    def activate(self):
        print("The speed camera is activated")

class PedestrianSignal(TrafficDevice):
    def activate(self):
        print("The pedestrian signal is activated")


class EmergencySiren(TrafficDevice):
    def activate(self):
        print("Emergency siren is activated")


traffic_light = TrafficLight()
speed_camera = SpeedCamera()
pedestrian_signal = PedestrianSignal()
emergency_siren = EmergencySiren()

traffic_devices = [traffic_light, speed_camera, pedestrian_signal, emergency_siren]
for devices in traffic_devices:
    devices.activate()
