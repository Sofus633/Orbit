import pygame
import random
import time
from constant import running, objects, screen, EARTH_MASS, SCREEN_SIZE
from planet import Planet, appgravforce
from vector import Vector2

def update():
    for obj in objects:
        if hasattr(obj, "update"):
            obj.update()
        if hasattr(obj, "handlecollide"):
            obj.handlecollide()
        appgravforce()

def display():  
    for obj in objects:
        if hasattr(obj, "display"):
            obj.display()

 


for i in range(20):
    """objects.append(
        Planet(
            size=5,
            velo=Vector2(
                random.randint(0, 1)/2,
                random.randint(0, 1)/2),
            pos=Vector2(
                random.randint(1, SCREEN_SIZE[0]),
                random.randint(1, SCREEN_SIZE[1])),
            mass = random.randint(1, int(EARTH_MASS/10)))
    )"""

    objects.append(
        Planet(
            size=5,
            velo=Vector2(
                random.randint(0, 1)/2,
                random.randint(0, 1)/2),
            pos=Vector2(
                random.randint(1, SCREEN_SIZE[0]),
                random.randint(1, SCREEN_SIZE[1])),
            mass = random.randint(1, int(EARTH_MASS * 10 ** -18)))
    )


#objects.append(Planet(velo=Vector2(0,1),pos=Vector2(SCREEN_SIZE[0]/2,SCREEN_SIZE[1]/2), mass = 5.9*10**4*50))
objects.append(Planet(size=15, velo=Vector2(0, 0),pos=Vector2(SCREEN_SIZE[0]/2,SCREEN_SIZE[1]/2), mass = EARTH_MASS * 10 ** -13))
#objects.append(Planet(velo=Vector2(.2,.2), pos=Vector2( 800, 250), mass=5.9*10**4*50))



while running:
    update()
    display()
    pygame.event.pump()
    pygame.display.flip()
    screen.fill((200,200,200))
