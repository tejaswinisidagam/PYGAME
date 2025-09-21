import pygame
import random

class LogicGatePuzzle:
    def __init__(self, pos):
        self.x, self.y = pos
        self.grid_size = 40
        self.rect = pygame.Rect(self.x*self.grid_size, self.y*self.grid_size, self.grid_size, self.grid_size)
        self.solved = False
        self.gate_type = random.choice(['AND', 'OR', 'XOR'])
        self.challenge = self.generate_challenge()
        self.show_ui = False

    def update(self, player):
        # Show puzzle UI when player stands on gate
        if self.rect.colliderect(player.rect) and not self.solved:
            self.show_ui = True
            player.on_puzzle = True
        else:
            self.show_ui = False

    def draw(self, screen):
        color = (100, 255, 255) if not self.solved else (0, 255, 0)
        pygame.draw.rect(screen, color, self.rect)
        font = pygame.font.SysFont(None, 24)
        text = font.render(self.gate_type, True, (0,0,0))
        screen.blit(text, (self.x*self.grid_size+5, self.y*self.grid_size+10))
        if self.show_ui and not self.solved:
            self.draw_puzzle_ui(screen)

    def generate_challenge(self):
        # Generate two random bits for the logic gate
        a, b = random.randint(0,1), random.randint(0,1)
        if self.gate_type == 'AND':
            answer = a & b
        elif self.gate_type == 'OR':
            answer = a | b
        else:
            answer = a ^ b
        return {'a': a, 'b': b, 'answer': answer}

    def draw_puzzle_ui(self, screen):
        # Draw puzzle box
        box = pygame.Rect(200, 200, 400, 120)
        pygame.draw.rect(screen, (30,30,50), box, border_radius=12)
        font = pygame.font.SysFont(None, 32)
        qtext = f"{self.gate_type} Gate: {self.challenge['a']} ? {self.challenge['b']} = ?"
        text = font.render(qtext, True, (255,255,255))
        screen.blit(text, (box.x+20, box.y+30))
        # Draw answer buttons
        for i in range(2):
            btn = pygame.Rect(box.x+80+i*120, box.y+70, 100, 30)
            pygame.draw.rect(screen, (100,255,255), btn, border_radius=8)
            bfont = pygame.font.SysFont(None, 28)
            btext = bfont.render(str(i), True, (0,0,0))
            screen.blit(btext, (btn.x+40, btn.y+2))
        # Handle input (simulate click with keypress)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_0] or keys[pygame.K_KP0]:
            if self.challenge['answer'] == 0:
                self.solved = True
        if keys[pygame.K_1] or keys[pygame.K_KP1]:
            if self.challenge['answer'] == 1:
                self.solved = True
