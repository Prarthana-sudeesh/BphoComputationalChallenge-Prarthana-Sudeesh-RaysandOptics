import numpy as np
import matplotlib.pyplot as plt
import math
# Your colour mapping
def colours_from_f(f):
    if f < 405:
        return (np.nan, np.nan, np.nan), 'Infra Red'
    elif 405 <= f < 480:
        return (1, 0, 0), 'Red'
    elif 480 <= f < 510:
        return (1, 127/255, 0), 'Orange'
    elif 510 <= f < 530:
        return (1, 1, 0), 'Yellow'
    elif 530 <= f < 600:
        return (0, 1, 0), 'Green'
    elif 600 <= f < 620:
        return (0, 1, 1), 'Cyan'
    elif 620 <= f < 680:
        return (0, 0, 1), 'Blue'
    elif 680 <= f <= 790:
        return (127/255, 0, 1), 'Violet'
    else:
        return (np.nan, np.nan, np.nan), 'Ultra Violet'


freqs = np.array([442.5, 495, 520, 565, 610, 650, 735])  # THz
f_hz = freqs * 1e12
n_vals = []
for f in f_hz:
    n_calc = 1.731 - 0.261 * (f / 1e15) ** 2
    n_vals.append(np.sqrt(1 + 1 / np.sqrt(n_calc)))
n_vals = np.array(n_vals)


# Physics formulas
def epsilon1(theta_rad, n):
    eps_rad = np.pi - 6 * np.arcsin(np.sin(theta_rad) / n) + 2 * theta_rad
    return np.degrees(eps_rad)

def theta_min1(n):
    return np.degrees(np.arcsin(np.sqrt((9 - n**2) / 8)))

def epsilon2(theta_rad, n):
    eps_rad = 4 * np.arcsin(np.sin(theta_rad) / n) - 2 * theta_rad
    return np.degrees(eps_rad)

def theta_min2(n):
    return np.degrees(np.arcsin(np.sqrt((4 - n**2) / 3)))
#intial
eps1_vals = []
eps2_vals = []
colors = []
labels = []

for i in range(len(freqs)):
    f = freqs[i]
    n = n_vals[i]
    
    color_rgb, color_name = colours_from_f(f)
    colors.append(color_rgb)
    labels.append(color_name)
    
    # Primary
    theta1 = theta_min1(n)
    eps1_vals.append(epsilon1(np.radians(theta1), n))
    
    # Secondary
    theta2 = theta_min2(n)
    eps2_vals.append(epsilon2(np.radians(theta2), n))

 


# Primary line and points
plt.plot(freqs, eps1_vals, color="black", label="Primary curve")
for i in range(len(freqs)):
    plt.scatter(freqs[i], eps1_vals[i], color=colors[i], edgecolor='black', s=80, label=labels[i])
# Secondary curve
plt.plot(freqs, eps2_vals, color="black", label="Secondary curve")
for i in range(len(freqs)):
    plt.scatter(freqs[i], eps2_vals[i], color=colors[i], edgecolor='black', s=80)

# Plot graph

plt.xlabel("Frequency (THz)")
plt.ylabel("Epsilon (degrees)")
plt.title("Primary & Secondary Epsilon vs Frequency")
plt.grid(True)
plt.legend()
plt.show()
