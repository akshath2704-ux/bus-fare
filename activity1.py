class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity
    def fare(self):
        return self.seating_capacity * 100
class Bus(Vehicle):
    def fare(self):
        default_fare = super().fare()
        maintenance_charge = 0.1 * default_fare
        total_fare = default_fare + maintenance_charge
        return total_fare
if __name__ == "__main__":
    bus = Bus(seating_capacity=50)
    total_fare = bus.fare()
    print(f"The total fare for the bus is INR {total_fare}")  