import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2, 100)  # 100 values from 0 to 2
c = 345        # speed of sound 
L = 2
y = 1
n = 1

t_vals = (np.sqrt(x**2 + y**2) + np.sqrt((L - x)**2 + y**2)) / (c / n)

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.2)
plt.plot(x, t_vals * 1e9, 'r-', label='Best fit line')
plt.xlabel('x (m)')
plt.ylabel('Time of Flight (ns)')
plt.title('Law of Reflection')
plt.xticks(np.arange(0, 2.1, 0.5))  
plt.legend()
plt.grid(True)
plt.show()