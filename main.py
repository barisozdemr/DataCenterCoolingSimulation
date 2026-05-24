
from thermal_model import Rack, DataCenter
from controller import PIDController
from simulation import Simulator
from visualization import Visualizer

def main():
    # ==================================================
    # ==================== SABİTLER ====================
    # ==================================================

    workload_heat_factor = 700     # İşyükünün sıcaklığa etkisi
    cooling_factor = 800           # Soğutma gücü
    thermal_capacity = 2000        # Sıcaklık değişimine direnç

    ambient_temp = 22              # Ortam sıcaklığı
    target_temp = 23               # Hedeflenen sıcaklık

    kp = 0.15     # Kp(Oransal Katsayı) Sıcaklık ne kadar hedeften uzaksa o kadar güçlü tepki verir, Temp çok yükselirse cooling’i hızlı artırır
    ki = 0.015    # Ki(Birikimli Katsayı) Sürekli küçük bir hata varsa onu düzeltir, Sürekli 28°C’de kalıyorsa bunu farkeder
    kd = 0.5     # Kd(Türevsel Katsayı) Sistem nereye gidiyor onu tahmin eder, Sıcaklık hızlı yükseliyorsa önceden fren yapar

    duration = 5000                # Simülasyon sayısı

    # ==================================================
    # ==================================================

    rack1 = Rack("Raf A", initial_temp=25,
                 workload_heat_factor=workload_heat_factor,
                 cooling_factor=cooling_factor,
                 thermal_capacity=thermal_capacity)
    rack2 = Rack("Raf B", initial_temp=26,
                 workload_heat_factor=workload_heat_factor,
                 cooling_factor=cooling_factor,
                 thermal_capacity=thermal_capacity)
    rack3 = Rack("Raf C", initial_temp=24,
                 workload_heat_factor=workload_heat_factor,
                 cooling_factor=cooling_factor,
                 thermal_capacity=thermal_capacity)

    dc = DataCenter([
        rack1,
        rack2,
        rack3],
        ambient_temp=ambient_temp     # Ortam sıcaklığı
    )

    controller = PIDController(
        kp=kp,
        ki=ki,
        kd=kd,
        target_temp=target_temp
    )

    simulator = Simulator(
        data_center=dc,
        controller=controller,
        duration=duration,
        dt=1
    )

    results = simulator.run()

    visualizer = Visualizer(target_temp)
    visualizer.plot_temperatures(results)
    visualizer.plot_workloads(results)
    visualizer.plot_cooling(results)

if __name__ == "__main__":
    main()