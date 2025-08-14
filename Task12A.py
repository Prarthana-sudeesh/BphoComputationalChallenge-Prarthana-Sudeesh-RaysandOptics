import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from matplotlib.widgets import Slider
import math
# Triangle vertices 
A = np.array([0, 1])
B = np.array([-1, -0.5])
C = np.array([1, -0.5])
fig, ax = plt.subplots(figsize=(8,5))
fig.subplots_adjust(bottom=0.2)
  # close the triangle
triangle = np.array([A, B, C, A])
ax.fill(triangle[:,0], triangle[:,1], color='lightblue', alpha=0.3)
ax.scatter(triangle[:,0], triangle[:,1], color='red')
ax.text(A[0], A[1], 'A', fontsize=10, ha='right')
ax.text(B[0], B[1], 'B', fontsize=10, ha='left')
ax.text(C[0], C[1], 'C', fontsize=10, ha='center', va='bottom')
# Snells law
def snell(n1,n2,t1):
    x=(n1*math.sin(math.radians(t1)))/n2
    return None if abs(x)>1 else math.degrees(math.asin(x))
def coordinates_from_angle(L, theta_deg):
    dx = L * np.cos(np.radians(theta_deg))
    dy = L * np.sin(np.radians(theta_deg))
    return dx, dy
intial_theta=7
n1=1
n2=1.5
L=1
start_x=-2
start_y=0
final_x=-0.5
final_y=0.25
def coordinates(L, initial):
    theta = snell(n1, n2, initial)
    if theta is None:
        return 0, 0
    dx = L * np.cos(np.radians(theta))
    dy = L * np.sin(np.radians(theta))
    return dx, dy
incident_angle=np.arctan((0.25/1.5))
incident_angle_degrees=np.degrees(incident_angle)

arrow_style = dict(arrowstyle='->', color='red', lw=1.5, mutation_scale=15)
dash_style = dict( color='green',linestyle='--',lw=1.5)
arrow1 = FancyArrowPatch((start_x,start_y), (final_x, final_y), **arrow_style)
end_x = final_x + coordinates(L, intial_theta)[0]
end_y = final_y + coordinates(L, intial_theta)[1]
arrow2 = FancyArrowPatch((final_x, final_y), (end_x, end_y), **arrow_style)
end_x2 = end_x + coordinates_from_angle(L, -intial_theta)[0]
end_y2 = end_y + coordinates_from_angle(L, -intial_theta)[1]
arrow3 = FancyArrowPatch((end_x, end_y), (end_x2, end_y2), **arrow_style)
ax.add_patch(arrow1)
ax.add_patch(arrow2)
ax.add_patch(arrow3)
ax.text(1.0, -0.1, f'Incident θ1 = {intial_theta}°, Refracted θ2 = {snell(n1, n2, intial_theta):.1f},  θ3 = {-intial_theta}',
        fontsize=12, ha='right', va='top', transform=ax.transAxes)
L = 0.5                     
m = -2/3                   
dx = (L / 2) / math.sqrt(1 + m**2)
dy = m * dx
x1, y1 = final_x - dx, final_y - dy
x2, y2 = final_x + dx, final_y + dy
m1 = 2/3                  
dx2 = (L / 2) / math.sqrt(1 + m1**2)
dy2 = m1 * dx2
x3, y3 = 0.5- dx2, 0.27 - dy2
x4, y4 = 0.5 + dx2, 0.27 + dy2
plt.plot([x1, x2], [y1, y2], 'b-', linewidth=2)
plt.plot([x3, x4], [y3, y4], 'b-', linewidth=2)
ax.set_title('Prism Refraction', fontsize=14)
ax.plot(triangle[:,0], triangle[:,1], 'k-', linewidth=2)
ax.set_aspect('equal')
ax.set_xticks(np.arange(-2, 4, 0.5))  
ax.set_yticks(np.arange(-2, 2.1, 0.25))
plt.grid(True)
plt.show()