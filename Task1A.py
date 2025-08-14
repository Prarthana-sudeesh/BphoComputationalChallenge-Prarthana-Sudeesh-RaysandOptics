import numpy as np
import matplotlib.pyplot as plt

#Sellmeier coefficients for BK7 glass
a = [1.03961212, 0.231792344, 1.01146945];
b = [0.00600069867, 0.0200179144, 103.560653];

def sellmeier(wavelength):
    wavelength_um = wavelength * 1e-3  # Convert nm to micrometers
    n2 = 1
    for i in range(len(a)):
        n2 += (a[i] * wavelength_um**2) / (wavelength_um**2 - b[i])
    n = np.sqrt(n2)
    return n
wavelengths= np.linspace(400, 800, 100)  # Wavelengths from 400 to 700 nm
n_values=[sellmeier(w) for w in wavelengths]

plt.plot(wavelengths, n_values)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Refractive Index')
plt.title('Refractive Index of BK7 Glass')
plt.grid()
plt.show()