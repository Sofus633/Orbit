import pygame
import math
import numpy as np
from constant import SCREEN_SIZE, screen, objects, G
from vector import Vector2

class Planet:
    def __init__(self, size=10 ,mass=1, name="unnamed", pos=Vector2(SCREEN_SIZE[0]/2, SCREEN_SIZE[1]/2), velo=Vector2()):
        self.mass = mass
        self.name = name
        self.pos = pos
        self.velo = velo
        self.size = size
        self.color = (0, 0, 0)

    def update(self):
        if self.pos.x > SCREEN_SIZE[0] or self.pos.x < 0:
            self.velo.x *= -1
        if self.pos.y > SCREEN_SIZE[1] or self.pos.y < 0:
            self.velo.y *= -1
         

        self.pos += self.velo

    def display(self):
        print("display", self.pos.get())
        pygame.draw.circle(screen, self.color, self.pos.get(), self.size) 



def appgravforce():
    for i in range(len(objects)):
        for y in range(i+1,len(objects)):

            dist = math.sqrt((objects[i].pos.x - objects[y].pos.x)**2) + math.sqrt((objects[i].pos.y - objects[y].pos.y)**2)
            print(dist, "dist")
            print(math.sqrt((G*objects[i].mass) / dist**2), "SPEED", objects[y].velo.length())
            dirrection = objects[i].pos - objects[y].pos
            if dist ==0:
                dist = 0.01
            force = G*(objects[i].mass * objects[y].mass) / (dist **2)
            print(force)
            dirrection = objects[i].pos -  objects[y].pos 
            objects[i].velo += dirrection.set_norm(force) / objects[i].mass * -1
            objects[y].velo += dirrection.set_norm(force) / objects[y].mass
            


            if dist < 10:
                collition(objects[i], objects[y])

def collition(ball1, ball2):

    m1, m2 = ball1.mass, ball2.mass
    v1, v2 = np.array([ball1.velo.x, ball1.velo.y]), np.array([ball2.velo.x, ball2.velo.y])
    p1, p2 = np.array([ball1.pos.x, ball1.pos.y]), np.array([ball2.pos.x, ball2.pos.y])
    r1, r2 = ball1.size , ball2.size   # Radii of the balls

    # Relative position and velocity
    rel_pos = p1 - p2
    rel_vel = v1 - v2
    dx, dy = ball1.pos.x- ball2.pos.x, ball1.pos.y - ball2.pos.y
    distance = math.sqrt(dx**2 + dy**2)
    min_distance = r1 + r2


    if distance == 0:
        distance = 0.01  # Avoid division by zero

    # Normalize relative position
    rel_pos_unit = rel_pos / distance

    # Calculate new velocities after collision
    dot_product = np.dot(rel_vel, rel_pos_unit)
    v1_final = v1 - (2 * m2 / (m1 + m2)) * dot_product * rel_pos_unit
    v2_final = v2 + (2 * m1 / (m1 + m2)) * dot_product * rel_pos_unit

    # Update positions to avoid overlap
    overlap = min_distance - distance
    if distance == 0:
        distance = 0.01
    dx /= distance
    dy /= distance
    ball1.pos += Vector2(dx * overlap / 2, dy * overlap / 2)
    ball2.pos -= Vector2(dx * overlap / 2, dy * overlap / 2)

    # Apply friction to final velocities
    friction = 0.8
    v1_final *= friction
    v2_final *= friction

    # Update ball attributes


    tolst1 = v1_final.tolist()
    tolst2 = v2_final.tolist()
    ball1.velo = Vector2(tolst1[0], tolst1[1])
    ball2.velo = Vector2(tolst2[0], tolst2[1])
