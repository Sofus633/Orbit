import pygame
from vector import Vector2

SCREEN_SIZE = [1200, 800]
BALL_RADIUS = 10
COLLITION_DISTANCE = BALL_RADIUS
screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption("Orbit")
g = Vector2(0, 9.81) 
EARTH_MASS = 5.9722 * 10 ** 24
G = 6.67*10**-11 # N*m**2*Kg-2
running = True
objects = []
