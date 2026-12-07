class Drone:

    def __init__(self):
        self.height = 0.0
        self.Current_speed = 0.0

    def climb(self, meters):
        self.height += meters

    def descend(self, meters):
        self.height -= meters
        if self.height < 0:
            self.height = 0.0

    def speed(self, meters_per_second):
        self.Current_speed += meters_per_second

d1 = Drone()
d2 = Drone()

print("drone 1 current speed:",d1.Current_speed)
print("drone 2 current speed:",d2.Current_speed)

d1.speed(100)
d2.speed(150)

print("drone 1 current speed:",d1.Current_speed)
print("drone 2 current speed:",d2.Current_speed)

d1.climb(10)
d2.climb(5)

print("drone 1 current height:",d1.height)
print("drone 2 current height:",d2.height)

d1.descend(7)
d2.descend(3)

print("drone 1 final height:",d1.height)
print("drone 2 final height:",d2.height)