class vehicle:
    def __init__(self,speed,colour):
        self.speed=speed
        self.colour=colour
BMW=vehicle(240,"black")
print("Speed=",BMW.speed)
print("Colour=",BMW.colour)