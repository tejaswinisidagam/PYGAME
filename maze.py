import pygame
import random

class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid_size = 40
        self.rows = max(3, height // self.grid_size)
        self.cols = max(3, width // self.grid_size)
        self.start_pos = (1, 1)
        self.core_pos = (self.cols-2, self.rows-2)
        self.layout = self.generate_maze()

    def generate_maze(self):
        # Simple maze: open borders, random walls
        layout = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                if r == 0 or c == 0 or r == self.rows-1 or c == self.cols-1:
                    layout[r][c] = 1  # Wall
                elif random.random() < 0.15:
                    layout[r][c] = 1  # Random wall
        layout[self.start_pos[1]][self.start_pos[0]] = 0
        layout[self.core_pos[1]][self.core_pos[0]] = 0
        return layout

    def draw(self, screen):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.layout[r][c] == 1:
                    pygame.draw.rect(screen, (60, 60, 120), (c*self.grid_size, r*self.grid_size, self.grid_size, self.grid_size))
                else:
                    pygame.draw.rect(screen, (30, 30, 50), (c*self.grid_size, r*self.grid_size, self.grid_size, self.grid_size), 1)
        # Draw core
        pygame.draw.rect(screen, (0, 255, 200), (self.core_pos[0]*self.grid_size, self.core_pos[1]*self.grid_size, self.grid_size, self.grid_size))

    def random_pos(self):
        while True:
            c = random.randint(1, self.cols-2)
            r = random.randint(1, self.rows-2)
            if self.layout[r][c] == 0:
                return (c, r)

    def gate_pos(self):
        # Place gates near the center
        return (self.cols//2, self.rows//2)
