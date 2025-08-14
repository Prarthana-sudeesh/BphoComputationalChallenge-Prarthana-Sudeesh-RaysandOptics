import numpy as np
import matplotlib.pyplot as plt
import math
def colours_from_f(f):
    if f < 405:
        R, G, B = float('nan'), float('nan'), float('nan')
        colour_str = 'Infra Red'
    elif 405 <= f < 480:
        R, G, B = 1, 0, 0
        colour_str = 'Red'
    elif 480 <= f < 510:
        R, G, B = 1, 127/255, 0
        colour_str = 'Orange'
    elif 510 <= f < 530:
        R, G, B = 1, 1, 0
        colour_str = 'Yellow'
    elif 530 <= f < 600:
        R, G, B = 0, 1, 0
        colour_str = 'Green'
    elif 600 <= f < 620:
        R, G, B = 0, 1, 1
        colour_str = 'Cyan'
    elif 620 <= f < 680:
        R, G, B = 0, 0, 1
        colour_str = 'Blue'
    elif 680 <= f <= 790:
        R, G, B = 127/255, 0, 1
        colour_str = 'Violet'
    else:
        R, G, B = float('nan'), float('nan'), float('nan')
        colour_str = 'Ultra Violet'
    return R, G, B, colour_str


f = np.linspace(405, 790, 500)

colors = [
    (1, 0, 0),        # Red
    (1, 127/255, 0),  # Orange
    (1, 1, 0),        # Yellow
    (0, 1, 0),        # Green
    (0, 1, 1),        # Cyan
    (0, 0, 1),        # Blue
    (127/255, 0, 1)   # Violet

]
f_hz = f * 1e12  # Convert THz to Hz
n_calc = 1.731 - 0.261 * (f_hz / 1e15)**2
n = np.sqrt(1 + 1/np.sqrt(n_calc))

plt.xlim(400, 800)  # Focus on visible range
plt.ylim(1.32, 1.35)  # Typical range for water
plt.xlabel('Frequency (THz)')
plt.ylabel('Refractive Index')
plt.title('Refractive Index of Water')
plt.grid()

plt.plot(f, n)
plt.show()



