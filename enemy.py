import pygame
import random

class Firewall:
    def __init__(self, pos, speed=30):
        self.x, self.y = pos
        self.grid_size = 40
        self.color = (255, 60, 60)
        self.rect = pygame.Rect(self.x*self.grid_size, self.y*self.grid_size, self.grid_size, self.grid_size)
        self.direction = random.choice(['left', 'right', 'up', 'down'])
        self.patrol_steps = random.randint(5, 15)
        self.chase_mode = False
        self.speed = speed  # frames between moves (lower is faster)
        self.last_move = 0

    def update(self, maze, player, firewalls_active=True):
        import pygame
        now = pygame.time.get_ticks()
        moved = False
        if now - self.last_move >= self.speed:
            # Patrol mode
            if not self.chase_mode:
                if self.patrol_steps > 0:
                    dx, dy = 0, 0
                    if self.direction == 'left': dx = -1
                    elif self.direction == 'right': dx = 1
                    elif self.direction == 'up': dy = -1
                    elif self.direction == 'down': dy = 1
                    nx, ny = self.x + dx, self.y + dy
                    if 0 <= nx < maze.cols and 0 <= ny < maze.rows and maze.layout[ny][nx] == 0:
                        self.x, self.y = nx, ny
                        moved = True
                    self.patrol_steps -= 1
                else:
                    self.direction = random.choice(['left', 'right', 'up', 'down'])
                    self.patrol_steps = random.randint(5, 15)
                # Switch to chase mode if player is close
                if abs(self.x - player.x) + abs(self.y - player.y) < 5:
                    self.chase_mode = True
            else:
                # Chase mode: move towards player
                dx = 1 if player.x > self.x else -1 if player.x < self.x else 0
                dy = 1 if player.y > self.y else -1 if player.y < self.y else 0
                nx, ny = self.x + dx, self.y + dy
                if 0 <= nx < maze.cols and 0 <= ny < maze.rows and maze.layout[ny][nx] == 0:
                    self.x, self.y = nx, ny
                    moved = True
                # Return to patrol if player escapes
                if abs(self.x - player.x) + abs(self.y - player.y) > 7:
                    self.chase_mode = False
            if moved:
                self.last_move = now
        self.rect.topleft = (self.x*self.grid_size, self.y*self.grid_size)
        # Collision with player (only if firewalls_active)
        if firewalls_active and not getattr(player, 'invisible', False) and not getattr(player, 'on_puzzle', False):
            if self.rect.colliderect(player.rect):
                player.hit_firewall = True  # Set a flag on the player
                self.color = (255, 0, 0)
            else:
                self.color = (255, 60, 60)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
