import numpy as np
import matplotlib.pyplot as plt


u=np.array([20,25,30,35,40,45,50,55])
v=np.array([65.5,40,31,27,25,23.1,21.5,20.5])

inv_u=1/u
inv_v=1/v
plt.figure()
plt.plot(inv_u, inv_v, 'bo', label='Data points')
coeffs = np.polyfit(inv_u, inv_v, 1)
x_fit = np.linspace(np.min(inv_u), np.max(inv_u), 100)
y_fit = np.polyval(coeffs, x_fit)
plt.plot(x_fit, y_fit, 'c-', label='Best fit line')

intercept=1/coeffs[1]
f=intercept
text_x= min(inv_u)+0.01
text_y=max(inv_v)-0.002
plt.text(text_x, text_y, f'Focal length ≈ {f:.2f} cm', fontsize=10, color='purple')
plt.xlabel('1/u (cm^{-1})')
plt.ylabel('1/v (cm^{-1})')
plt.title('Graph of 1/v against 1/u')
plt.legend()
plt.show()
#| u (cm) | v (cm) | 1/u     | 1/v     | 1/u + 1/v | f (cm)   |
#| ------ | ------ | ------- | ------- | --------- | -------- |
#| 20     | 65.5   | 0.05000 | 0.01527 | 0.06527   | 15.32   |
#| 25     | 40     | 0.04000 | 0.02500 | 0.06500   | 15.38   |
#| 30     | 31     | 0.03333 | 0.03226 | 0.06559   | 15.25   |
#| 35     | 27     | 0.02857 | 0.03704 | 0.06561   | 15.24   |
#| 40     | 25     | 0.02500 | 0.04000 | 0.06500   | 15.38   |
#| 45     | 23.1   | 0.02222 | 0.04329 | 0.06551   | 15.26   |
#| 50     | 21.5   | 0.02000 | 0.04651 | 0.06651   | 15.03   |
#| 55     | 20.5   | 0.01818 | 0.04878 | 0.06696   | 14.93   |

#Average = 15.31cm
#(15.31-14.95)/15.31*100=2.4% percentage error
