
import matplotlib.pyplot as plt

class Visualizer:
    def __init__(self, target_temp):
        self.target_temp = target_temp

    def plot_temperatures(self, history):
        times = history["time"]
        temperatures = history["temperatures"]

        rack_count = len(temperatures[0])

        plt.figure(figsize=(18, 4))

        # Her rack için ayrı sıcaklık eğrisi
        for rack_index in range(rack_count):
            rack_temps = []

            for temp_list in temperatures:
                rack_temps.append(temp_list[rack_index])

            plt.plot(
                times,
                rack_temps,
                label=f"Raf {rack_index + 1}"
            )

        plt.axhline(
            y=self.target_temp,
            linestyle="--",
            label="Hedeflenen Sıcaklık"
        )

        plt.title("Veri Merkezi Sıcaklık Grafiği")
        plt.xlabel("Zaman")
        plt.ylabel("Sıcaklık (°C)")
        plt.legend()
        plt.ylim(20, 45)
        plt.grid(True)

    def plot_workloads(self, history):
        times = history["time"]
        workloads = history["workloads"]

        rack_count = len(workloads[0])

        plt.figure(figsize=(18, 3))

        for rack_index in range(rack_count):
            rack_workloads = []

            for workload_list in workloads:
                rack_workloads.append(
                    workload_list[rack_index]
                )

            plt.plot(
                times,
                rack_workloads,
                label=f"Raf {rack_index + 1}"
            )

        plt.title("Rafların İşyükleri")
        plt.xlabel("Zaman")
        plt.ylabel("İşyükü")
        plt.legend()
        plt.ylim(0, 1)
        plt.grid(True)

    def plot_cooling(self, history):
        times = history["time"]
        coolings = history["coolings"]

        rack_count = len(coolings[0])

        plt.figure(figsize=(18, 3))

        for rack_index in range(rack_count):
            rack_cooling = []

            for cooling_list in coolings:
                rack_cooling.append(
                    cooling_list[rack_index]
                )

            plt.plot(
                times,
                rack_cooling,
                label=f"Raf {rack_index + 1}"
            )

        plt.title("Soğutma Seviyesi")
        plt.xlabel("Zaman")
        plt.ylabel("Soğutma Gücü")
        plt.legend()
        plt.ylim(0, 1)
        plt.grid(True)
        plt.show()