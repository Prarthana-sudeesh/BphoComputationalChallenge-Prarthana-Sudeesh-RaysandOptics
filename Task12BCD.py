import numpy as np
import matplotlib.pyplot as plt

#Task12B
n = 1.5 # refractive index of glass from 1A
alpha = 45           
theta_i_deg = np.linspace(0, 90, 500) 
# Convert degrees to radians
theta_i = np.radians(theta_i_deg)
alpha_rad = np.radians(alpha)
# Tangle formula that was given
theta_t = np.arcsin(np.sqrt(n**2 - np.sin(theta_i)**2) * np.sin(alpha_rad) - np.sin(theta_i) * np.cos(alpha_rad))
# Convert it back to degrees
theta_t_deg = np.degrees(theta_t)
# Plot the graph
plt.plot(theta_i_deg, theta_t_deg, color='blue')
plt.xlabel("Angle of incidence theta (deg)")
plt.ylabel("Transmission angletheta (deg)")
plt.title("Transmission Angle vs Angle of Incidence")
plt.grid(True)
plt.show()

#Task 12C
# Deflection angle formula
delta_deg = theta_i_deg + theta_t_deg - alpha
# Plot the graph
plt.plot(theta_i_deg, delta_deg, color='blue')
plt.xlabel("Angle of incidence theta (deg)")
plt.ylabel("Deflection angle (deg)")
plt.title("Deflection Angle vs Angle of Incidence")
plt.grid(True)
plt.show()

#Task 12D
import numpy as np
import matplotlib.pyplot as plt
# Parameters
n = 1.52  # refractive index for glass at 542.5 THz
alpha_values = np.arange(10, 85, 5)  # prism apex angles (deg)
theta_i = np.linspace(0, 90, 500)    # incidence angles (deg)
plt.figure(figsize=(8,6))
for alpha in alpha_values:
    delta = []
    for t_i in theta_i:
        # Transmission angle inside the prism
        singular_angle = np.sqrt(n**2 - np.sin(np.radians(t_i))**2) * np.sin(np.radians(alpha)) \
               -np.sin(np.radians(t_i)) * np.cos(np.radians(alpha))#reverse it
        #loopinmg through each prism angle and adding applying the formula so all the data points can be plotted
        theta_t = np.degrees(np.arcsin(singular_angle))
        # Deflection angle
        delta.append(t_i + theta_t - alpha)
    plt.plot(theta_i, delta,)
plt.xlabel('Angle of incidence (degrees)')
plt.ylabel('Deflection angle  (degrees)')
plt.title('Deflection angle')
plt.legend()
plt.grid(True)
plt.show()

