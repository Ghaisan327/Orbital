import math
import matplotlib.pyplot as plt
# EARTH CONSTANTS
EARTH_RADIUS = 6.371e6
MU = 3.986004418e14

def calculate_orbital_radius(altitude_km):
    altitude_m = altitude_km * 1000
    orbital_radius = EARTH_RADIUS + altitude_m
    return orbital_radius
def calculate_velocity(radius):
    velocity = math.sqrt(MU / radius)
    return velocity
def calculate_period(radius):
    period = 2 * math.pi * math.sqrt(radius**3 / MU)
    return period
def calculate_orbital_acceleration(radius):
    acceleration = MU / radius**2
    return acceleration
def calculate_gravity(x,y):
    distance_from_center = math.sqrt(x**2 +  y**2)
    ax = -MU * x / distance_from_center**3
    ay = -MU * y / distance_from_center**3
    return ax, ay
def calculate_energy(x,y,vx,vy):
    distance_from_center = math.sqrt(x**2 + y**2)
    speed_squared = vx**2 + vy**2
    kinetic_energy = 0.5 * speed_squared
    potential_energy = -MU / distance_from_center
    total_energy = kinetic_energy + potential_energy
    return total_energy
# MAIN PROGRAM
altitude = float(input("Enter satellite altitude (km): "))
orbital_radius = calculate_orbital_radius(altitude)
velocity = calculate_velocity(orbital_radius)
period = calculate_period(orbital_radius)
acceleration = calculate_orbital_acceleration(orbital_radius)
ax, ay = calculate_gravity(orbital_radius, 0)
#Time and velocity calculationn
dt = 0.5
time = 0.0
x = orbital_radius
y = 0.0
vx = 0.0
vy = calculate_velocity(orbital_radius)
x_position = []
y_position = []
energy_values = []
time_values = []
while time < 5668.2:
    ax, ay = calculate_gravity(x,y)
    vx = vx + ax * dt
    vy = vy + ay * dt
    x = x + vx * dt
    y = y + vy * dt
    time += dt
    x_position.append(x)
    y_position.append(y)
    energy = calculate_energy(x, y, vx, vy)
    energy_values.append(energy)
    time_values.append(time)
distance = math.sqrt(x**2 + y**2)
energy_change = [
    energy - energy_values[0]
    for energy in energy_values
]
#Orbit Trajectory Graph
plt.figure(figsize=(8, 8))
plt.plot(x_position, y_position, label="Satellite Trajectory")
plt.scatter(0, 0, color="blue", label="Earth")
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("PROJECT ORBITAL - Satellite Trajectory")
plt.legend()
plt.axis("equal")
plt.grid()
plt.show()
#Energy Graph
plt.figure(figsize=(10, 5))
plt.plot(time_values, energy_change)
plt.xlabel("Simulation Time (seconds)")
plt.ylabel("Energy Change (J/kg)")
plt.title("PROJECT ORBITAL - Energy Error")
plt.grid()
plt.show()
# DISPLAY RESULTS
print(f"Altitude: {altitude:.2f} km")
print(f"Orbital radius: {orbital_radius / 1000:.2f} km")
print(f"Orbital velocity: {velocity / 1000:.3f} km/s")
print(f"Orbital period: {period / 60:.2f} minutes")
print(f"Orbital acceleration: {acceleration:.3f} m/s²")
print(f"Gravitational acceleration X: {ax:.3f} m/s²")
print(f"Gravitational acceleration Y: {ay:.3f} m/s²")
print(f"Simulation time: {time:.1f} seconds")
print(f"Position: ({x:.2f}, {y:.2f}) m")
print(f"Velocity: ({vx:.2f}, {vy:.2f}) m/s")
print(f"Distance from Earth: {distance:.2f} m")
print(f"Initial energy: {energy_values[0]:.6f} J/kg")
print(f"Final energy: {energy_values[-1]:.6f} J/kg")
print(f"Maximum energy: {max(energy_values):.6f} J/kg")
print(f"Minimum energy: {min(energy_values):.6f} J/kg")