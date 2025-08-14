import pygame
import math
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 650
FPS = 60
background_color=(255,255,255)
U_MIN, U_MAX = 0.05, 2.0  
D_MIN, D_MAX = 0.05, 1.2 
AXIS_COLOR=(0,0,0)

start_pos=(300,255)
end_pos=(300,255)
speed=2
apple=pygame.image.load("apple.png")
apple=pygame.transform.scale(apple,(100,80))
screen = pygame.display.set_mode((WIDTH, HEIGHT))
circle=pygame.image.load("circle.png")
circle=pygame.transform.scale(circle,(100,300))
circle_pos = (680, 190)
circle_rect = circle.get_rect(topleft=circle_pos)
pygame.display.set_caption("Concave Mirror")
running=True



class Slider:
    def __init__(self,rect,minval,maxval,value):
        self.rect=pygame.Rect(rect)
        self.min=minval
        self.max=maxval
        self.val=value
        self.dragging=False
        
    def update_draw(self,surface,event=None):
        if event:
            if event.type==pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
                              self.dragging = True
            elif event.type == pygame.MOUSEBUTTONUP:
                self.dragging = False
            elif event.type == pygame.MOUSEMOTION and self.dragging:
                rel = (event.pos[0] - self.rect.x) / self.rect.width
                self.val = self.min + max(0, min(1, rel)) * (self.max - self.min)
        pygame.draw.rect(surface,(200,200,200),self.rect)
        pos_slider=self.rect.x + int((self.val - self.min) / (self.max - self.min) * self.rect.w)
        pygame.draw.circle(surface, (0, 0, 0), (pos_slider, self.rect.centery), 8)
    def collision_detection(self,circle_rect):
        return self.rect.colliderect(self.rect)
obj_slider = Slider((WIDTH//2 - 210, HEIGHT - 90, 420, 16), U_MIN, U_MAX, 0.9)


center_y=HEIGHT//2
mirror_x=int(WIDTH*0.75)

F = 0.3  
PX_PER_M = 300


def convert(m): 
    return m * PX_PER_M
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            running = False
        #elif event.type==pygame.MOUSEBUTTONDOWN:
            #i
            #f
        obj_slider.update_draw(screen, event)

      
    

    intial = obj_slider.val
    R = 2 * F #
    Fline = convert(F)
    screen.fill(background_color)
    
    pygame.draw.line(screen, AXIS_COLOR, (0, center_y), (WIDTH, center_y), 2)
    pygame.draw.line(screen, AXIS_COLOR, (mirror_x - 2*Fline, center_y-8), (mirror_x - 2*Fline, center_y+8))

    screen.blit(circle, (circle_rect))

    pygame.draw.line(screen, AXIS_COLOR, (mirror_x - Fline, center_y), (mirror_x - Fline, center_y))
    pygame.draw.line(screen, AXIS_COLOR, (mirror_x - 2*Fline, center_y), (mirror_x - 2*Fline, center_y))
    denom = 1/F - 1/intial
    v = float('infinity') if abs(denom) < 1e-9 else 1/denom
    m = -v/intial if v != float('infinity') else float('infinity')
    image_distance_m = 1 / (1 / F- 1 / intial)
    magnification = -image_distance_m / intial

    m = -v/intial
    obj_x = mirror_x - convert(intial)
    obj_top = center_y - 80
    pygame.draw.line(screen, (0,0,255), (obj_x, center_y), (obj_x, obj_top), 4)
    pygame.draw.polygon(screen, (0,0,255), [(obj_x, obj_top-10),(obj_x-8,obj_top),(obj_x+8,obj_top)])
    obj_top = center_y - 80
    if v != float('infinity'):
        img_x = mirror_x - convert(v)
        img_h = -80 * m
        pygame.draw.line(screen, (255,0,0), (img_x, center_y), (img_x, center_y+img_h), 4)
        pygame.draw.polygon(screen, (255,0,0), [(img_x, center_y+img_h+10),(img_x-8,center_y+img_h),(img_x+8,center_y+img_h)])


    pygame.draw.line(screen, (255,255,0), (obj_x, obj_top), (mirror_x, obj_top), 2)
    pygame.draw.line(screen, (255,255,0), (mirror_x, obj_top), (mirror_x - Fline, center_y), 2)

    pygame.draw.line(screen, (0,255,0), (obj_x, obj_top), (mirror_x - Fline, center_y), 2)
    pygame.draw.line(screen, (0,255,0), (mirror_x - Fline, center_y), (mirror_x, obj_top), 2)


    obj_slider.update_draw(screen)

    font = pygame.font.SysFont(None, 24)
    label_F = font.render("F", True, (0, 0, 0))
    label_C = font.render("C", True, (0, 0, 0))
    screen.blit(label_F, (mirror_x - Fline - 8, center_y + 15))
    screen.blit(label_C, (mirror_x - 2 * Fline - 8, center_y + 15))
    pygame.display.flip()


