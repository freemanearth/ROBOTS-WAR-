import warnings
warnings.filterwarnings("ignore")
import pygame
import random
import math
import numpy
pygame.init()
pygame.mixer.init()

#------------------------------ini
# --- setupscreen ---
screen = pygame.display.set_mode((1000, 730))
pygame.display.set_caption("ROBOTS WAR")

#-----------------------------------------------------imports
# background
planet = pygame.image.load("./Background/3764977915.png").convert_alpha()
moon_surface = pygame.image.load("./Background/mooncut.png").convert_alpha()
background = pygame.image.load("./Background/space_bg.png").convert()

#robots
orange = pygame.image.load('./Full Mechs Assets/Orange/O1_Full.png').convert_alpha()
blue = pygame.image.load('./Full Mechs Assets/Blue/B1_Full.png').convert_alpha()
cyan = pygame.image.load('./Full Mechs Assets/Cyan/C3_Full.png').convert_alpha()
green = pygame.image.load('./Full Mechs Assets/Green/G1_Full.png').convert_alpha()
grey = pygame.image.load('./Full Mechs Assets/Grey/Gr3_Full.png').convert_alpha()
red = pygame.image.load('./Full Mechs Assets/Red/R1_Full.png').convert_alpha()
yellow = pygame.image.load('./Full Mechs Assets/Yellow/Y3_Full.png').convert_alpha()
pink = pygame.image.load('./Full Mechs Assets/Pink/Pk1_Full.png').convert_alpha()
purple = pygame.image.load('./Full Mechs Assets/Purple/P1_Full.png').convert_alpha()
#level2
orange_level2 = pygame.image.load('./Full Mechs Assets/Orange/O4_Full.png').convert_alpha()
blue_level2 = pygame.image.load('./Full Mechs Assets/Blue/B4_Full.png').convert_alpha()
cyan_level2 = pygame.image.load('./Full Mechs Assets/Cyan/C2_Full.png').convert_alpha()
green_level2 = pygame.image.load('./Full Mechs Assets/Green/G3_Full.png').convert_alpha()
grey_level2 = pygame.image.load('./Full Mechs Assets/Grey/Gr2_Full.png').convert_alpha()
red_level2 = pygame.image.load('./Full Mechs Assets/Red/R3_Full.png').convert_alpha()
yellow_level2 = pygame.image.load('./Full Mechs Assets/Yellow/Y1_Full.png').convert_alpha()
pink_level2 = pygame.image.load('./Full Mechs Assets/Pink/Pk3_Full.png').convert_alpha()
purple_level2 = pygame.image.load('./Full Mechs Assets/Purple/P4_Full.png').convert_alpha()
#level3
orange_level3 = pygame.image.load('./Full Mechs Assets/Orange/O3_Full.png').convert_alpha()
blue_level3 = pygame.image.load('./Full Mechs Assets/Blue/B3_Full.png').convert_alpha()
cyan_level3 = pygame.image.load('./Full Mechs Assets/Cyan/C1_Full.png').convert_alpha()
green_level3 = pygame.image.load('./Full Mechs Assets/Green/G4_Full.png').convert_alpha()
grey_level3 = pygame.image.load('./Full Mechs Assets/Grey/Gr1_Full.png').convert_alpha()
red_level3 = pygame.image.load('./Full Mechs Assets/Red/R4_Full.png').convert_alpha()
yellow_level3 = pygame.image.load('./Full Mechs Assets/Yellow/Y2_Full.png').convert_alpha()
pink_level3 = pygame.image.load('./Full Mechs Assets/Pink/Pk4_Full.png').convert_alpha()
purple_level3 = pygame.image.load('./Full Mechs Assets/Purple/P3_Full.png').convert_alpha()

#Panels
log_panel_width = 280
margin = 40
play_area_x_start = log_panel_width + margin
play_area_width = screen.get_width() - play_area_x_start
play_area_center_x = play_area_x_start + (play_area_width // 2)
log_panel_img_original = pygame.image.load("./PNG/Hangar/Window.png").convert_alpha()
log_panel_img = pygame.transform.scale(log_panel_img_original, (log_panel_width, 435))
log_panel_rect = log_panel_img.get_rect(midleft=(20, -70 + screen.get_height() // 2))
#selection panel
attri_window_original = pygame.image.load("./PNG/Pause/Window.png").convert_alpha()
attri_window_original = pygame.transform.scale(attri_window_original, (380, 200))

#button:menu
start_button_original = pygame.image.load("./PNG/Main_Menu/Start_BTN.png").convert_alpha()
exit_button_original = pygame.image.load("./PNG/Main_Menu/Exit_BTN.png").convert_alpha()
credits_button_original = pygame.image.load("./PNG/Buttons/BTNs/Info_BTN.png").convert_alpha()
start_button = pygame.transform.scale(start_button_original, (328, 97))
exit_button = pygame.transform.scale(exit_button_original, (328, 97))
credits_button_original = pygame.transform.scale(credits_button_original, (70, 70))
#selection
forward_button_original = pygame.image.load("./PNG/Hangar/Forward_BTN.png").convert_alpha()
backward_button_original = pygame.image.load("./PNG/Hangar/Backward_BTN.png").convert_alpha()
forward_button_original = pygame.transform.scale(forward_button_original, (70, 70))
backward_button_original = pygame.transform.scale(backward_button_original, (70, 70))
blank_button_original = pygame.image.load("./PNG/Hangar/Table_02.png").convert_alpha()
select_button_original = pygame.transform.scale(blank_button_original, (260, 60))
attack_button_original = pygame.transform.scale(blank_button_original, (120, 60))
exit_anytime_button = pygame.transform.scale(exit_button_original, (220, 50))

#battle
replay_button_original = pygame.image.load("./PNG/Buttons/BTNs/Replay_BTN.png").convert_alpha()
sound_button_original = pygame.image.load("./PNG/Buttons/BTNs/Sound_BTN.png").convert_alpha()
howtoplay_button_original = pygame.image.load("./PNG/Buttons/BTNs/FAQ_BTN.png").convert_alpha()
close_button_original = pygame.image.load("./PNG/Buttons/BTNs/Close_BTN.png").convert_alpha()
levelup_icon_original = pygame.image.load("./PNG/Upgrade/Speed_Icon.png").convert_alpha()

replay_button_original = pygame.transform.scale(replay_button_original, (70, 70))
sound_button_original = pygame.transform.scale(sound_button_original, (70, 70))
howtoplay_button_original = pygame.transform.scale(howtoplay_button_original, (70, 70))
close_button_original = pygame.transform.scale(close_button_original, (50, 50))
# battle result images
you_win_original = pygame.image.load("./PNG/You_Win/You_Win.png").convert_alpha()
you_lose_original = pygame.image.load("./PNG/You_Lose/You_Lose.png").convert_alpha()

# selection outline
selection_outline_original = pygame.image.load("./02.png").convert_alpha()
outline_frame_width, outline_frame_height = 32, 32
outline_start_x, outline_start_y = 0, 128  # bottom-left block
outline_frames = []

for i in range(4):
    rect = pygame.Rect(outline_start_x + i * outline_frame_width, 
                       outline_start_y, outline_frame_width, outline_frame_height)
    frame = selection_outline_original.subsurface(rect)
    frame = pygame.transform.scale(frame, (170, 170))
    
    frame = frame.copy()  # make a copy to modify
    arr = pygame.surfarray.pixels3d(frame)
    alpha_arr = pygame.surfarray.pixels_alpha(frame)
    
    for y in range(arr.shape[1]):
        for x in range(arr.shape[0]):
            r, g, b = arr[x, y, 0], arr[x, y, 1], arr[x, y, 2]
            if r < 30 and g < 30 and b < 30:
                alpha_arr[x, y] = 0  #black parts to be transparent
    
    del arr
    del alpha_arr
    outline_frames.append(frame)

#effects
laser_frames = []
for i in range(320, 352):
    frame = pygame.image.load(f"./Bullets/LaserEnemyB_46x{i}.png").convert_alpha()
    laser_frames.append(frame)

explosion_frames = []
for i in range(1, 11):
    path = f"./Bullets/Expl_Circular_B_{i}.png" 
    frame = pygame.image.load(path).convert_alpha()
    frame = pygame.transform.scale(frame, (140, 140))
    explosion_frames.append(frame)

#smaller explosion frames for attack anime
attack_explosion_frames = []
for i in range(1, 11):
    path = f"./Bullets/Expl_Circular_B_{i}.png"
    frame = pygame.image.load(path).convert_alpha()
    frame = pygame.transform.scale(frame, (70, 70))
    attack_explosion_frames.append(frame)

#robot attri icons
attack_icon  = pygame.image.load("./PNG/Upgrade/Damage_Icon.png").convert_alpha()
defense_icon = pygame.image.load("./PNG/Upgrade/Armor_Icon.png").convert_alpha()
health_icon  = pygame.image.load("./PNG/Upgrade/HP_Icon.png").convert_alpha()
xp_icon      = pygame.image.load("./PNG/You_Win/Star_01.png").convert_alpha()
xp_icon_level2 = pygame.image.load("./PNG/You_Win/Star_02.png").convert_alpha()
xp_icon_level3 = pygame.image.load("./PNG/You_Win/Star_03.png").convert_alpha()

#hover effect
def make_brighter(image, factor=1.3):
    brighter = image.copy(); arr = pygame.surfarray.pixels3d(brighter)
    arr[:] = (arr * factor).clip(0, 255); del arr; return brighter

start_button_hover = make_brighter(start_button)
exit_button_hover = make_brighter(exit_button)
forward_button_hover_img = make_brighter(forward_button_original)
backward_button_hover_img = make_brighter(backward_button_original)
select_button_hover = make_brighter(select_button_original)
replay_button_hover = make_brighter(replay_button_original)
sound_button_hover = make_brighter(sound_button_original)
howtoplay_button_hover = make_brighter(howtoplay_button_original)
close_button_hover = make_brighter(close_button_original)
attack_button_hover = make_brighter(attack_button_original)
credits_button_hover = make_brighter(credits_button_original)
exit_anytime_button_hover = make_brighter(exit_anytime_button)


#cut frames
def spritesheet_frames(sheet, frame_width, frame_height, start_frame, end_frame):
    frames = []
    for i in range(start_frame, end_frame):
        frame_rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
        frames.append(sheet.subsurface(frame_rect))
    return frames

#frames, 90 for planet, 36 for robots: first 13 idle, 14-36 attack
planet_frames = spritesheet_frames(planet, 100, 100, 0, 90)

orange_frames = spritesheet_frames(orange, 80, 80, 0, 13)
blue_frames = spritesheet_frames(blue, 80, 80, 0, 13)
cyan_frames = spritesheet_frames(cyan, 80, 80, 0, 13)
green_frames = spritesheet_frames(green, 96, 80, 0, 13)
grey_frames = spritesheet_frames(grey, 80, 80, 0, 13)
red_frames = spritesheet_frames(red, 80, 80, 0, 13)
yellow_frames = spritesheet_frames(yellow, 80, 80, 0, 13)
pink_frames = spritesheet_frames(pink, 80, 80, 0, 13)
purple_frames = spritesheet_frames(purple, 80, 80, 0, 13)

orange_attack_frames = spritesheet_frames(orange, 80, 80, 14, 36)
blue_attack_frames = spritesheet_frames(blue, 80, 80, 14, 36)
cyan_attack_frames = spritesheet_frames(cyan, 80, 80, 14, 36)
green_attack_frames = spritesheet_frames(green, 96, 80, 14, 36)
grey_attack_frames = spritesheet_frames(grey, 80, 80, 14, 36)
red_attack_frames = spritesheet_frames(red, 80, 80, 14, 36)
yellow_attack_frames = spritesheet_frames(yellow, 80, 80, 14, 36)
pink_attack_frames = spritesheet_frames(pink, 80, 80, 14, 36)
purple_attack_frames = spritesheet_frames(purple, 80, 80, 14, 36)

# level 2 frames
orange_level2_frames = spritesheet_frames(orange_level2, 80, 80, 0, 13)
blue_level2_frames = spritesheet_frames(blue_level2,   80, 80, 0, 13)
cyan_level2_frames = spritesheet_frames(cyan_level2,   80, 80, 0, 13)
green_level2_frames = spritesheet_frames(green_level2,  80, 80, 0, 13)
grey_level2_frames = spritesheet_frames(grey_level2,   80, 80, 0, 13)
red_level2_frames = spritesheet_frames(red_level2,    80, 80, 0, 13)
yellow_level2_frames = spritesheet_frames(yellow_level2, 80, 80, 0, 13)
pink_level2_frames = spritesheet_frames(pink_level2,   80, 80, 0, 13)
purple_level2_frames = spritesheet_frames(purple_level2, 80, 80, 0, 13)

orange_level2_attack_frames = spritesheet_frames(orange_level2, 80, 80, 14, 36)
blue_level2_attack_frames = spritesheet_frames(blue_level2,   80, 80, 14, 36)
cyan_level2_attack_frames = spritesheet_frames(cyan_level2,   80, 80, 14, 36)
green_level2_attack_frames = spritesheet_frames(green_level2,  80, 80, 14, 36)
grey_level2_attack_frames = spritesheet_frames(grey_level2,   80, 80, 14, 36)
red_level2_attack_frames = spritesheet_frames(red_level2,    80, 80, 14, 36)
yellow_level2_attack_frames = spritesheet_frames(yellow_level2, 80, 80, 14, 36)
pink_level2_attack_frames = spritesheet_frames(pink_level2,   80, 80, 14, 36)
purple_level2_attack_frames = spritesheet_frames(purple_level2, 80, 80, 14, 36)

# level 3 frames
orange_level3_frames = spritesheet_frames(orange_level3, 80, 80, 0, 13)
blue_level3_frames = spritesheet_frames(blue_level3,   80, 80, 0, 13)
cyan_level3_frames = spritesheet_frames(cyan_level3,   80, 80, 0, 13)
green_level3_frames = spritesheet_frames(green_level3,  80, 80, 0, 13)
grey_level3_frames = spritesheet_frames(grey_level3,   80, 80, 0, 13)
red_level3_frames = spritesheet_frames(red_level3,    80, 80, 0, 13)
yellow_level3_frames = spritesheet_frames(yellow_level3, 80, 80, 0, 13)
pink_level3_frames = spritesheet_frames(pink_level3,   80, 80, 0, 13)
purple_level3_frames = spritesheet_frames(purple_level3, 80, 80, 0, 13)

orange_level3_attack_frames = spritesheet_frames(orange_level3, 80, 80, 14, 36)
blue_level3_attack_frames = spritesheet_frames(blue_level3,   80, 80, 14, 36)
cyan_level3_attack_frames = spritesheet_frames(cyan_level3,   80, 80, 14, 36)
green_level3_attack_frames = spritesheet_frames(green_level3,  80, 80, 14, 36)
grey_level3_attack_frames = spritesheet_frames(grey_level3,   80, 80, 14, 36)
red_level3_attack_frames = spritesheet_frames(red_level3,    80, 80, 14, 36)
yellow_level3_attack_frames = spritesheet_frames(yellow_level3, 80, 80, 14, 36)
pink_level3_attack_frames = spritesheet_frames(pink_level3,   80, 80, 14, 36)
purple_level3_attack_frames = spritesheet_frames(purple_level3, 80, 80, 14, 36)

#make it larger
#cannot use a for loop since every robot in every level is slightly different
scaled_orange_frames = [pygame.transform.scale(frame, (190, 190)) for frame in orange_frames]
orange_frames = scaled_orange_frames
scaled_blue_frames = [pygame.transform.scale(frame, (250, 230)) for frame in blue_frames]
blue_frames = scaled_blue_frames
scaled_cyan_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_frames]
cyan_frames = scaled_cyan_frames
scaled_green_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_frames]
green_frames = scaled_green_frames
scaled_grey_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_frames]
grey_frames = scaled_grey_frames
scaled_red_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_frames]
red_frames = scaled_red_frames
scaled_yellow_frames = [pygame.transform.scale(frame, (200, 220)) for frame in yellow_frames]
yellow_frames = scaled_yellow_frames
scaled_pink_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_frames]
pink_frames = scaled_pink_frames
scaled_purple_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_frames]
purple_frames = scaled_purple_frames
#attack animations
scaled_orange_attack_frames = [pygame.transform.scale(frame, (190, 190)) for frame in orange_attack_frames]
orange_attack_frames = scaled_orange_attack_frames
scaled_blue_attack_frames = [pygame.transform.scale(frame, (250, 230)) for frame in blue_attack_frames]
blue_attack_frames = scaled_blue_attack_frames
scaled_cyan_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_attack_frames]
cyan_attack_frames = scaled_cyan_attack_frames
scaled_green_attack_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_attack_frames]
green_attack_frames = scaled_green_attack_frames
scaled_grey_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_attack_frames]
grey_attack_frames = scaled_grey_attack_frames
scaled_red_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_attack_frames]
red_attack_frames = scaled_red_attack_frames
scaled_yellow_attack_frames = [pygame.transform.scale(frame, (200, 220)) for frame in yellow_attack_frames]
yellow_attack_frames = scaled_yellow_attack_frames
scaled_pink_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_attack_frames]
pink_attack_frames = scaled_pink_attack_frames
scaled_purple_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_attack_frames]
purple_attack_frames = scaled_purple_attack_frames
#level2
scaled_orange_level2_frames = [pygame.transform.scale(frame, (200, 200)) for frame in orange_level2_frames]
orange_level2_frames = scaled_orange_level2_frames
scaled_blue_level2_frames = [pygame.transform.scale(frame, (230, 210)) for frame in blue_level2_frames]
blue_level2_frames = scaled_blue_level2_frames
scaled_cyan_level2_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_level2_frames]
cyan_level2_frames = scaled_cyan_level2_frames
scaled_green_level2_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_level2_frames]
green_level2_frames = scaled_green_level2_frames
scaled_grey_level2_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_level2_frames]
grey_level2_frames = scaled_grey_level2_frames
scaled_red_level2_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_level2_frames]
red_level2_frames = scaled_red_level2_frames
scaled_yellow_level2_frames = [pygame.transform.scale(frame, (220, 235)) for frame in yellow_level2_frames]
yellow_level2_frames = scaled_yellow_level2_frames
scaled_pink_level2_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_level2_frames]
pink_level2_frames = scaled_pink_level2_frames
scaled_purple_level2_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_level2_frames]
purple_level2_frames = scaled_purple_level2_frames

# level 2 attack frames
scaled_orange_level2_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in orange_level2_attack_frames]
orange_level2_attack_frames = scaled_orange_level2_attack_frames
scaled_blue_level2_attack_frames = [pygame.transform.scale(frame, (230, 210)) for frame in blue_level2_attack_frames]
blue_level2_attack_frames = scaled_blue_level2_attack_frames
scaled_cyan_level2_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_level2_attack_frames]
cyan_level2_attack_frames = scaled_cyan_level2_attack_frames
scaled_green_level2_attack_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_level2_attack_frames]
green_level2_attack_frames = scaled_green_level2_attack_frames
scaled_grey_level2_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_level2_attack_frames]
grey_level2_attack_frames = scaled_grey_level2_attack_frames
scaled_red_level2_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_level2_attack_frames]
red_level2_attack_frames = scaled_red_level2_attack_frames
scaled_yellow_level2_attack_frames = [pygame.transform.scale(frame, (220, 235)) for frame in yellow_level2_attack_frames]
yellow_level2_attack_frames = scaled_yellow_level2_attack_frames
scaled_pink_level2_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_level2_attack_frames]
pink_level2_attack_frames = scaled_pink_level2_attack_frames
scaled_purple_level2_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_level2_attack_frames]
purple_level2_attack_frames = scaled_purple_level2_attack_frames

# level 3 idle frames
scaled_orange_level3_frames = [pygame.transform.scale(frame, (200, 200)) for frame in orange_level3_frames]
orange_level3_frames = scaled_orange_level3_frames
scaled_blue_level3_frames = [pygame.transform.scale(frame, (210, 200)) for frame in blue_level3_frames]
blue_level3_frames = scaled_blue_level3_frames
scaled_cyan_level3_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_level3_frames]
cyan_level3_frames = scaled_cyan_level3_frames
scaled_green_level3_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_level3_frames]
green_level3_frames = scaled_green_level3_frames
scaled_grey_level3_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_level3_frames]
grey_level3_frames = scaled_grey_level3_frames
scaled_red_level3_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_level3_frames]
red_level3_frames = scaled_red_level3_frames
scaled_yellow_level3_frames = [pygame.transform.scale(frame, (220, 235)) for frame in yellow_level3_frames]
yellow_level3_frames = scaled_yellow_level3_frames
scaled_pink_level3_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_level3_frames]
pink_level3_frames = scaled_pink_level3_frames
scaled_purple_level3_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_level3_frames]
purple_level3_frames = scaled_purple_level3_frames

# level 3 attack frames
scaled_orange_level3_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in orange_level3_attack_frames]
orange_level3_attack_frames = scaled_orange_level3_attack_frames
scaled_blue_level3_attack_frames = [pygame.transform.scale(frame, (210, 200)) for frame in blue_level3_attack_frames]
blue_level3_attack_frames = scaled_blue_level3_attack_frames
scaled_cyan_level3_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in cyan_level3_attack_frames]
cyan_level3_attack_frames = scaled_cyan_level3_attack_frames
scaled_green_level3_attack_frames = [pygame.transform.scale(frame, (230, 200)) for frame in green_level3_attack_frames]
green_level3_attack_frames = scaled_green_level3_attack_frames
scaled_grey_level3_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in grey_level3_attack_frames]
grey_level3_attack_frames = scaled_grey_level3_attack_frames
scaled_red_level3_attack_frames = [pygame.transform.scale(frame, (200, 200)) for frame in red_level3_attack_frames]
red_level3_attack_frames = scaled_red_level3_attack_frames
scaled_yellow_level3_attack_frames = [pygame.transform.scale(frame, (220, 235)) for frame in yellow_level3_attack_frames]
yellow_level3_attack_frames = scaled_yellow_level3_attack_frames
scaled_pink_level3_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in pink_level3_attack_frames]
pink_level3_attack_frames = scaled_pink_level3_attack_frames
scaled_purple_level3_attack_frames = [pygame.transform.scale(frame, (220, 200)) for frame in purple_level3_attack_frames]
purple_level3_attack_frames = scaled_purple_level3_attack_frames


# button positions
start_rect = start_button.get_rect(center=(screen.get_width() // 2, 320))
exit_rect = exit_button.get_rect(center=(screen.get_width() // 2, 460))
sound_menu_rect = sound_button_original.get_rect(center=(screen.get_width()//2 - 350, screen.get_height() - 100))
howtoplay_menu_rect = howtoplay_button_original.get_rect(center=(screen.get_width()//2, screen.get_height() - 100))
credits_button_rect = replay_button_original.get_rect(center=(screen.get_width()//2 + 350, screen.get_height() - 100))

forward_button_rect = forward_button_original.get_rect(center=(screen.get_width() - 50, 310))
backward_button_rect = backward_button_original.get_rect(center=(play_area_x_start + 10, 310))
button_y_pos = log_panel_rect.bottom + 70
sound_button_rect = sound_button_original.get_rect(center=(log_panel_rect.centerx - 80, button_y_pos))
replay_button_rect = replay_button_original.get_rect(center=(log_panel_rect.centerx, button_y_pos))
howtoplay_button_rect = howtoplay_button_original.get_rect(center=(log_panel_rect.centerx + 80, button_y_pos))
exit_anytime_rect = exit_button.get_rect(center=(log_panel_rect.centerx + 52, 700))


# GUI
stat_block_y_positions = [260, 455, 670] 
player_stat_block_x = 335  
enemy_stat_block_x = 725   

player_stat_positions = [(player_stat_block_x, y) for y in stat_block_y_positions]
enemy_stat_positions = [(enemy_stat_block_x, y) for y in stat_block_y_positions]


# FONT LOADING
title_font = pygame.font.Font('./nulshock.ttf', 80)
small_font = pygame.font.Font('./nulshock.ttf', 36)
button_font = pygame.font.Font('./nulshock.ttf', 24)
log_font = pygame.font.Font('./nulshock.ttf', 16)

# game log
game_log_lines = []
max_log_lines = 15
log_font = pygame.font.Font('./nulshock.ttf', 16)

#game log function
def add_log_message(message):
    words = message.split(' ')
    max_chars = 21
    current_line = ""
    wrapped_lines = []

    for word in words:
        if len(current_line + " " + word) > max_chars:
            wrapped_lines.append(current_line.strip())
            current_line = word
        else:
            if current_line == "":
                current_line = word
            else:
                current_line += " " + word
    wrapped_lines.append(current_line.strip())

    # reverse lines so newest is first, then add to log
    new_lines_block = list(reversed(wrapped_lines))
    global game_log_lines
    combined_log = new_lines_block + game_log_lines
    game_log_lines = combined_log[:max_log_lines]

#-------------------------------------ini settings for robots
last_update = pygame.time.get_ticks()
current_frame = 0
frame_duration = 200 
robot_frame_duration = 100
outline_current_frame = 0
outline_last_update = pygame.time.get_ticks()
outline_frame_duration = 100  

#robot class
class Robot:
    # position offsets for each level
    FIXEDPOS_LEVEL1 = {"purple": -39, "pink": -18, "grey": -13, "cyan": -9, "blue": -13, "red": 1, "yellow": -11, "green": -4}
    FIXEDPOS_LEVEL2 = {"purple": -7, "pink": -15, "grey": -10, "cyan": -9, "blue": 10, "red": 10, "yellow": -18, "green": -3}
    FIXEDPOS_LEVEL3 = {"purple": -13, "pink": -15, "grey": -10, "cyan": -9, "blue": -8, "red": 10, "yellow": 3, "green": -3}
    
    #robots initial stats
    def __init__(self, name, frames, centerx, centery):
        self.name = name
        self.frames = frames
        self.centerx = centerx
        self.centery = centery
        self.selected = False
        self.current_frame = 0
        self.original_idle_frames = frames[:]        # store permanent idle frames
        self.original_attack_frames = []  
        self.current_display_frames = self.original_idle_frames[:] 
        self.level_assets = {}
        self.level = 1
        
        # adjust center positions
        self.y_fixedpos = Robot.FIXEDPOS_LEVEL1.get(name, 0)

        # set stats by robot type
        fighter_names = ["orange", "red","green", "purple", "pink"]
        tank_names = ["cyan", "blue", "grey", "yellow"]

        if name in fighter_names:
            self.type = "Fighter"
            self.attack_point = random.randint(16, 20)
            self.defense_point = random.randint(2, 5)
        elif name in tank_names:
            self.type = "Tank"
            self.attack_point = random.randint(11, 14)
            self.defense_point = random.randint(7, 10)

        self.health_point = 100
        self.ini_attack_point = self.attack_point
        self.ini_defense_point = self.defense_point
        self.ini_health_point = self.health_point
        self.xp = 0
        #attack animations
        self.is_attacking = False
        
        self.show_levelup_icon = False
        self.levelup_icon_start_time = 0
        self.explosion_start_time = 0

    def get_current_image(self): 
        return self.current_display_frames[self.current_frame]

    #get the rect for drawing the robot
    def get_rect(self):
        return self.get_current_image().get_rect(center=(self.centerx, self.centery))
    
    #start the attack animation
    def attack(self, target=None):
        if not self.original_attack_frames:
            return
        self.is_attacking = True
        self.attack_start_time = pygame.time.get_ticks()
        self.current_display_frames = self.original_attack_frames[:]
        self.current_frame = 0
        self.last_update = pygame.time.get_ticks()

        
    def draw(self, screen):
        img = self.get_current_image()
        rect = self.get_rect()
        rect.y += getattr(self, "y_fixedpos", 0) #fixed positions
        screen.blit(img, rect)

    # update the animation frame for every condition
    def update(self, now, frame_duration):
        if not hasattr(self, "last_update"):
            self.last_update = now

        if not self.current_display_frames:
            return

        # check if attack animation is done
        if self.is_attacking and hasattr(self, "attack_start_time"):
            attack_duration = 800
            if now - self.attack_start_time >= attack_duration:
                self.is_attacking = False
                self.current_display_frames = self.original_idle_frames[:]
                self.current_frame = 0

        # update frame timing
        if now - self.last_update > frame_duration:
            self.last_update = now
            self.current_frame += 1

            # loop animation when it reaches the end
            if self.current_frame >= len(self.current_display_frames):
                self.current_frame = 0


    # move the robot to the target
    def move_toward_target(self, speed=5):
        if hasattr(self, "target_pos"):
            tx, ty = self.target_pos
            dx, dy = tx - self.centerx, ty - self.centery
            distance = (dx**2 + dy**2) ** 0.5
            if distance > speed:
                self.centerx += dx / distance * speed
                self.centery += dy / distance * speed
            else:
                self.centerx, self.centery = tx, ty
                del self.target_pos
    
    def level_up(self):
        
        if self.level < 3:
            self.xp -= 50
            self.level += 1
            self.show_levelup_icon = True
            self.levelup_icon_start_time = pygame.time.get_ticks()
            
            # update position offset for new level
            if self.level == 2:
                self.y_fixedpos = Robot.FIXEDPOS_LEVEL2.get(self.name, self.y_fixedpos)
            elif self.level == 3:
                self.y_fixedpos = Robot.FIXEDPOS_LEVEL3.get(self.name, self.y_fixedpos)    
            add_log_message(f"{self.name.capitalize()} leveled up to Level {self.level}!")
            
            # switch to new level animations
            idle_frames, attack_frames = self.level_assets[self.level]
            
            # flip frames if this is an enemy robot
            if hasattr(self, "_flipped") and self._flipped:
                idle_frames = [pygame.transform.flip(f, True, False) for f in idle_frames]
                attack_frames = [pygame.transform.flip(f, True, False) for f in attack_frames]

            self.original_idle_frames = idle_frames[:]
            self.original_attack_frames = attack_frames[:]
            self.current_display_frames = idle_frames[:]
            self.current_frame = 0
            
            # level up bonuses
            if self.type == 'Fighter' :
                self.attack_point += 5
                add_log_message(f"{self.name.capitalize()} +5 AP!")
            if self.type == 'Tank':
                self.health_point += 25
                add_log_message(f"{self.name.capitalize()} +25 HP!")

# create robot instances
robots = [
    Robot("orange", orange_frames, 0, 0), Robot("blue", blue_frames, 0, 0),
    Robot("cyan", cyan_frames, 0, 0), Robot("green", green_frames, 0, 0),
    Robot("grey", grey_frames, 0, 0), Robot("red", red_frames, 0, 0),
    Robot("yellow", yellow_frames, 0, 0),Robot("pink", pink_frames, 0, 0), 
    Robot("purple", purple_frames, 0, 0) 
]

#their attack frames
robots[0].original_attack_frames = orange_attack_frames
robots[1].original_attack_frames = blue_attack_frames
robots[2].original_attack_frames = cyan_attack_frames
robots[3].original_attack_frames = green_attack_frames
robots[4].original_attack_frames = grey_attack_frames
robots[5].original_attack_frames = red_attack_frames
robots[6].original_attack_frames = yellow_attack_frames
robots[7].original_attack_frames = pink_attack_frames
robots[8].original_attack_frames = purple_attack_frames
# Level 2 assignments
robots[0].level_assets[2] = (orange_level2_frames, orange_level2_attack_frames)
robots[1].level_assets[2] = (blue_level2_frames, blue_level2_attack_frames)
robots[2].level_assets[2] = (cyan_level2_frames, cyan_level2_attack_frames)
robots[3].level_assets[2] = (green_level2_frames, green_level2_attack_frames)
robots[4].level_assets[2] = (grey_level2_frames, grey_level2_attack_frames)
robots[5].level_assets[2] = (red_level2_frames, red_level2_attack_frames)
robots[6].level_assets[2] = (yellow_level2_frames, yellow_level2_attack_frames)
robots[7].level_assets[2] = (pink_level2_frames, pink_level2_attack_frames)
robots[8].level_assets[2] = (purple_level2_frames, purple_level2_attack_frames)
# Level 3 assignments
robots[0].level_assets[3] = (orange_level3_frames, orange_level3_attack_frames)
robots[1].level_assets[3] = (blue_level3_frames, blue_level3_attack_frames)
robots[2].level_assets[3] = (cyan_level3_frames, cyan_level3_attack_frames)
robots[3].level_assets[3] = (green_level3_frames, green_level3_attack_frames)
robots[4].level_assets[3] = (grey_level3_frames, grey_level3_attack_frames)
robots[5].level_assets[3] = (red_level3_frames, red_level3_attack_frames)
robots[6].level_assets[3] = (yellow_level3_frames, yellow_level3_attack_frames)
robots[7].level_assets[3] = (pink_level3_frames, pink_level3_attack_frames)
robots[8].level_assets[3] = (purple_level3_frames, purple_level3_attack_frames)

for robot in robots:
    robot.level_assets[1] = (robot.original_idle_frames[:], robot.original_attack_frames[:])

# Store original unflipped frames for restoration
original_robot_frames = {
    "orange": (orange_frames, orange_attack_frames),
    "blue": (blue_frames, blue_attack_frames),
    "cyan": (cyan_frames, cyan_attack_frames),
    "green": (green_frames, green_attack_frames),
    "grey": (grey_frames, grey_attack_frames),
    "red": (red_frames, red_attack_frames),
    "yellow": (yellow_frames, yellow_attack_frames),
    "pink": (pink_frames, pink_attack_frames),
    "purple": (purple_frames, purple_attack_frames),
}

attack_button_rect = attack_button_original.get_rect()
all_robot_options = [r for r in robots]
current_center_robot_index = 0
team_selection_done = False

#change color for attack effects
robot_tints = {
    "orange": (255, 160, 50),
    "blue": (80, 140, 255),
    "cyan": (80, 255, 255),
    "green": (100, 255, 100),
    "grey": (190, 190, 220),
    "red": (255, 60, 60),
    "yellow": (255, 230, 100),
    "pink": (255, 120, 200),
    "purple": (180, 80, 255),
}

#tint frames
def tint_effect(effect, tint_color):
    """Optimized tinting function using numpy vectorization"""
    # tint a single frame
    def _tint_image(img):
        # make copy to modify
        tinted = img.copy()
        
        #pixels3d and pixels_alpha for direct surface access
        arr = pygame.surfarray.pixels3d(tinted)
        alpha_arr = pygame.surfarray.pixels_alpha(tinted)
        
        #get tint color components
        r_tint, g_tint, b_tint = tint_color
        
        #create masks for valid pixels (non-transparent)
        valid_mask = alpha_arr > 0
        
        if not numpy.any(valid_mask):
            del arr, alpha_arr
            return tinted
        
        #extract RGB channels (numpy arrays from pixels3d)
        r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
        
        #calculate brightness for all pixels at once
        brightness = (r * 0.299 + g * 0.587 + b * 0.114) / 255.0
        
        #create masks for different color types
        is_blue_cyan = (b > r + 30) & (g > r + 20) & valid_mask
        is_red = (r > g + 50) & (r > b + 50) & valid_mask
        is_white = (brightness > 0.95) & valid_mask
        is_black = (brightness < 0.15) & valid_mask
        is_other = valid_mask & ~is_blue_cyan & ~is_red & ~is_white & ~is_black
        
        #process bluecyan pixels
        if numpy.any(is_blue_cyan):
            blue_strength = numpy.clip((b[is_blue_cyan] - r[is_blue_cyan]) / 255.0, 0, 1)
            tint_mix = blue_strength * 0.8
            white_mix = 1.0 - tint_mix
            
            new_r = (r_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            new_g = (g_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            new_b = (b_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            
            #preserve brightness
            orig_bright = brightness[is_blue_cyan]
            new_bright = (new_r * 0.299 + new_g * 0.587 + new_b * 0.114) / 255.0
            brightness_factor = numpy.where(new_bright > 0.01, orig_bright / new_bright, 1.0)
            arr[:, :, 0][is_blue_cyan] = numpy.clip(new_r * brightness_factor, 0, 255).astype(numpy.uint8)
            arr[:, :, 1][is_blue_cyan] = numpy.clip(new_g * brightness_factor, 0, 255).astype(numpy.uint8)
            arr[:, :, 2][is_blue_cyan] = numpy.clip(new_b * brightness_factor, 0, 255).astype(numpy.uint8)
        
        #process red pixels for laser
        if numpy.any(is_red):
            red_strength = numpy.clip((r[is_red] - numpy.maximum(g[is_red], b[is_red])) / 255.0, 0, 1)
            tint_mix = red_strength * 0.85
            white_mix = 1.0 - tint_mix
            
            new_r = (r_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            new_g = (g_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            new_b = (b_tint * tint_mix + 255 * white_mix).astype(numpy.uint8)
            
            #preserve brightness
            orig_bright = brightness[is_red]
            new_bright = (new_r * 0.299 + new_g * 0.587 + new_b * 0.114) / 255.0
            brightness_factor = numpy.where(new_bright > 0.01, orig_bright / new_bright, 1.0)
            arr[:, :, 0][is_red] = numpy.clip(new_r * brightness_factor, 0, 255).astype(numpy.uint8)
            arr[:, :, 1][is_red] = numpy.clip(new_g * brightness_factor, 0, 255).astype(numpy.uint8)
            arr[:, :, 2][is_red] = numpy.clip(new_b * brightness_factor, 0, 255).astype(numpy.uint8)
        
        # process other pixels
        if numpy.any(is_other):
            tint_strength = numpy.clip((1.0 - brightness[is_other]) * 0.6, 0.2, 0.7)
            arr[:, :, 0][is_other] = numpy.clip(r[is_other] * (1 - tint_strength) + r_tint * tint_strength, 0, 255).astype(numpy.uint8)
            arr[:, :, 1][is_other] = numpy.clip(g[is_other] * (1 - tint_strength) + g_tint * tint_strength, 0, 255).astype(numpy.uint8)
            arr[:, :, 2][is_other] = numpy.clip(b[is_other] * (1 - tint_strength) + b_tint * tint_strength, 0, 255).astype(numpy.uint8)
        
        # cleanup
        del arr, alpha_arr
        
        return tinted

    if isinstance(effect, list):
        return [_tint_image(frame) for frame in effect]
    else:
        return _tint_image(effect)


active_lasers = []
class LaserBeam:
    def __init__(self, frames, start_pos, end_pos, duration=500):
        self.frames = frames
        self.current_frame = 0
        self.start_time = pygame.time.get_ticks()
        self.duration = duration  # ms
        self.start_pos = start_pos  #attacker center
        self.end_pos = end_pos      #target center
        self.finished = False
        
        # calculate distance and angle
        dx = self.end_pos[0] - self.start_pos[0]
        dy = self.end_pos[1] - self.start_pos[1]
        self.distance = math.hypot(dx, dy)
        self.angle = math.degrees(math.atan2(dy, dx)) - 90  #cause image is vertical

    # update laser anime
    def update(self):
        now = pygame.time.get_ticks()
        progress = (now - self.start_time) / self.duration
        if progress >= 1.0:
            self.finished = True
        else:
            self.current_frame = int(progress * (len(self.frames) - 1))

    # draw laser
    def draw(self, screen):
        if self.finished:
            return
        frame = self.frames[self.current_frame]

        # scale beam to match distance
        frame_width = frame.get_width()
        frame_scaled = pygame.transform.scale(frame, (int(frame_width), int(self.distance)))
        
        # rotate beam to match angle
        frame_rotated = pygame.transform.rotate(frame_scaled, -self.angle)
        
        # calculate position offset after rotation
        angle_rad = math.radians(self.angle)
        offset_x = (self.distance / 2) * math.sin(angle_rad)
        offset_y = -(self.distance / 2) * math.cos(angle_rad)
        
        # position beam at start
        rect = frame_rotated.get_rect()
        rect.centerx = self.start_pos[0] - offset_x
        rect.centery = self.start_pos[1] - offset_y
        
        screen.blit(frame_rotated, rect)

    
active_attack_explosions = []
class Explosion:
    def __init__(self, x, y, frames, frame_duration=80):
        self.frames = frames
        self.x = x
        self.y = y
        self.start_time = pygame.time.get_ticks()
        self.frame_duration = frame_duration
        self.finished = False

    # draw the explosion
    def draw(self, screen):
        elapsed = pygame.time.get_ticks() - self.start_time
        frame_index = elapsed // self.frame_duration

        if frame_index >= len(self.frames):
            self.finished = True
            return

        frame = self.frames[int(frame_index)]
        rect = frame.get_rect(center=(self.x, self.y))
        screen.blit(frame, rect)
        
explosion_variants = {}
for name, color in robot_tints.items():
    explosion_variants[name] = tint_effect(explosion_frames, color)

# create tinted attack explosions
attack_explosion_variants = {}
for name, color in robot_tints.items():
    attack_explosion_variants[name] = tint_effect(attack_explosion_frames, color)

# pre-tint laser frames by color
laser_variants = {}
for name, color in robot_tints.items():
    laser_variants[name] = tint_effect(laser_frames, color)


# sounds
sound_muted = False
pygame.mixer.music.load("./Sounds/Parabola.mp3")
pygame.mixer.music.set_volume(0.5)  #set volume to 50%
pygame.mixer.music.play(-1)  #loop indefinitely
#Sound effects
click_sound = pygame.mixer.Sound("./Sounds/click_05.mp3")
attack_sound = pygame.mixer.Sound("./Sounds/shoot-medium_5.wav")
click_sound.set_volume(0.08)
attack_sound.set_volume(0.1)

# play sound if not muted
def play_sound_effect(sound):
    if sound and not sound_muted:
        sound.play()

# toggle sound on/off
def toggle_sound():
    global sound_muted
    sound_muted = not sound_muted
    if sound_muted:
        pygame.mixer.music.set_volume(0.0)  #mute BGM
        add_log_message("Sound muted.")
    else:
        pygame.mixer.music.set_volume(0.5)
        add_log_message("Sound unmuted.")

# draw mute indicator line
def draw_mute_indicator(screen, button_rect):
    if sound_muted:
        # draw diagonal line across button
        center_x, center_y = button_rect.center
        line_length = 40
        offset = line_length / 2
        start_pos = (center_x - offset, center_y + offset)
        end_pos = (center_x + offset, center_y - offset)
        pygame.draw.line(screen, (255, 255, 255), start_pos, end_pos, 6)

#--GUI--

def draw_game_log(screen):
    screen.blit(log_panel_img, log_panel_rect)
    # draw title
    title_font = pygame.font.Font('./nulshock.ttf', 24)
    title_text = title_font.render("GameLog", True, (200, 255, 255))
    title_rect = title_text.get_rect(centerx=log_panel_rect.centerx, top=log_panel_rect.top + 8)
    screen.blit(title_text, title_rect)
    start_y = log_panel_rect.top + 45
    start_x = log_panel_rect.left + 10
    line_height = 25
    y = start_y

    # display oldest messages at top
    for line in reversed(game_log_lines):
        log_text = log_font.render(line, True, (200, 255, 255))
        screen.blit(log_text, (start_x, y))
        y += line_height
        # stop if past visible area
        if y > log_panel_rect.bottom - 30:
            break

#UI buttons and hover effects
def draw_ui_buttons(screen):
    mouse_pos = pygame.mouse.get_pos()

    # Sound Button
    if sound_button_rect.collidepoint(mouse_pos):
        screen.blit(sound_button_hover, sound_button_rect)
    else:
        screen.blit(sound_button_original, sound_button_rect)
    # Draw mute indicator if muted
    draw_mute_indicator(screen, sound_button_rect)

    # Replay Button
    if replay_button_rect.collidepoint(mouse_pos):
        screen.blit(replay_button_hover, replay_button_rect)
    else:
        screen.blit(replay_button_original, replay_button_rect)

    # Info Button
    if howtoplay_button_rect.collidepoint(mouse_pos):
        screen.blit(howtoplay_button_hover, howtoplay_button_rect)
    else:
        screen.blit(howtoplay_button_original, howtoplay_button_rect)
        
    # Always show EXIT (bottom of right panel)
    if exit_anytime_rect.collidepoint(mouse_pos):
        screen.blit(exit_anytime_button_hover, exit_anytime_rect)
    else:
        screen.blit(exit_anytime_button, exit_anytime_rect)


def draw_howtoplay_popup(screen):
    global howtoplay_window_rect, howtoplay_close_button_rect
    howtoplay_window_img = pygame.transform.scale(attri_window_original, (500, 350))
    howtoplay_window_rect = howtoplay_window_img.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2))
    screen.blit(howtoplay_window_img, howtoplay_window_rect)

    #hwotoplay title
    title_font = pygame.font.Font('./nulshock.ttf', 36)
    title_surf = title_font.render("How To Play", True, (255, 255, 255))
    title_rect = title_surf.get_rect(centerx=howtoplay_window_rect.centerx, top=howtoplay_window_rect.top + 3)
    screen.blit(title_surf, title_rect)

    #howtoplay text
    body_font = pygame.font.Font('./nulshock.ttf', 20)
    help_text_lines = [
        
        "Select 3 robots to start.",
        "Rules: ",
        "Each attack grants 10 Exp, ",
        "+5 Exp when damage>=10.",
        "For every 50 Exp,",
        "Robots level up(Max level = 3),",
        "+5 AP for fighters, ",
        "+25 HP for tanks. ",        
    ]
    
    line_y = title_rect.bottom + 20
    left_padding = 25  #from the left edge of the window
    for line in help_text_lines:
        line_surf = body_font.render(line, True, (200, 255, 255))
        line_rect = line_surf.get_rect(left=howtoplay_window_rect.left + left_padding, top=line_y)
        screen.blit(line_surf, line_rect)
        line_y += 30


    #close button
    howtoplay_close_button_rect = close_button_original.get_rect(topright=(howtoplay_window_rect.right - 15, howtoplay_window_rect.top + 15))
    mouse_pos = pygame.mouse.get_pos()
    if howtoplay_close_button_rect.collidepoint(mouse_pos):
        screen.blit(close_button_hover, howtoplay_close_button_rect)
    else:
        screen.blit(close_button_original, howtoplay_close_button_rect)
        
def draw_credits_popup(screen):
    global credits_window_rect, credits_close_button_rect
    
    credits_img = pygame.transform.scale(attri_window_original, (500, 350))
    credits_window_rect = credits_img.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2))
    screen.blit(credits_img, credits_window_rect)

    title_font = pygame.font.Font('./nulshock.ttf', 36)
    title_surf = title_font.render("Credits", True, (255, 255, 255))
    title_rect = title_surf.get_rect(centerx=credits_window_rect.centerx, top=credits_window_rect.top + 3)
    screen.blit(title_surf, title_rect)

    body_font = pygame.font.Font('./nulshock.ttf', 19)
    credits_lines = [
        "Mech Assets: marinesosa",
        "GUI: Free Game Assets ",
        "Effects: oonquil,bdragon1727",
        "Sound: dos88, mattflat",
        "Background: vecteezy.com,",
        "deep-fold",
        "Font: Typodermic Fonts",
        "Special thanks: myAIfriends"
    ]
    line_y = title_rect.bottom + 25
    for line in credits_lines:
        s = body_font.render(line, True, (200, 255, 255))
        r = s.get_rect(centerx=credits_window_rect.centerx, top=line_y)
        screen.blit(s, r)
        line_y += 30

    credits_close_button_rect = close_button_original.get_rect(topright=(credits_window_rect.right - 15, credits_window_rect.top + 15))
    if credits_close_button_rect.collidepoint(pygame.mouse.get_pos()):
        screen.blit(close_button_hover, credits_close_button_rect)
    else:
        screen.blit(close_button_original, credits_close_button_rect)

#game functions
# get the rect for a robot +fixedpos
def get_robot_display_rect(robot):
    rect = robot.get_rect()
    rect.y += getattr(robot, "y_fixedpos", 0)
    return rect


#rect for attack button
def create_attack_button_rect(enemy_robot):
    rect = attack_button_original.get_rect()
    enemy_rect = get_robot_display_rect(enemy_robot)
    rect.center = (enemy_rect.centerx, enemy_rect.centery + 15)
    return rect

# find enemy robot at the given position
def find_enemy_at_pos(enemies, pos, include_button=False):
    for enemy in enemies:
        #skip dead enemies
        if getattr(enemy, "is_dead", False):
            continue
        enemy_rect = get_robot_display_rect(enemy)
        if enemy_rect.collidepoint(pos):
            return enemy
        if include_button:
            button_rect = create_attack_button_rect(enemy)
            if button_rect.collidepoint(pos):
                return enemy
    return None
        
def robot_selection(screen, robot, font):
    attri_window_rect = attri_window_original.get_rect(center=(play_area_center_x, 445))
    screen.blit(attri_window_original, attri_window_rect)
    name_font = pygame.font.Font('./nulshock.ttf', 28)
    type_font = pygame.font.Font('./nulshock.ttf', 22)
    stat_font = pygame.font.Font('./nulshock.ttf', 20)
    attack_icon_selection = pygame.transform.scale(attack_icon , (33, 33))
    defense_icon_selection = pygame.transform.scale(defense_icon , (33, 33))
    health_icon_selection = pygame.transform.scale(health_icon , (33, 33))
    lines = [
        (name_font, robot.name.capitalize(), None),
        (type_font, f"Type: {'Fighter' if robot.name in ['orange','red','green','pink','purple'] else 'Tank'}", None),
        (stat_font, f"Attack Points: {robot.attack_point}", attack_icon_selection ),
        (stat_font, f"Defense Points: {robot.defense_point}", defense_icon_selection ),
        (stat_font, f"Health Points: {robot.health_point}", health_icon_selection )
    ]
    text_y = attri_window_rect.top + 13
    for idx, (font, text, icon) in enumerate(lines):
        text_surface = font.render(text, True, (255, 255, 255))
        if idx < 2:
           text_rect = text_surface.get_rect(center=(attri_window_rect.centerx, text_y))
           screen.blit(text_surface, text_rect)
        else:
            icon_x = attri_window_rect.left + 40
            text_x = icon_x + 35
            icon_y = text_y + text_surface.get_height() // 2
            if icon:
                icon_rect = icon.get_rect(center=(icon_x, icon_y))
                screen.blit(icon, icon_rect)
            screen.blit(text_surface, (text_x, text_y))
        text_y += text_surface.get_height() + 10
    select_button_rect = select_button_original.get_rect(center=(attri_window_rect.centerx, attri_window_rect.bottom + 35))
    mouse_pos = pygame.mouse.get_pos()
    center_robot = all_robot_options[current_center_robot_index]
    is_dead = getattr(center_robot, "is_dead", False)
    
    if not is_dead: #why do we have this if statement?
        if select_button_rect.collidepoint(mouse_pos):
            screen.blit(select_button_hover, select_button_rect)
        else:
            screen.blit(select_button_original, select_button_rect)
        if mouse_clicked and select_button_rect.collidepoint(mouse_pos):
            play_sound_effect(click_sound)
            if center_robot not in player_team and len(player_team) < 3:
                player_team.append(center_robot)
                add_log_message(f"{center_robot.name.capitalize()} added to team!")
            elif center_robot in player_team:
                add_log_message(f"{center_robot.name.capitalize()} is already in your team!")
    
    if not is_dead:
        select_font = pygame.font.Font('./nulshock.ttf', 24)
        select_text = select_font.render("SELECT", True, (255, 255, 255))
        select_text_rect = select_text.get_rect(center=(select_button_rect.centerx, select_button_rect.centery - 4))
        screen.blit(select_text, select_text_rect)

#make image darker
def make_darker(image, factor=0.6):
    darker = image.copy(); arr = pygame.surfarray.pixels3d(darker)
    arr[:] = (arr * factor).clip(0, 255); del arr; return darker

#robot selection carousel
def draw_carousel():
    center = all_robot_options[current_center_robot_index]

    #positions
    right1 = all_robot_options[(current_center_robot_index + 1) % len(all_robot_options)]
    right2 = all_robot_options[(current_center_robot_index + 2) % len(all_robot_options)]
    left1  = all_robot_options[(current_center_robot_index - 1) % len(all_robot_options)]
    left2  = all_robot_options[(current_center_robot_index - 2) % len(all_robot_options)]

    CAROUSEL_Y_POS = 260

    # right 2
    scaled = [pygame.transform.scale(f, (int(f.get_width()*0.85), int(f.get_height()*0.7))) for f in right2.original_idle_frames]
    right2.current_display_frames = [make_darker(f) for f in scaled]
    right2.centerx, right2.centery = play_area_center_x + 300, CAROUSEL_Y_POS
    right2.draw(screen)

    # right 1
    scaled = [pygame.transform.scale(f, (int(f.get_width()*0.93), int(f.get_height()*0.85))) for f in right1.original_idle_frames]
    right1.current_display_frames = [make_darker(f) for f in scaled]
    right1.centerx, right1.centery = play_area_center_x + 160, CAROUSEL_Y_POS
    right1.draw(screen)

    # center
    scaled = [pygame.transform.scale(f, (int(f.get_width()*1.15), int(f.get_height()*1.15))) for f in center.original_idle_frames]
    center.current_display_frames = scaled
    center.centerx, center.centery = play_area_center_x, CAROUSEL_Y_POS
    center.draw(screen)

    # left 1
    scaled = [pygame.transform.scale(f, (int(f.get_width()*0.93), int(f.get_height()*0.85))) for f in left1.original_idle_frames]
    left1.current_display_frames = [make_darker(f) for f in scaled]
    left1.centerx, left1.centery = play_area_center_x - 160, CAROUSEL_Y_POS
    left1.draw(screen)

    # left 2
    scaled = [pygame.transform.scale(f, (int(f.get_width()*0.85), int(f.get_height()*0.7))) for f in left2.original_idle_frames]
    left2.current_display_frames = [make_darker(f) for f in scaled]
    left2.centerx, left2.centery = play_area_center_x - 300, CAROUSEL_Y_POS
    left2.draw(screen)

# draw robot stats in battle
def draw_robot_stats_battle(screen, robot, index, is_player):
    stat_font = pygame.font.Font('./nulshock.ttf', 20)
    
    # get position for this robot
    if is_player:
        base_x, base_y = player_stat_positions[index]
    else:
        base_x, base_y = enemy_stat_positions[index]

    # setup icons and stats
    attack_icon_battle = pygame.transform.scale(attack_icon, (30, 30))
    defense_icon_battle = pygame.transform.scale(defense_icon, (30, 30))
    health_icon_battle = pygame.transform.scale(health_icon, (30, 30))
    # pick xp icon by level
    if robot.level == 2:
        xp_icon_to_use = xp_icon_level2
    elif robot.level == 3:
        xp_icon_to_use = xp_icon_level3
    else:
        xp_icon_to_use = xp_icon
    xp_icon_battle = pygame.transform.scale(xp_icon_to_use, (35, 35))

    stats = [
        (attack_icon_battle, str(robot.attack_point)),
        (defense_icon_battle, str(robot.defense_point)),
        (health_icon_battle, str(robot.health_point)),
        (xp_icon_battle, f"{robot.xp}")
    ]
    
    # draw stats with spacing
    spacings = [59, 60, 79] 
    current_x = base_x

    for i, (icon, text) in enumerate(stats):
        screen.blit(icon, (current_x, base_y))
        outline_font = pygame.font.Font('./nulshock.ttf', 22)
        stat_outline = outline_font.render(text, True, (0, 0, 0))
        stat_surface = stat_font.render(text, True, (255, 255, 255))
        screen.blit(stat_outline, (current_x + icon.get_width() + 5, base_y + 3))
        screen.blit(stat_surface, (current_x + icon.get_width() + 5, base_y + 3))
        if i < len(spacings):
            current_x += spacings[i]
            
#main game logics
def perform_attack(attacker, target):
    # create laser beam effect
    color_key = getattr(attacker, "name", "blue").lower()
    tinted_laser_frames = laser_variants.get(color_key, laser_frames)
    beam = LaserBeam(
        tinted_laser_frames, 
        (attacker.centerx, attacker.centery),
        (target.centerx, target.centery),
        duration=800
    )
    active_lasers.append(beam)
    
    # create explosion on target
    tinted_attack_explosion = attack_explosion_variants.get(color_key, attack_explosion_frames)
    attack_explosion = Explosion(
        target.centerx,
        target.centery,
        tinted_attack_explosion,
        frame_duration=80
    )
    active_attack_explosions.append(attack_explosion)
    
    # Play attack sound effect
    play_sound_effect(attack_sound)

    # calculate damage
    damage = attacker.attack_point - target.defense_point + random.randint(-1, 3)
    damage = max(0, damage) #prevent minus numbers
    target.health_point -= damage
    target.health_point = max(0, target.health_point)

    # give exp
    attacker.xp += 10
    if damage > 10:
        target.xp += 5
    # death check
    died = False
    if target.health_point <= 0:
        died = True
        attacker.xp += 5
        target.is_dead = True
        add_log_message(f"{target.name.capitalize()} has been destroyed.")
        #find color
        target.explosion_frames = explosion_variants.get(color_key, explosion_frames)
        target.explosion_frame_index = 0
        target.explosion_start_time = pygame.time.get_ticks()
    # check for level ups
    if attacker.xp >= 50:
        attacker.level_up()
    if target.xp >= 50:
        target.level_up()
 
    return damage, died

#for return button
def reset_to_menu():
    global player_team, enemy_team, selected_player_robot, team_selection_done, game_state, current_center_robot_index
    global awaiting_target, turn, last_attacker, last_defender, last_attack_time
    player_team = []
    enemy_team = []
    selected_player_robot = None
    team_selection_done = False
    current_center_robot_index = 0
    game_state = "menu"
    awaiting_target = False
    turn = "player"
    last_attacker = None
    last_defender = None
    last_attack_time = 0
    

#for return button
def reset_to_selection():
    global player_team, enemy_team, selected_player_robot, team_selection_done, game_state, current_center_robot_index
    global awaiting_target, turn, last_attacker, last_defender, last_attack_time
    add_log_message("Returned to Selection Phase.")
    player_team = []
    enemy_team = []
    selected_player_robot = None
    team_selection_done = False
    current_center_robot_index = 0
    awaiting_target = False
    turn = "player"
    last_attacker = None
    last_defender = None
    last_attack_time = 0   
    # reset robots to default
    for r in all_robot_options:
        if hasattr(r, 'is_dead'):
            r.is_dead = False
        
        # restore original frames
        if r.name in original_robot_frames:
            original_idle, original_attack = original_robot_frames[r.name]
            r.original_idle_frames = original_idle[:]
            r.original_attack_frames = original_attack[:]
            r.current_display_frames = original_idle[:]
            r.current_frame = 0
        
        # reset flip
        if hasattr(r, '_flipped'):
            r._flipped = False
        
        # reset position offset
        r.y_fixedpos = Robot.FIXEDPOS_LEVEL1.get(r.name, 0)
        
        # restore level 1 assets
        r.level_assets[1] = (r.original_idle_frames[:], r.original_attack_frames[:])

    game_state = "robot_selection_carousel"


#------------------------------ main game loop
game_state = "menu"
show_howtoplay_popup = False
show_credits_popup = False
player_team = []
enemy_team = []
team_selection_done = False
turn = "player"
last_attacker = None
last_defender = None
last_attack_time = 0
awaiting_target = False


selected_player_robot = None
hovered_enemy_robot = None
battle_result = None

add_log_message("Welcome to ROBOTS WAR.")
running = True

while running:
    mouse_clicked = False
    mouse_pos = pygame.mouse.get_pos()

    now = pygame.time.get_ticks()
    if now - last_update > frame_duration:
        last_update = now
        current_frame = (current_frame + 1) % len(planet_frames)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_clicked = True

    # handle mouse clicks
    if mouse_clicked:
        # close popups first
        if show_howtoplay_popup:
            if howtoplay_close_button_rect and howtoplay_close_button_rect.collidepoint(mouse_pos):
                play_sound_effect(click_sound)
                show_howtoplay_popup = False
        if show_credits_popup:
            if credits_close_button_rect and credits_close_button_rect.collidepoint(mouse_pos):
                play_sound_effect(click_sound)
                show_credits_popup = False
        
        # handle other buttons
        clicked_popup_close = (show_howtoplay_popup and howtoplay_close_button_rect and howtoplay_close_button_rect.collidepoint(mouse_pos)) or \
                              (show_credits_popup and credits_close_button_rect and credits_close_button_rect.collidepoint(mouse_pos))
        
        if not clicked_popup_close:
            if howtoplay_button_rect.collidepoint(mouse_pos) and game_state != 'menu':
                play_sound_effect(click_sound)
                show_howtoplay_popup = True
            elif exit_anytime_rect.collidepoint(mouse_pos) and game_state != 'menu':
                play_sound_effect(click_sound)
                running = False
            elif sound_button_rect.collidepoint(mouse_pos) and game_state != 'menu':
                play_sound_effect(click_sound)
                toggle_sound()
            elif replay_button_rect.collidepoint(mouse_pos):
                play_sound_effect(click_sound)
                if game_state in ["battle_interface", "transition", "battle_result"]:
                    # Reset all robots' levels and stats
                    for r in all_robot_options:
                        r.level = 1
                        r.xp = 0
                        r.health_point = r.ini_health_point
                        r.attack_point = r.ini_attack_point
                        r.defense_point = r.ini_defense_point
                        r.original_idle_frames, r.original_attack_frames = r.level_assets[1]
                        r.current_display_frames = r.original_idle_frames[:]
                        r.current_frame = 0
                    add_log_message("Game reset.")
                    reset_to_selection()
                elif game_state == "robot_selection_carousel":
                    reset_to_menu()
            
            # menu buttons
            if game_state == "menu":
                if start_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    game_state = "robot_selection_carousel"
                    add_log_message("Entering selection phase...")
                    add_log_message("Please select 3 robots for your team.")
                elif sound_menu_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    toggle_sound()
                elif howtoplay_menu_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    show_howtoplay_popup = True
                elif credits_button_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    show_credits_popup = True
                elif exit_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    running = False
                    

            elif game_state == "robot_selection_carousel":
                if backward_button_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    current_center_robot_index = (current_center_robot_index - 1 + len(all_robot_options)) % len(all_robot_options)
                elif forward_button_rect.collidepoint(mouse_pos):
                    play_sound_effect(click_sound)
                    current_center_robot_index = (current_center_robot_index + 1) % len(all_robot_options)

            # battle click handling
            elif game_state == "battle_interface":
                clicked_on_something = False

                include_button_area = bool(selected_player_robot and awaiting_target and turn == "player")
                hovered_enemy_for_click = find_enemy_at_pos(enemy_team, mouse_pos, include_button=include_button_area)

                for robot in player_team:
                    #skip dead robots
                    if getattr(robot, "is_dead", False):
                        continue
                    robot_rect = get_robot_display_rect(robot)
                    if robot_rect.collidepoint(mouse_pos):
                        play_sound_effect(click_sound)
                        selected_player_robot = robot
                        awaiting_target = True
                        add_log_message(f"{robot.name.capitalize()} selected.")
                        clicked_on_something = True
                        break
                
                # prevent multiple clicks
                if (not clicked_on_something and turn == "player" and selected_player_robot 
                        and awaiting_target and hovered_enemy_for_click):
                    attack_rect = create_attack_button_rect(hovered_enemy_for_click)
                    enemy_rect = get_robot_display_rect(hovered_enemy_for_click)
                    if enemy_rect.collidepoint(mouse_pos) or attack_rect.collidepoint(mouse_pos):
                        play_sound_effect(click_sound)
                        attacker = selected_player_robot
                        target = hovered_enemy_for_click
                        attacker_name = attacker.name.capitalize()
                        target_name = target.name.capitalize()

                        attacker.attack(target=target)
                        damage, died = perform_attack(attacker, target)
                        add_log_message(f"{attacker_name} attacked {target_name} for {damage} damage!")

                        awaiting_target = False
                        selected_player_robot = None
                        clicked_on_something = True
                        last_attack_time = pygame.time.get_ticks()

                        if died:
                            add_log_message(f"{target_name} has been destroyed!")
                            last_attacker = None
                            last_defender = None
                            turn = "player"
                            # check if all enemies dead
                            if all(getattr(e, "is_dead", False) for e in enemy_team):
                                game_state = "battle_result"
                                battle_result = "win"
                        else:
                            last_attacker = attacker
                            last_defender = target
                            turn = "enemy"

                if not clicked_on_something and hovered_enemy_for_click:
                    clicked_on_something = True

                if not clicked_on_something:
                    selected_player_robot = None
                    awaiting_target = False


    # update game state
    # update robot animations
    for r in all_robot_options:
        r.update(now, robot_frame_duration)
    
    if not show_howtoplay_popup and not show_credits_popup:

        if game_state == "robot_selection_carousel":
            if len(player_team) == 3 and not team_selection_done:
                team_selection_done = True
                add_log_message("Team formed, ready to fight!")
                remaining_robots = [r for r in all_robot_options if r not in player_team]
                enemy_team = random.sample(remaining_robots, 3)
                
                # setup battle positions
                battle_y_positions = [180, 375, 585]
                player_x = play_area_x_start + 100
                enemy_x = screen.get_width() - 120
                left_targets = [(player_x, y) for y in battle_y_positions]
                right_targets = [(enemy_x, y) for y in battle_y_positions]
                offscreen_target = (play_area_center_x, 900)

                for i, r in enumerate(player_team): r.target_pos = left_targets[i]
                for i, r in enumerate(enemy_team):
                    r.target_pos = right_targets[i]
                    if not hasattr(r, '_flipped') or not r._flipped:
                        # flip enemy frames to face left
                        r.original_idle_frames = [pygame.transform.flip(frame, True, False) for frame in r.original_idle_frames]
                        r.current_display_frames = [pygame.transform.flip(frame, True, False) for frame in r.current_display_frames]
                        r.original_attack_frames = [pygame.transform.flip(frame, True, False) for frame in r.original_attack_frames]
                        r._flipped = True
                        
                # assign battle slots
                for i, r in enumerate(player_team):
                    r.battle_slot = i

                for i, r in enumerate(enemy_team):
                    r.battle_slot = i
                    
                for r in all_robot_options:
                    if r not in player_team and r not in enemy_team:
                        r.target_pos = offscreen_target
                game_state = "transition"
                # reset robot sizes
                for r in all_robot_options:
                    r.current_display_frames = r.original_idle_frames[:]
                    r.current_frame = 0

        elif game_state == "transition":
            for r in all_robot_options: 
                r.move_toward_target(speed=4)
            if all(not hasattr(r, "target_pos") for r in all_robot_options):
                game_state = "battle_interface"
                awaiting_target = False
                selected_player_robot = None
                turn = "player"
                last_attacker = None
                last_defender = None
                last_attack_time = pygame.time.get_ticks()

        elif game_state == "battle_interface":
            hovered_enemy_robot = None
            if turn == "player" and selected_player_robot and awaiting_target:
                hovered_enemy_robot = find_enemy_at_pos(enemy_team, mouse_pos, include_button=True)

            if turn == "enemy":
                current_time = pygame.time.get_ticks()
                if current_time - last_attack_time > 1000:
                    if last_defender in enemy_team and last_attacker in player_team:
                        enemy_attacker = last_defender
                        player_target = last_attacker

                        enemy_attacker.attack(target=player_target)
                        damage, died = perform_attack(enemy_attacker, player_target)
                        add_log_message(f"{enemy_attacker.name.capitalize()} counter-attacked {player_target.name.capitalize()} for {damage} damage!")

                        if died:
                            add_log_message(f"{player_target.name.capitalize()} has been destroyed!")
                            # check if all player robots are dead
                            if all(getattr(r, "is_dead", False) for r in player_team):
                                game_state = "battle_result"
                                battle_result = "lose"

                        turn = "player"
                        last_attacker = None
                        last_defender = None
                        awaiting_target = False
                        selected_player_robot = None
                        last_attack_time = current_time
                    else:
                        turn = "player"
                        last_attacker = None
                        last_defender = None
                        awaiting_target = False
                        selected_player_robot = None

    # draw everything
    background_scaled = pygame.transform.scale(background, (1000, 750))
    screen.blit(background_scaled, (0, 0))
    moon_surface_scaled = pygame.transform.scale(moon_surface, (1000, 900))
    screen.blit(moon_surface_scaled, (0, -100))
    current_planet = planet_frames[current_frame]
    screen.blit(current_planet, (screen.get_width() - 150, 50))

    if game_state == "menu":
        title = title_font.render("ROBOTS WAR", True, (255, 255, 255))
        title_rect = title.get_rect(center=(screen.get_width() // 2, 180))
        screen.blit(title, title_rect)
        if start_rect.collidepoint(mouse_pos): 
            screen.blit(start_button_hover, start_rect)
        else: screen.blit(start_button, start_rect)
        if sound_menu_rect.collidepoint(mouse_pos):
            screen.blit(sound_button_hover, sound_menu_rect)
        else:
            screen.blit(sound_button_original, sound_menu_rect)
        draw_mute_indicator(screen, sound_menu_rect)
        if howtoplay_menu_rect.collidepoint(mouse_pos):
            screen.blit(howtoplay_button_hover, howtoplay_menu_rect)
        else:
            screen.blit(howtoplay_button_original, howtoplay_menu_rect)
        if credits_button_rect.collidepoint(mouse_pos):
            screen.blit(credits_button_hover, credits_button_rect)
        else:
            screen.blit(credits_button_original, credits_button_rect)
        if exit_rect.collidepoint(mouse_pos):
            screen.blit(exit_button_hover, exit_rect)
        else:
            screen.blit(exit_button, exit_rect)


    elif game_state == "robot_selection_carousel":
        draw_carousel()

        center_robot = all_robot_options[current_center_robot_index]
        robot_selection(screen, center_robot, small_font)

        #hover effects for buttons
        if backward_button_rect.collidepoint(mouse_pos):
            screen.blit(backward_button_hover_img, backward_button_rect)
        else:
            screen.blit(backward_button_original, backward_button_rect)
            
        if forward_button_rect.collidepoint(mouse_pos):
            screen.blit(forward_button_hover_img, forward_button_rect)
        else:
            screen.blit(forward_button_original, forward_button_rect)
            
        
    elif game_state in ["transition", "battle_interface", "battle_result"]:
        for r in player_team:
            if not getattr(r, "is_dead", False):
                r.draw(screen)
                if game_state == "battle_interface":
                    draw_robot_stats_battle(screen, r, r.battle_slot, True)
                # draw level up icon
                if getattr(r, "show_levelup_icon", False):
                    elapsed = pygame.time.get_ticks() - r.levelup_icon_start_time
                    if elapsed < 1000:  #1 second
                        y_offset = int(elapsed / 22)  # <-- gentle float-up 
                        icon_rect = levelup_icon_original.get_rect(center=(r.centerx, r.centery +23 - y_offset))
                        screen.blit(levelup_icon_original, icon_rect)
                    else:
                        r.show_levelup_icon = False
                        
        for r in enemy_team:
            if not getattr(r, "is_dead", False):
                r.draw(screen)
                if game_state == "battle_interface":
                    draw_robot_stats_battle(screen, r, r.battle_slot, False)
                # draw level up icon
                if getattr(r, "show_levelup_icon", False):
                    elapsed = pygame.time.get_ticks() - r.levelup_icon_start_time
                    if elapsed < 1000:  # 1 second
                        y_offset = int(elapsed / 22)  #gentle float-up 
                        icon_rect = levelup_icon_original.get_rect(center=(r.centerx, r.centery +23 - y_offset))
                        screen.blit(levelup_icon_original, icon_rect)
                    else:
                        r.show_levelup_icon = False
        
        # draw explosions first
        for explosion in active_attack_explosions[:]:
            explosion.draw(screen)
            if explosion.finished:
                active_attack_explosions.remove(explosion)
        
        # draw laser beams on top
        for beam in active_lasers[:]:
            beam.update()
            beam.draw(screen)
            if beam.finished:
                active_lasers.remove(beam)
                        
                        
        # draw death explosions
        for r in player_team + enemy_team:
            if getattr(r, "is_dead", False):
                if hasattr(r, "explosion_frames") and r.explosion_frame_index < len(r.explosion_frames):
                    frame = r.explosion_frames[r.explosion_frame_index]
                    rect = frame.get_rect(center=(r.centerx, r.centery))
                    screen.blit(frame, rect)

                    # update explosion animation
                    if pygame.time.get_ticks() - r.explosion_start_time > 60:
                        r.explosion_frame_index += 1
                        r.explosion_start_time = pygame.time.get_ticks()


        # draw battle UI
        if game_state == "battle_interface":
            # update selection outline
            now = pygame.time.get_ticks()
            if now - outline_last_update > outline_frame_duration:
                outline_last_update = now
                outline_current_frame = (outline_current_frame + 1) % len(outline_frames)
            
            # draw hover outline on player robots
            for r in player_team:
                if getattr(r, "is_dead", False):
                    continue
                player_rect = get_robot_display_rect(r)
                if player_rect.collidepoint(mouse_pos) and r != selected_player_robot:
                    current_outline_frame = outline_frames[outline_current_frame]
                    scaled_outline = pygame.transform.scale(current_outline_frame, player_rect.size)
                    screen.blit(scaled_outline, player_rect.topleft)
                    break

            if turn == "player" and selected_player_robot and awaiting_target and hovered_enemy_robot:
                attack_button_rect = create_attack_button_rect(hovered_enemy_robot)
                button_image = attack_button_hover if attack_button_rect.collidepoint(mouse_pos) else attack_button_original
                screen.blit(button_image, attack_button_rect)
                attack_text = button_font.render("ATTACK", True, (255, 255, 255))
                attack_text_rect = attack_text.get_rect(center=(attack_button_rect.centerx, attack_button_rect.centery -4))
                screen.blit(attack_text, attack_text_rect)

    # draw battle result
    if game_state == "battle_result":
        # draw dark overlay
        overlay = pygame.Surface(screen.get_size())
        overlay.set_alpha(int(255 * 0.6))
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # draw win/lose image
        if battle_result == "win":
            result_img = you_win_original
        elif battle_result == "lose":
            result_img = you_lose_original
        else:
            result_img = None
        
        if result_img:
            result_rect = result_img.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
            screen.blit(result_img, result_rect)

    if game_state != "menu":
        draw_game_log(screen)
        draw_ui_buttons(screen)
        
    # draw popups
    if show_howtoplay_popup:
        draw_howtoplay_popup(screen)

    if show_credits_popup:
        draw_credits_popup(screen)

    pygame.display.flip()

pygame.quit()