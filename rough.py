import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from matplotlib.widgets import Slider
import math

# Triangle vertices (centered)
A = np.array([0, 1])
B = np.array([-1, -0.5])
C = np.array([1, -0.5])
triangle = np.array([A, B, C, A])  # close the triangle

# Create figure and axes
fig, ax = plt.subplots(figsize=(8,5))
fig.subplots_adjust(bottom=0.2)
L=1.5
theta1=90

# Plot triangle edges
ax.plot(triangle[:,0], triangle[:,1], 'k-', linewidth=2)

ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03])
angle_slider = Slider(
    ax=ax_slider,
    label='Incidence Angle (°)',
    valmin=0,
    valmax=80,
    valinit=theta1,
    valstep=1
)
final_x=-0.5
final_y=0.25
def snell(n1,n2,theta1):
    theta2=(n1*np.sin(math.radians(theta1)))/n2
    return theta2

def coordinates(L,theta1):
    theta=snell(n1,n2,theta1)
    dx=L*np.cos(math.radians(theta))
    dy=L*np.sin((math.radians(theta)))
    return dx,dy
n1=1
n2=2


# Fill triangle
ax.fill(triangle[:,0], triangle[:,1], color='lightblue', alpha=0.3)
arrow_style = dict(arrowstyle='->', color='red', lw=1.5, mutation_scale=15)
dash_style = dict( color='green',linestyle='--',lw=1.5)
ax.scatter(triangle[:,0], triangle[:,1], color='red')
ax.text(A[0], A[1], 'A', fontsize=10, ha='right')
ax.text(B[0], B[1], 'B', fontsize=10, ha='left')
ax.text(C[0], C[1], 'C', fontsize=10, ha='center', va='bottom')


# Compute the absolute coordinates for the refracted ray
def absolute_coordinates(start, L, theta1):
    theta = snell(n1, n2, theta1)
    dx = L * np.cos(theta)
    dy = L * np.sin(theta)
    return start[0] + dx, start[1] + dy

# Add arrows
arrow1 = FancyArrowPatch((-2, -0.5), (final_x, final_y), **arrow_style)
arrow2 = FancyArrowPatch((-1, 0.25), (0, 0.25), **dash_style)
end_refracted = coordinates(L, 45)  # start with 45°
arrow3 = FancyArrowPatch((final_x, final_y), end_refracted, **arrow_style)
#
end_points=absolute_coordinates(end_refracted,L,snell(n1,n2,theta1)-0.1)
arrow4=FancyArrowPatch(end_refracted,end_points, **arrow_style)
ax.add_patch(arrow1)
ax.add_patch(arrow2)
ax.add_patch(arrow3)#ax.add_patch(arrow4)

# Set axis properties
ax.set_aspect('equal')
ax.set_xticks(np.arange(-2, 4, 0.5))  
ax.set_yticks(np.arange(-2, 2.1, 0.25))

plt.show()
