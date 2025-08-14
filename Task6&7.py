import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib.image import imread



fig, ax = plt.subplots(figsize=(10, 5))
plt.subplots_adjust(bottom=0.3)  

def load_image():
    return imread('apple.png')

apple = load_image()


initial_obj_pos = -0.3  # Start beyond 2F
initial_diameter = 60  # cm
initial_n = 1.5  # refractive index
focal_length = 0.1  # Initial focal length


ax.set_xlim(-1.5, 1.5)  # Extended range so it will last
ax.set_ylim(-0.8, 0.8)
ax.axhline(0, color='black', lw=0.5)  # Principal axis
ax.grid(True)
ax.set_title('Convex Lens Interactive Diagram with Apple Object', pad=20)


def draw_lens(diameter):
    lens_width = 0.05
    lens_height = diameter/100  # Scale diameter to plot units
    return Rectangle((-lens_width/2, -lens_height/2), 
                    lens_width, lens_height, 
                    fc='yellow', ec='blue', alpha=0.7)

# Create sliders
ax_obj = plt.axes([0.2, 0.2, 0.6, 0.03])
ax_diam = plt.axes([0.2, 0.15, 0.6, 0.03])
ax_n = plt.axes([0.2, 0.1, 0.6, 0.03])

slider_obj = Slider(ax_obj, 'Object Position', -1.2, -0.2, valinit=initial_obj_pos)
slider_diam = Slider(ax_diam, 'Diameter (cm)', 30, 100, valinit=initial_diameter)
slider_n = Slider(ax_n, 'Refractive Index', 1.2, 2.0, valinit=initial_n)

def update(val):
    ax.clear()
    obj_pos = slider_obj.val
    diameter = slider_diam.val
    n = slider_n.val
    
    # Calculate focal length using lensmaker's formula (simplified)
    focal_length = 0.5 * (n - 1) * (100/diameter)
    F = focal_length
    twoF = 2*focal_length
    
    # Setup axes
    ax.axhline(0, color='black', lw=0.5)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-0.8, 0.8)
    ax.set_title('Convex Lens ')
    
    # Draw lens
    lens = draw_lens(diameter)
    ax.add_patch(lens)
    ax.text(0, 0.35, 'CVX LENS <>', ha='center', weight='bold')
    

    ax.plot(F, 0, 'ro')  # F
    ax.plot(twoF, 0, 'go')  # 2F
    ax.plot(-F, 0, 'ro', alpha=0.3)  # Virtual F
    ax.plot(-twoF, 0, 'go', alpha=0.3)  # Virtual 2F
    ax.text(F, -0.05, 'F', ha='center')
    ax.text(twoF, -0.05, '2F', ha='center')
    ax.text(-F, -0.05, 'F\'', ha='center', alpha=0.5)
    ax.text(-twoF, -0.05, '2F\'', ha='center', alpha=0.5)
    

    obj_height = 0.2
    obj_width = 0.2
    ax.imshow(apple, extent=[obj_pos, obj_pos+obj_width, 0, obj_height], aspect='auto')
    ax.text(obj_pos+obj_width/2, -0.1, 'Apple', ha='center')
    

    arrow_style = dict(arrowstyle='->', color='red', lw=1.5, mutation_scale=15)
    dash_style = dict(arrowstyle='->', color='blue', lw=1, linestyle='--')
    focal_style = dict(arrowstyle='->', color='green', lw=1.2)
    
    # Top
    obj_top = (obj_pos+obj_width/2, obj_height)
    

    
    if obj_pos < -F:
        img_pos = 1/(1/F - 1/abs(obj_pos))
        img_height = -obj_height * (img_pos/abs(obj_pos))
        ax.imshow(apple, extent=[img_pos, img_pos+obj_width, img_height-0.05, img_height+obj_height-0.05], 
                aspect='auto', alpha=0.7)
        ax.text(img_pos+obj_width/2, img_height-0.1, 'Object', ha='center')
        ax.plot([img_pos, img_pos+obj_width], [img_height, img_height], 'k--', lw=0.5)
    else:
        img_pos = 1/(1/F + 1/abs(obj_pos))
        img_height = -obj_height * abs(img_pos/obj_pos) 
        flipped_apple = np.flipud(apple)  # Flip the image upside down
        ax.imshow(flipped_apple, extent=[img_pos, img_pos+obj_width, img_height-0.08, img_height+obj_height-0.08],aspect='auto', alpha=0.5)
        ax.text(img_pos+obj_width/2, img_height-0.1, 'Object reflected', ha='center', alpha=0.7, fontsize=12, weight='bold')
    ax.add_patch(FancyArrowPatch(obj_top, (0, obj_height), **arrow_style))
    ax.add_patch(FancyArrowPatch((0, obj_height), (img_pos+obj_width/2, img_height+obj_height/2), **arrow_style))
        
    ax.add_patch(FancyArrowPatch(obj_top, (0, 0), **arrow_style))
    ax.add_patch(FancyArrowPatch((0, 0), (img_pos+obj_width/2, img_height+obj_height/2), **arrow_style))

    
    #ax.add_patch(FancyArrowPatch((0, obj_height/2), (1.5, obj_height*1.8), **focal_style))

slider_obj.on_changed(update)
slider_diam.on_changed(update)
slider_n.on_changed(update)

reset_ax = plt.axes([0.8, 0.025, 0.1, 0.04])
button = Button(reset_ax, 'Reset', color='yellow') # more easier than doing it separetly allows for modularity
def reset(event):
    slider_obj.reset()
    slider_diam.reset()
    slider_n.reset()
button.on_clicked(reset)

update(None)
plt.show()
