
# =====================================
# SKY PILOT LAB - DAY 4
# PID CONTROLLER
# =====================================

class PID:

    """A controller that turns an error into a correction."""

    def __init__(self, kp, ki, kd, limit):

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.limit = limit

        self.integral = 0.0
        self.prev_error = None

    def update(self, error, dt):

        # 1. Integral calculation
        self.integral += error * dt

        # 2. Anti-windup
        self.integral = max(
            -self.limit,
            min(self.limit, self.integral)
        )

        # 3. Derivative calculation
        if self.prev_error is None:
            derivative = 0.0
        else:
            derivative = (error - self.prev_error) / dt

        # 4. Store current error
        self.prev_error = error

        # 5. Combine P, I and D
        out = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        # 6. Limit the output
        return max(-self.limit, min(self.limit, out))
