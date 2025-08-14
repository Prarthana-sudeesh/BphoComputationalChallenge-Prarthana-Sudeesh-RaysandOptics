import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib.image import imread

fig,ax=plt.subplots(figsize=(10,5))
plt.subplots_adjust(bottom=0.25)

ax.set_xlim(-1.0, 1.0)
ax.set_ylim(-0.6, 0.6)

mirror_x = 0.3
F = 0.25
f = -F

obj_height = 0.2
obj_width = 0.15

apple=imread('apple.png')
circle=imread('circle.png')

ax.imshow(circle,extent=[mirror_x-0.5,mirror_x,0.6,-0.6])
ax.axhline(0,color="black",lw=0.5)

ax.set_title('Convex Mirror ')

ax.plot(mirror_x-F,0,'ro')#using variable so I can link them and
#they all get updated immediately 
ax.text(mirror_x - F, -0.05, 'F', ha='center')
ax.plot(mirror_x - 2*F, 0, 'go')
ax.text(mirror_x - 2*F, -0.05, 'C', ha='center')

ray1,=ax.plot([],[],'r',lw=1.5)
ray1_dotted,=ax.plot([],[],'r--',lw=1)
ray2,=ax.plot([],[],'g',lw=1.5)
ray2_dotted,=ax.plot([],[],'g--',lw=1)

real_obj=ax.imshow(apple,extent=[-0.8,-0.65,0,obj_height], aspect='auto', zorder=5)
virtual_obj=ax.imshow(apple,extent=[0,0,0,obj_height], aspect='auto', zorder=5,alpha=0.6)

def update(val):
    obj_x = val #intial
    u = mirror_x - obj_x
    v = 1 / (1/f - 1/u)  # convex mirror formula
    m = -v/u

    img_height = m * obj_height
    img_width = m * obj_width
    img_x = mirror_x + v 


    real_obj.set_extent([obj_x - obj_width/2, obj_x + obj_width/2, 0, obj_height])


    virtual_obj.set_extent([img_x - img_width/2, img_x + img_width/2, 0, img_height])


    ray1.set_data([obj_x, mirror_x-0.03], [obj_height, obj_height])
    ray1_dotted.set_data([mirror_x-0.02, img_x], [obj_height, img_height])


    ray2.set_data([obj_x, mirror_x], [obj_height, 0.0])
    ray2_dotted.set_data([mirror_x-0.02, img_x], [0.0, img_height])

    fig.canvas.draw_idle()#i

ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03])
slider = Slider(ax_slider, 'Object X', -0.9, 0.0, valinit=-0.6)
slider.on_changed(update)

# Initial draw
update(-0.6)
plt.show()


