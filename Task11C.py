import numpy as np
import matplotlib.pyplot as plt


def colours_from_f(f):
    if f < 405:
        return (np.nan, np.nan, np.nan)
    elif 405 <= f < 480:
        return (1, 0, 0)
    elif 480 <= f < 510:
        return (1, 127/255, 0)
    elif 510 <= f < 530:
        return (1, 1, 0)
    elif 530 <= f < 600:
        return (0, 1, 0)
    elif 600 <= f < 620:
        return (0, 1, 1)
    elif 620 <= f < 680:
        return (0, 0, 1)
    elif 680 <= f <= 790:
        return (127/255, 0, 1)
    else:
        return (np.nan, np.nan, np.nan)


freqs = np.linspace(442.5, 735, 300) 



def refractive_index(f):
    f_hz = f * 1e12
    n_calc = 1.731 - 0.261 * (f_hz / 1e15)**2
    return np.sqrt(1 + 1 / np.sqrt(n_calc))


def theta_min1(n):
    return np.degrees(np.arcsin(np.sqrt((9 - n**2) / 8)))

def theta_min2(n):
    return np.degrees(np.arcsin(np.sqrt((4 - n**2) / 3)))

def primary(n):
    return np.degrees(np.arcsin(np.sin(np.radians(theta_min1(n))) / n))

def secondary(n):
    return np.degrees(np.arcsin(np.sin(np.radians(theta_min2(n))) / n))


def critical_angle(n):
    return np.degrees(np.arcsin(1 / n))


theta1_vals=[]
theta2_vals=[]
crit_vals=[]
colors=[]
for x in freqs:
    n_vals=(refractive_index(x))
    theta1_vals.append(primary(n_vals))
    theta2_vals.append(secondary(n_vals))
    crit_vals.append(critical_angle(n_vals))
    colors.append(colours_from_f(x))

fig,ax=plt.subplots(figsize=(8,5))
ax.plot(freqs, crit_vals, color='black', label='Critical angle')
# Primary curve
for i in range(len(freqs)):
    ax.scatter(freqs[i], theta1_vals[i], color=colors[i], s=10)
# Secondary curve
for i in range(len(freqs)):
    ax.scatter(freqs[i], theta2_vals[i], color=colors[i], s=10)
ax.plot([], [], color='red', label='Primary')
ax.plot([], [], color='blue', label='Secondary')

ax.set_xlabel("Frequency /THz")
ax.set_ylabel("Theta(degrees)")
ax.set_title("Refraction angle of single and double rainbows")
ax.legend()

ax.grid(True)
plt.show()