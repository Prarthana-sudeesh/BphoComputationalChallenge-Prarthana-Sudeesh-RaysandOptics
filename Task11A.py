import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg
import math
from matplotlib.image import imread

fig,ax=plt.subplots(figsize=(12,6))
# I require two equation the theta and the epsilon and i can use the epsilon one in order to work the y values and the theta for the x values and now i need refractive index for btoh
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

def epsilon1(theta_rad, n):
    # ε = π - 6 * arcsin(sinθ / n) + 2θ (output in degrees)
    eps_rad = np.pi - 6 * np.arcsin(np.sin(theta_rad) / n) + 2 * theta_rad
    return np.degrees(eps_rad)

def theta_min1(n):
    # θ = arcsin(sqrt((9 - n²)/8)) (output in degrees)
    th_rad = np.arcsin(np.sqrt((9 - n**2) / 8))
    return np.degrees(th_rad)

def epsilon2(theta_rad, n):
    # ε = 4 * arcsin(sinθ / n) - 2θ (output in degrees)
    eps_rad = 4 * np.arcsin(np.sin(theta_rad) / n) - 2 * theta_rad
    return np.degrees(eps_rad)

def theta_min2(n):
    # θ = arcsin(sqrt((4 - n²)/3)) (output in degrees)
    th_rad = np.arcsin(np.sqrt((4 - n**2) / 3))
    return np.degrees(th_rad)
n1=1
n2=1.5
n3=1.33
#

# Frequencies (THz)
freqs = np.array([405, 450, 495, 520, 565, 610, 650, 700, 750])
f_hz = freqs * 1e12

# Calculate refractive index for each frequency
n_calc = 1.731 - 0.261 * (f_hz / 1e15)**2
n_vals = np.sqrt(1 + 1/np.sqrt(n_calc))

theta_deg = np.linspace(20, 80, 200)
theta_rad = np.radians(theta_deg)


for i, f in enumerate(freqs):#new enumarate it’s a built-in function that lets you loop over a list and get both the index and the item at the same time.
    n = n_vals[i]
    color_rgb, color_name = colours_from_f(f)
    if np.isnan(color_rgb).any():#isnan is not a number
        continue
    y1 = epsilon1(theta_rad, n)
    ax.plot(theta_deg, y1, color=color_rgb, label=f'{color_name} ({f} THz), n={n:.3f}')
    y2 = epsilon2(theta_rad, n)
    ax.plot(theta_deg, y2, color=color_rgb, )
    # epsilon1 min
    idx_min1 = np.argmin(y1) 
    min_val1 = y1[idx_min1]
    ax.axhline(min_val1, color=color_rgb)


    idx_min2 = np.argmax(y2)
    min_val2 = y2[idx_min2]
    ax.axhline(min_val2, color=color_rgb, )

    




ax.set_xlabel('Theta (degrees)')
ax.set_ylabel('Epsilon1 (degrees)')
ax.set_ylim(20,180) 
ax.set_title('Epsilon1 vs Theta for frequencies with n(f)')
ax.legend()
ax.grid(True)
plt.show()