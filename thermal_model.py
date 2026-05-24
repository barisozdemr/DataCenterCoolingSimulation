
class Rack:
    def __init__(self, name, initial_temp=25, workload_heat_factor=400, cooling_factor=500, thermal_capacity=4000):
        self.name = name

        # Başlangıç sıcaklığı
        self.temp = initial_temp
        # İş yükü sıcaklığı ne kadar hızlı arttırıyor?
        self.workload_heat_factor = workload_heat_factor
        # Soğutma ne kadar güçlü?
        self.cooling_factor = cooling_factor
        # Sistemin ne kadar yavaş ısınıp soğuduğu (kompanse)
        self.thermal_capacity = thermal_capacity

        # Debug için
        self.last_workload = 0
        self.last_cooling = 0

    def update_temperature(self, workload, cooling, ambient_temp, dt):
        # Server heat generation
        q_server = workload * self.workload_heat_factor

        temp_factor = (self.temp - ambient_temp) / 10
        temp_factor = max(0.5, min(4.0, temp_factor))

        # Active cooling (fan/HVAC)
        q_active_cooling = cooling * self.cooling_factor * temp_factor

        # Pasif doğal soğuma
        q_passive_cooling = ( self.temp - ambient_temp ) * 2

        # Net sıcaklık değişimi
        dT = ( q_server - q_active_cooling - q_passive_cooling ) / self.thermal_capacity

        # Yeni sıcaklık
        self.temp += dT * dt

        self.last_workload = workload
        self.last_cooling = cooling


class DataCenter:
    def __init__(self, racks, ambient_temp=22):
        self.racks = racks
        self.ambient_temp = ambient_temp

    def update(self, workloads, coolings, dt):
        for i in range(len(self.racks)):
            rack = self.racks[i]

            workload = workloads[i]
            cooling = coolings[i]

            rack.update_temperature(workload, cooling, self.ambient_temp, dt)

    def get_temperatures(self):
        return [rack.temp for rack in self.racks]

    def get_average_temperature(self):
        temps = self.get_temperatures()

        return sum(temps) / len(temps)

    def print_status(self):
        print("\n=== DATA CENTER STATUS ===")

        for rack in self.racks:
            print(
                f"{rack.name} | "
                f"Temp: {rack.temp:.2f}°C | "
                f"Workload: {rack.last_workload:.2f} | "
                f"Cooling: {rack.last_cooling:.2f}"
            )