import pygame
import math
import random
SCREEN_WIDTH = 800
SCREEN_height = 500
player_startingx = 370
player_startingy = 380
Enemy_startig_y_min = 50
Enemy_startig_y_max = 150
ENEMY_speed_x = 4
ENEMY_speed_y = 40
BULLET_speed_y = 10
Collison_distance = 27
pygame.init()
screen = pygame.diplay.set_mode ((SCREEN_WIDTH, SCREEN_height))
backgroung = pygame.image.load('')