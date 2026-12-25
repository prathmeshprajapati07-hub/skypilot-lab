# =========================================
# SKY PILOT LAB - DAY 5
# FIRST AUTONOMOUS FLIGHT
# ALTITUDE HOLD USING PID
# =========================================

import matplotlib.pyplot as plt
from pid import PID

# 1. Define physics parameters
g, mass, dt = 9.81, 1.0, 0.01

# 2. Create PID controller
pid = PID(kp=6.0, ki=1.0, kd=5.0, limit=15.0)

# 3. Initialize drone
height, speed, target = 0.0, 0.0, 10.0

# 4. Store flight data
times, heights = [], []

# 5. Start simulation
for step in range(2000):

    # Calculate error
    error = target - height

    # Calculate thrust
    thrust = mass * g + pid.update(error, dt)

    # Motors cannot push downwards
    thrust = max(0.0, thrust)

    # Calculate acceleration
    accel = thrust / mass - g

    # Update velocity
    speed += accel * dt

    # Update height
    height += speed * dt

    # Record data
    times.append(step * dt)
    heights.append(height)

# 6. Visualize flight
plt.plot(times, heights, label="drone height")

plt.axhline(
    target,
    linestyle="--",
    color="red",
    label="target"
)

plt.xlabel("time (s)")
plt.ylabel("height (m)")
plt.legend()

# Save graph
plt.savefig("step1.png", dpi=100)

# Display final height
print("final height:", round(height, 2))