import pygame

class GameUI:
    def __init__(self):
        self.font = pygame.font.SysFont(None, 32)

    def draw(self, screen, player, data_packets):
        score = sum(1 for p in data_packets if p.collected)
        text = self.font.render(f"Score: {score}", True, (255,255,255))
        screen.blit(text, (20, 20))
        # Add timer, power-up status, etc. as needed
