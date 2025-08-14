import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2, 100)  # 100 values from 0 to 2
c1 = 345 # speed of sound 
c2= 230    
L = 2
y = 1
n1 = 1
n2=1

t_vals = (np.sqrt(x**2 + y**2) / c1) + (np.sqrt((L - x)**2 + y**2) / c2)

min_index=np.argmin(t_vals)
x_min = x[min_index]

theta1 = np.arcsin(x_min / np.sqrt(x_min**2 + y**2))
theta2 = np.arcsin((L - x_min) / np.sqrt((L - x_min)**2 + y**2))
theta1_deg = np.degrees(theta1)
theta2_deg = np.degrees(theta2)
text_x = 0.15
text_y = 0.45

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.2)
plt.figtext(0.45, 0.08, f'θ1 ≈ {theta1_deg:.2f}°', fontsize=10, color='purple')
plt.figtext(0.45, 0.05, f'θ2 ≈ {theta2_deg:.2f}°', fontsize=10, color='purple')
plt.plot(x, t_vals , 'b-', label='Best fit line')
plt.xlabel('x (m)')
plt.ylabel('Time of Flight (ns)')
plt.title('Law of Reflection')
plt.grid(True)
plt.plot(x[min_index],t_vals[min_index],"ro",label='Minimum point')
plt.legend()
plt.show()