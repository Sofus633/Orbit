import pygame
from vector import Vector2

SCREEN_SIZE = [1200, 800]
screen = pygame.display.set_mode(SCREEN_SIZE)
g = Vector2(0, 9.81)
G = 6.67*10**-11
running = True
objects = []
