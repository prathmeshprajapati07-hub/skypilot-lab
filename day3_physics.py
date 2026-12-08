
# ==================================
# SKY PILOT LAB - DAY 3
# Physics Simulation
# ==================================

# Drone properties
mass = 2.0
height = 50.0
speed = 0.0

# Physics constants
g = 9.81
dt = 0.01
thrust = 19.62

# Simulation: 500 time steps
for step in range(500):

    # 1. Calculate acceleration
    accel = thrust / mass - g

    # 2. Update speed
    speed = speed + accel * dt

    # 3. Update height
    height = height + speed * dt

# Display results
print("Drone simulation complete!")
print("Final height:", height)
print("Final speed:", speed)
print("Final acceleration:", accel)






