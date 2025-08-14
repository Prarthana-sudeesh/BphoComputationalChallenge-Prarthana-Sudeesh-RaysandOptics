import numpy as np
import matplotlib.pyplot as plt
import math

# Create a model of primary and secondary rainbows 
# you would see at sea level (with no topographic obstructions) for 
#different angles of (anti) solar elevation.

plt.figure(figsize=(8, 6))
def rainbow(sun_height,R):
    antisolar_alt=-sun_height
    high=R-sun_height
    if high <=0 :
        return None
    azimuths=[]# new this is a way of telling the horixontal left or right on
    #earth where altitude is the up and down on earth.
    altitudes=[]

    for x in range(-180,180,1):
        distance=R
        antisolar_rad=math.radians(antisolar_alt)
        dist_rad=math.radians(distance)
        x_rad=math.radians(x)
        # Formula from spherical geometry that I used:
        # sin(alt_p) = sin(alt_c) * cos(R) + cos(alt_c) * sin(R) * cos(phi)
        # Only keep points above horizon
        term1 = math.sin(antisolar_rad) * math.cos(dist_rad)
        term2 = math.cos(antisolar_rad) * math.sin(dist_rad) * math.cos(x_rad)
        alt_p_rad = math.asin(term1 + term2)

        # Convert to degrees
        alt_p_deg = math.degrees(alt_p_rad)

        if alt_p_deg > 0:
            azimuths.append(x_rad)
            altitudes.append(alt_p_deg)
    return azimuths, altitudes


sun_height=[0,10,20,30,40]
R_primary=42 #the primary radius in radians
R_secondary=51 #the secondary radius in rad
for i in sun_height:
    x, y = rainbow(i, R_primary)
    plt.plot(x, y,'-',label="Primary") 

for i in sun_height:
    x, y = rainbow(i, R_secondary)
    plt.plot(x, y,'--',label='Secondary') 

plt.axhline(0, color='black', linewidth=0.5)
plt.xlabel("Azimuth from antisolar point (°)")
plt.ylabel("Altitude (°)")
plt.legend()
plt.title("Primary  and Secondary Rainbows solar level")
plt.grid(True)
plt.show()















