import pygame
import random
import time
import math
import matplotlib.pyplot as plt
import tensorflow as tf
import numpy as np
import platform

ai_path = "cloud_chamber_model_v4.0.keras"
ai_model = tf.keras.models.load_model(ai_path)

magnetic_field = 0.05
# [0]: charge, [1]: mass
alpha = [2, 7300]
electron = [-1, 1]
positron = [1, 1]
muon = [-1, 200]

background_noise = random.randint(1000, 2000)

particle_type = ["electron", "muon", "alpha", "positron"]
frequency = [0, 0, 0, 0]

save_index = 0

n_generated_particles = 0
corr_guessed_particles = 0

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
    

def analysis(panel_rect):
    pygame.image.save(panel_rect, "temp_trail.png")

    img = tf.keras.utils.load_img("temp_trail.png", target_size=(256, 256))
    img_array = tf.keras.utils.img_to_array(img)
    img_array = tf.expand_dims(img_array, 0)
    prediction = ai_model.predict(img_array)
    max_result = np.argmax(prediction[0])

    if max_result == 0:
        #stampa a screen
        text = "particle generated: electron"

    elif max_result == 1:
        text = "particle generated: muon"

    elif max_result == 2:
        text = "particle generated: alpha"

    elif max_result == 3:
        text = "particle generated: positron"

    return text


def search_particle_name(name):
    for i in range(0, len(particle_type)):
        if name == particle_type[i]:
            global save_index 
            save_index = i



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
 
def show_charged_particle(background_noise):

    trail_color = 100

    scale = screen_y / 700.0

    second_extraction = random.randint(0, 1)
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

functions_list = [show_alpha, show_muon, show_charged_particle]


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

text_x = int(screen_x * 0.70)
text_y = int(screen_y * 0.92)

fps = pygame.time.Clock()

font = pygame.font.SysFont('Arial', 64)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
       
        elif event.type == pygame.KEYDOWN:        
    
            if event.key ==pygame.K_SPACE:
                selection = random.randint(0, 2)

                n_generated_particles = n_generated_particles + 1

                name, start_points_list = functions_list[selection](background_noise)
                search_particle_name(name)
                frequency[save_index] = frequency[save_index] + 1
                panel_rect = particle_panel(start_points_list)
                text_to_print = analysis(panel_rect)
                text_surface = font.render(text_to_print, True, (255, 255, 255))
                screen.blit(text_surface, (text_x, text_y))
                pygame.display.flip()  

                if name in text_to_print:
                    corr_guessed_particles = corr_guessed_particles + 1

                time.sleep(2)
                pygame.event.pump()
                screen.fill((0, 0, 0))


    pygame.display.flip()
    fps.tick(60)

incorrect_particles = n_generated_particles - corr_guessed_particles 

if incorrect_particles == 0: 
    incorrect_perc = 0.0
else:
    incorrect_perc =  round((incorrect_particles / n_generated_particles) * 100, 2)    



plt.bar(particle_type, frequency, color='skyblue', edgecolor='blue')
plt.title("cloud chamber simulation data")
plt.xlabel("particle type")
plt.ylabel("frequency (incorrect predictions percentage: " + str(incorrect_perc) + ")")
plt.show()

pygame.quit()