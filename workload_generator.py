
import numpy as np

class WorkloadGenerator:

    def __init__(self, rack_count):
        self.rack_count = rack_count

        # memory state
        self.state = np.ones(rack_count) * 0.5

    def step(self, t):

        new_workloads = []

        for i in range(self.rack_count):

            # slow-moving target (trend)
            target = 0.5 + 0.2 * np.sin(t / 200 + i)

            # noise
            noise = np.random.normal(0, 0.03)

            # occasional spike
            spike = 0
            if np.random.rand() < 0.02:
                spike = np.random.uniform(0.2, 0.5)

            # MEMORY EFFECT (kritik kısım)
            self.state[i] = (
                0.93 * self.state[i] +   # geçmiş
                0.07 * target +          # trend
                noise +
                spike
            )

            # clamp
            self.state[i] = np.clip(self.state[i], 0, 1)

            new_workloads.append(self.state[i])

        return new_workloads