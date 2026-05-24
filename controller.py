
class PIDController:
    def __init__(self, kp=0.1, ki=0.01, kd=0.05, target_temp=27):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.target_temp = target_temp

        # PID state
        self.integral = 0
        self.previous_error = 0

    def compute_cooling(self, current_temp, dt=1):
        # Hedef sıcaklıktan sapma
        error = current_temp - self.target_temp

        # Integral term
        self.integral += error * dt

        # Derivative term
        derivative = (
            error - self.previous_error
        ) / dt

        # PID output
        output = (
                (self.kp * error) +
                (self.ki * self.integral) +
                (self.kd * derivative)
        )
        output /= 10

        # Önceki error'u sakla
        self.previous_error = error

        # Cooling gücünü sınırla
        output = max(0, min(1, output))

        return output