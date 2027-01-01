import pygame
import random
import math
import tensorflow as tf
import numpy as np
import platform
import os



magnetic_field = 0.05
# [0]: charge, [1]: mass
alpha = [2, 7300]
electron = [-1, 1]
positron = [1, 1]
muon = [-1, 200]

background_noise = random.randint(1000, 2000)




current_os = platform.system()

screen_x = 800
screen_y = 600

panel_side = 600

def win_window():
    #using the hwnd code
    hwnd = pygame.display.get_wm_info()['window']
    ctypes.windll.user32.ShowWindow(hwnd, 3)

    #forcing the os to notice the update
    for l in range(0, 5):
        pygame.event.pump()
        pygame.display.flip()
    

def show_noise(background_noise):
    points = np.random.randint(0, [screen_x, screen_y], size=(background_noise, 2))
    pixel = pygame.surfarray.pixels3d(screen)
    #slicing
    pixel[points[:, 0], points[:, 1]] = (255, 255, 255)
    del pixel


    

def show_alpha(background_noise):
    
    hypotenuse = 5
    start_x = random.randint(int(screen_x * 0.1), int(screen_x * 0.9))
    start_y = random.randint(int(screen_y * 0.1), int(screen_y * 0.9))
    angle = math.radians(random.uniform(0, 360))

    start_points_list = []
    start_points_list.append(start_x)
    start_points_list.append(start_y)

    dx = math.cos(angle) * hypotenuse
    dy = math.sin(angle) * hypotenuse

    trail_length = random.randint(int(screen_y * 0.14), int(screen_y * 0.18))
    par = trail_length // hypotenuse

    thickness = int(screen_y * 0.007)

    for i in range(0, par):  
        old_x = start_x 
        old_y = start_y 

        start_x = start_x + dx 
        start_y = start_y + dy 

        pygame.draw.line(screen, (255, 255, 255), (old_x, old_y), (start_x, start_y),  thickness) 
    show_noise(background_noise)
    
    return "alpha", start_points_list       
          
    
    
def show_muon(background_noise):

    hypotenuse = 5
    start_x = random.randint(50, 1000)
    start_y = 0

    start_points_list = []
    start_points_list.append(start_x)
    start_points_list.append(start_y)

    angle = random.randint(45, 135)
    if angle == 90:
        #avoiding zero division
        s = random.randint(0, 1)
        if s == 0:
            angle = 89
        else:
            angle = 91

    angle = math.radians(angle)
    angle_tangent = math.tan(angle)
        
    dx = math.cos(angle) * hypotenuse
    dy = math.sin(angle) * hypotenuse

    
    trail_length = math.sqrt((screen_y ** 2) + (screen_y / angle_tangent) ** 2)
    par = int(trail_length // hypotenuse)

    for i in range(0, par):  
        old_x = start_x 
        old_y = start_y 

        start_x = start_x + dx 
        start_y = start_y + dy 

        
        pygame.draw.line(screen, (255, 255, 255), (old_x, old_y), (start_x, start_y), 1)
    show_noise(background_noise)
    return "muon", start_points_list
 
def show_charged_particle(background_noise, second_extraction):

    trail_color = 100

    scale = screen_y / 700.0

    step_length = 5
    trail_length = random.randint(int(800 * scale), int(1200 * scale))
    start_x = random.randint(int(screen_x * 0.20), int(screen_x * 0.80))
    start_y = random.randint(int(screen_y * 0.20), int(screen_y * 0.80))
    velocity = random.uniform(4, 8)
    angle = math.radians(random.uniform(0, 360))

    if second_extraction == 0:
        elec_pos_selection = "electron"
    
    elif second_extraction == 1:
        elec_pos_selection = "positron"

    par = int(trail_length // step_length) 


    for i in range(0, par):

        old_x = start_x
        old_y = start_y

        dx = math.cos(angle) * step_length
        dy = math.sin(angle) * step_length

        start_x = old_x + dx
        start_y = old_y + dy


        velocity = velocity * 0.995

        if second_extraction == 0:
            
            curvature_radius = (electron[1] * velocity) / (magnetic_field * abs(electron[0])) * scale
            step_deviation = step_length / curvature_radius
            angle = angle + step_deviation
        elif second_extraction == 1:
            
            curvature_radius = (positron[1] * velocity) / (magnetic_field * abs(positron[0])) * scale
            step_deviation = step_length / curvature_radius
            angle = angle - step_deviation

        start_points_list = []
        start_points_list.append(start_x)
        start_points_list.append(start_y)
        
        if trail_color < 255: 
            trail_color = trail_color + 1
        
        pygame.draw.line(screen, (trail_color, trail_color, trail_color), (old_x, old_y), (start_x, start_y), 1)
    
    show_noise(background_noise)
    return elec_pos_selection, start_points_list

def particle_panel(start_points_list):
    panel = pygame.Rect(0, 0, panel_side, panel_side)
    panel.center = (start_points_list[0], start_points_list[1])
    panel.clamp_ip(screen.get_rect())
    panel_rect = screen.subsurface(panel)

    return panel_rect

if current_os == "Windows": 
    import ctypes

    #impeding windows to modify window dimension
    ctypes.windll.user32.SetProcessDPIAware()


pygame.init()

if current_os == "Windows": 
    screen = pygame.display.set_mode((screen_x, screen_y), pygame.RESIZABLE)
    win_window()

else:
    screen_info = pygame.display.Info()
    screen_x = int(screen_info.current_w)
    screen_y = int(screen_info.current_h)
    screen = pygame.display.set_mode((screen_x, screen_y), pygame.RESIZABLE)

pygame.display.set_caption("cloud chamber simulation")

screen_x, screen_y = screen.get_size()

os.makedirs(os.path.join("dataset", "alpha"), exist_ok=True)
os.makedirs(os.path.join("dataset", "muon"), exist_ok=True)
os.makedirs(os.path.join("dataset", "electron"), exist_ok=True)
os.makedirs(os.path.join("dataset", "positron"), exist_ok=True)

photo_for_particle = 1200
for i in range(0, photo_for_particle):
    screen.fill((0, 0, 0))
    _, start_points_list = show_alpha(background_noise)
    panel_rect = particle_panel(start_points_list)
    pygame.image.save(panel_rect, os.path.join("dataset", "alpha", f"trail_{i}.png"))
    pygame.event.pump()
for j in range(0, photo_for_particle):
    screen.fill((0, 0, 0))
    _, start_points_list = show_muon(background_noise)
    panel_rect = particle_panel(start_points_list)
    pygame.image.save(panel_rect, os.path.join("dataset", "muon", f"trail_{j}.png"))
    pygame.event.pump()
for l in range(0, photo_for_particle):
    screen.fill((0, 0, 0))
    second_extraction = 0 
    _, start_points_list = show_charged_particle(background_noise, second_extraction)
    panel_rect = particle_panel(start_points_list)
    pygame.image.save(panel_rect, os.path.join("dataset", "electron", f"trail_{l}.png"))
for k in range(0, photo_for_particle):
    screen.fill((0, 0, 0))
    second_extraction = 1 
    _, start_points_list = show_charged_particle(background_noise, second_extraction)
    panel_rect = particle_panel(start_points_list)
    pygame.image.save(panel_rect, os.path.join("dataset", "positron", f"trail_{k}.png"))
    pygame.event.pump()

pygame.quit()