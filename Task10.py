import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg
import math
from matplotlib.image import imread
fig,ax=plt.subplots(figsize=(10,6))
apple=mpimg.imread('apple.png')
arc_deg = 360    
arc_rad=math.radians(arc_deg)
Rf = 5                         # outer arc radius 
change_r = 4                         # radial depth 
theta_start_deg = -arc_deg / 2
H, W = apple.shape[:2]
theta_arc = arc_rad
theta_start = theta_start_deg
v_x=[]
v_y=[]
C=[]
#The image is a table that can be shown to be  rows and columns
for row in range(H):
    for col in range(W):
        #used vertical and horixontal components of the arc to calculate the coordinates and to calculate the theta and radius 
        # i used formula involving the start and end angle
        theta = theta_start + (col / (W - 1)) * theta_arc
        r = Rf - (row / (H - 1)) * change_r
        x_coord = r * math.cos(theta)
        y_coord = r * math.sin(theta)
        v_x.append(x_coord)
        v_y.append(y_coord)
        C.append(apple[row, col, :3])
ax.imshow(apple, extent=[-0.9, 0.9, -0.9, 0.9], origin='upper')
ax.set_xlim(-Rf - 4, Rf + 4)
ax.set_ylim(-Rf - 4, Rf + 4)
ax.scatter(v_x, v_y, s=5, c=C)
t = np.linspace(0, 2*np.pi, 200)#draw a little circle
ax.plot(0, -0.1, 'r.', markersize=10)
ax.plot(np.cos(t), np.sin(t), 'k', linewidth=1.5)
ax.grid(True)
ax.set_title('Distorted Anamorphic image')
plt.show()

