Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kembang Api 🎆")

BLACK = (0, 0, 0)

class Particle:
    def _init_(self, x, y):
        self.x = x
        self.y = y
        self.radius = 3
...         self.color = [random.randint(100, 255) for _ in range(3)]
...         self.speed_x = random.uniform(-3, 3)
...         self.speed_y = random.uniform(-3, 3)
...         self.life = 60
... 
...     def update(self):
...         self.x += self.speed_x
...         self.y += self.speed_y
...         self.life -= 1
...         self.speed_y += 0.05
... 
...     def draw(self, screen):
...         if self.life > 0:
...             pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
... 
... particles = []
... 
... clock = pygame.time.Clock()
... running = True
... 
... while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if random.randint(0, 10) == 0:
        for _ in range(50):  
            particles.append(Particle(random.randint(100, 500), random.randint(100, 300)))

    for particle in particles[:]:
        particle.update()
        particle.draw(screen)
        if particle.life <= 0:
            particles.remove(particle)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
