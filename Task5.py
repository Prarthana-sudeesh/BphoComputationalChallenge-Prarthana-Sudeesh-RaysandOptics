import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.image import imread
from matplotlib.patches import FancyArrowPatch, Rectangle


fig, ax = plt.subplots(figsize=(10, 6))
ax=fig.add_subplot(1,1,1)
fig.subplots_adjust(bottom=0.2)
xmin=-0.8
xmax=0.6
ymin=-0.4
ymax=0.4
ax.set_xlim(xmin,xmax)
ax.set_ylim(ymin,ymax)
ax.spines["left"].set_position("zero")
ax.spines["right"].set_visible( False)
ax.spines["bottom"].set_position("zero")
ax.spines["top"].set_visible( False)
plt.title("Reflection in a plane mirror")
plt.grid(True)
import os
def load_image(path, color):
    img = imread(path) if os.path.exists(path) else np.ones((100, 100, 3)) * color
    if img.ndim == 2:
        img = np.stack([img]*3, -1)
    return img
obj_xmin, obj_xmax = 0.05, 0.25
obj_ymin, obj_ymax = -0.1, 0.2
obj_extent = [obj_xmin, obj_xmax, obj_ymin, obj_ymax]
apple_img = load_image('apple.png',[1,0,0])
eye_img =load_image('eye.jpg',[1,1,1])
mirror_width=0.02
mirror_height=ymax-ymin
obj_x=-0.6
slider_ax=plt.axes([0.2,0.1,0.6,0.03])
obj_slider = Slider(
    ax=slider_ax,
    label='Object Position',
    valmin=-0.75,  # Constrained to keep virtual image visible
    valmax=-0.25,
    valinit=obj_x,
    valstep=0.000001,  # Smoothen it a bit 
    color='teal'
)
def update(val):
    ax.clear()
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.spines["left"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["bottom"].set_position("zero")
    ax.spines["top"].set_visible(False)
    ax.grid(True)
    mirror = Rectangle((-mirror_width/2, ymin), 
                      mirror_width, mirror_height,
                      fc='silver', ec='black', lw=1)
    ax.add_patch(mirror)
    obj_size = 0.12
    obj_y = 0.1
    x_start = val
    x_end = val + obj_size
    y_start = obj_y
    y_end = obj_y + obj_size
    img_extent = [x_start, x_end, y_start, y_end]
    ax.imshow(apple_img, extent=img_extent, aspect='auto')
    text_x = x_start + (x_end - x_start) / 2
    text_y = y_start - 0.05
    ax.text(text_x, text_y, 'Object', ha='center')
    eye_size=0.1
    eye_x = 0.4
    eye_y = -0.3
    ax.imshow(eye_img, extent=[eye_x, eye_x+eye_size, eye_y, eye_y+eye_size])
    ax.text(eye_x+eye_size/2, eye_y-0.07, 'Observer', ha='center')
    virtual_x=-val
    virtual_size=obj_size
    ax.imshow(apple_img,extent=[virtual_x,virtual_x+virtual_size,obj_y,obj_y+virtual_size])
    ax.text(virtual_x+virtual_size/2, obj_y-0.05, 'Virtual Image', ha='center', alpha=0.7)
    arrow_style = dict(arrowstyle='->', color='red', lw=1.5, mutation_scale=15)
    dash_style = dict(arrowstyle='->', color='blue', lw=1, linestyle='--')
    obj_top=(val+obj_size,obj_y+obj_size)
    mirror_pt = (0, obj_y+obj_size*0.7)  
    eye_pt = (eye_x, eye_y+eye_size)
    ax.add_patch(FancyArrowPatch(obj_top, mirror_pt, **arrow_style))
    ax.add_patch(FancyArrowPatch(mirror_pt, eye_pt, **arrow_style))    
    virt_pt = (virtual_x, obj_y+obj_size)
    ax.add_patch(FancyArrowPatch(virt_pt, eye_pt, **dash_style))

obj_slider.on_changed(update)
update(obj_x)

plt.show()

