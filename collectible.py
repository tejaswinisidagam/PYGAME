import pygame
import random

class DataPacket:
    def __init__(self, pos):
        self.x, self.y = pos
        self.grid_size = 40
        self.color = (0, 200, 255)
        self.rect = pygame.Rect(self.x*self.grid_size+10, self.y*self.grid_size+10, 20, 20)
        self.collected = False

    def update(self, player):
        if self.rect.colliderect(player.rect):
            self.collected = True

    def draw(self, screen):
        if not self.collected:
            pygame.draw.ellipse(screen, self.color, self.rect)

class PowerUp:
    def __init__(self, pos):
        self.x, self.y = pos
        self.grid_size = 40
        self.color = (255, 255, 0)
        self.rect = pygame.Rect(self.x*self.grid_size+10, self.y*self.grid_size+10, 20, 20)
        self.active = False
        self.effect = random.choice(['speed', 'invisibility'])
        self.timer = 0

    def update(self, player):
        if self.rect.colliderect(player.rect) and not self.active:
            self.active = True
            self.timer = 180  # effect lasts for 3 seconds at 60 FPS
            if self.effect == 'speed':
                player.speed = 8
            elif self.effect == 'invisibility':
                player.invisible = True
        if self.active:
            self.timer -= 1
            if self.timer <= 0:
                self.active = False
                if self.effect == 'speed':
                    player.speed = 4
                elif self.effect == 'invisibility':
                    player.invisible = False

    def draw(self, screen):
        if not self.active:
            pygame.draw.ellipse(screen, self.color, self.rect)
            font = pygame.font.SysFont(None, 18)
            text = font.render(self.effect[0].upper(), True, (0,0,0))
            screen.blit(text, (self.rect.x+2, self.rect.y+2))
