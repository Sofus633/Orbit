import pygame
import random
import time
from constant import running, objects, screen, SCREEN_SIZE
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




for i in range(5):
    objects.append(Planet(velo=Vector2(random.randint(0, 1)/2, random.randint(0, 1)/2),pos=Vector2(random.randint(1, SCREEN_SIZE[0]),random.randint(1, SCREEN_SIZE[1])), mass = 5.9*10**4*50))
    objects.append(Planet(velo=Vector2(random.randint(0, 1)/2, random.randint(0, 1)/2),pos=Vector2(random.randint(1, SCREEN_SIZE[0]),random.randint(1, SCREEN_SIZE[1])), mass = 1.9*10**8*50))


#objects.append(Planet(velo=Vector2(0,1),pos=Vector2(SCREEN_SIZE[0]/2,SCREEN_SIZE[1]/2), mass = 5.9*10**4*50))
objects.append(Planet(velo=Vector2(0, 0),pos=Vector2(SCREEN_SIZE[0]/2,SCREEN_SIZE[1]/2), mass = 1.9*10**10*50))
objects.append(Planet(velo=Vector2(.2,.2), pos=Vector2( 800, 250), mass=5.9*10**4*50))



while running:
    update()
    display() 
    pygame.display.flip()
    screen.fill((200,200,200))
