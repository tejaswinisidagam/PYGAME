import pygame

class Player:
    def __init__(self, pos):
        self.x, self.y = pos
        self.grid_size = 40
        self.color = (0, 255, 100)
        self.speed = 4
        self.rect = pygame.Rect(self.x*self.grid_size, self.y*self.grid_size, self.grid_size, self.grid_size)
        self.anim_frame = 0
        self.invisible = False
        self.move_delay = 120  # milliseconds between moves
        self.last_move_time = 0
        self.hit_firewall = False

    def handle_event(self, event):
        pass  # Movement is now handled in update()

    def update(self, maze):
        import pygame
        now = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        if keys[pygame.K_LEFT]:
            dx, dy = -1, 0
        elif keys[pygame.K_RIGHT]:
            dx, dy = 1, 0
        elif keys[pygame.K_UP]:
            dx, dy = 0, -1
        elif keys[pygame.K_DOWN]:
            dx, dy = 0, 1

        if (dx != 0 or dy != 0) and now - self.last_move_time >= self.move_delay:
            nx, ny = self.x + dx, self.y + dy
            if 0 <= nx < maze.cols and 0 <= ny < maze.rows and maze.layout[ny][nx] == 0:
                self.x, self.y = nx, ny
                self.last_move_time = now
        self.rect.topleft = (self.x*self.grid_size, self.y*self.grid_size)
        self.anim_frame = (self.anim_frame + 1) % 10

    def draw(self, screen):
        # Simple animation: pulse effect
        pulse = 10 if self.anim_frame < 5 else 0
        pygame.draw.rect(screen, self.color, (self.rect.x-pulse//2, self.rect.y-pulse//2, self.grid_size+pulse, self.grid_size+pulse), border_radius=8)
