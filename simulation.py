
from workload_generator import WorkloadGenerator

class Simulator:
    def __init__(self, data_center, controller, duration=1000, dt=1):
        self.data_center = data_center
        self.controller = controller

        self.duration = duration
        self.dt = dt

        self.workload_generator = WorkloadGenerator(
            rack_count=len(data_center.racks)
        )

        self.initial_cooling = 0.5

        # Sonuçları saklamak için
        self.history = {
            "time": [],
            "temperatures": [],
            "workloads": [],
            "coolings": []
        }

        self.total_energy_cost = 0
        self.total_work_done = 0

    def run(self):
        for t in range(0, self.duration, self.dt):
            workloads = self.workload_generator.step(t)

            coolings = []

            temperatures = self.data_center.get_temperatures()

            for i in range(len(self.data_center.racks)):
                current_temp = temperatures[i]

                cooling = self.controller.compute_cooling(current_temp)

                coolings.append(cooling)

            self.data_center.update(
                workloads,
                coolings,
                self.dt
            )

            self.history["time"].append(t)
            self.history["temperatures"].append(
                self.data_center.get_temperatures().copy()
            )
            self.history["workloads"].append(workloads.copy())
            self.history["coolings"].append(coolings.copy())

            # --- COOLING COST ---
            cooling_cost = sum(coolings) * 0.1   # maliyet katsayısı
            self.total_energy_cost += cooling_cost

            avg_work_done = 0
            for temp in self.data_center.get_temperatures():

                if temp <= 35:
                    efficiency = 1.0
                elif temp <= 45:
                    efficiency = 1.0 - (temp - 35) * 0.08
                else:
                    efficiency = 0.2  # sistem çökmeye yakın

                avg_work_done += efficiency

            avg_work_done /= len(self.data_center.racks)

            self.total_work_done += avg_work_done

            if t % 50 == 0:
                self.data_center.print_status()

        total_possible = self.duration / self.dt

        efficiency_percent = (self.total_work_done / total_possible) * 100

        print("\n==============================")
        print("       FINAL REPORT")
        print("==============================")

        print(f"Cooling Energy Cost: {self.total_energy_cost:.2f}$")
        print(f"Work Efficiency: %{efficiency_percent:.2f}")
        print(f"Cost Per Efficiency: {self.total_energy_cost/efficiency_percent:.2f}$")

        return self.history