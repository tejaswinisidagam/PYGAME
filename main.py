import pygame
import sys
from maze import Maze
from player import Player
from enemy import Firewall
from collectible import DataPacket, PowerUp
from puzzle import LogicGatePuzzle
from ui import GameUI
import os

import time
# Game settings
WIDTH, HEIGHT = 800, 600
FPS = 60
GAME_TIME = 120  # seconds
TILE_SIZE = 48
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shadow Circuit")
clock = pygame.time.Clock()
# Load sounds
collect_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), 'collect.wav')) if os.path.exists(os.path.join(os.path.dirname(__file__), 'collect.wav')) else None
powerup_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), 'powerup.wav')) if os.path.exists(os.path.join(os.path.dirname(__file__), 'powerup.wav')) else None
win_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), 'win.wav')) if os.path.exists(os.path.join(os.path.dirname(__file__), 'win.wav')) else None
lose_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), 'lose.wav')) if os.path.exists(os.path.join(os.path.dirname(__file__), 'lose.wav')) else None




# Modern color palette
BG_COLOR = (35, 41, 70)         # #232946
GRID_COLOR = (18, 22, 41)       # #121629
PLAYER_COLOR = (238, 187, 195)  # #eebbc3
FIREWALL_COLOR = (240, 84, 84)  # #f05454
DATA_PACKET_COLOR = (61, 169, 252)  # #3da9fc
POWERUP_COLOR = (253, 226, 79)      # #fde24f
PUZZLE_COLOR = (184, 193, 236)      # #b8c1ec
CORE_COLOR = (184, 193, 236)        # #b8c1ec
TEXT_COLOR = (255, 255, 254)        # #fffffe

# Main game loop
def main():

    running = True
    level = 1
    firewall_speed = 300  # ms between moves (slow at start)
    while running:
        # Initialize or reset game state
        maze = Maze(WIDTH, HEIGHT)
        player = Player(maze.start_pos)
        enemies = [Firewall(maze.random_pos(), speed=firewall_speed) for _ in range(3)]
        data_packets = [DataPacket(maze.random_pos()) for _ in range(5)]
        power_ups = [PowerUp(maze.random_pos()) for _ in range(2)]
        puzzles = [LogicGatePuzzle(maze.gate_pos()) for _ in range(2)]
        game_ui = GameUI()

        start_time = time.time()
        game_over = False
        win = False
        last_packet_states = [False]*len(data_packets)
        last_powerup_states = [False]*len(power_ups)

        restarting = False
        while not restarting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    return
                if not game_over:
                    player.handle_event(event)
                if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    restarting = True
            if not game_over:
                player.update(maze)
                firewalls_active = True
                for enemy in enemies:
                    enemy.update(maze, player, firewalls_active=firewalls_active)
                for i, packet in enumerate(data_packets):
                    packet.update(player)
                    if collect_sound and packet.collected and not last_packet_states[i]:
                        collect_sound.play()
                    last_packet_states[i] = packet.collected
                for i, power in enumerate(power_ups):
                    power.update(player)
                    if powerup_sound and power.active and not last_powerup_states[i]:
                        powerup_sound.play()
                    last_powerup_states[i] = power.active
                # Reset player.on_puzzle before checking all puzzles
                player.on_puzzle = False
                for puzzle in puzzles:
                    puzzle.update(player)

                # End game if player hits firewall
                if getattr(player, 'hit_firewall', False):
                    game_over = True
                    win = False
                    msg = "You Lose!"
                    if lose_sound:
                        lose_sound.play()
                # Win condition: all packets collected and player at core
                elif all(p.collected for p in data_packets) and (player.x, player.y) == maze.core_pos:
                    win = True
                    game_over = True
                    if win_sound:
                        win_sound.play()
                # Lose condition: timer runs out
                else:
                    elapsed = int(time.time() - start_time)
                    if elapsed > GAME_TIME:
                        game_over = True
                        win = False
                        msg = "You Lose!"
                        if lose_sound:
                            lose_sound.play()
            screen.fill(BG_COLOR)
            for x in range(0, WIDTH, TILE_SIZE):
                pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
            for y in range(0, HEIGHT, TILE_SIZE):
                pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))
            maze.draw(screen)
            for puzzle in puzzles:
                puzzle.draw(screen)
            for packet in data_packets:
                packet.draw(screen)
            for power in power_ups:
                power.draw(screen)
            for enemy in enemies:
                enemy.draw(screen)
            player.draw(screen)
            game_ui.draw(screen, player, data_packets)

            # Draw timer
            font = pygame.font.SysFont(None, 32)
            elapsed = int(time.time() - start_time)
            timer_text = font.render(f"Time: {max(0, GAME_TIME-elapsed)}", True, (255,255,0))
            screen.blit(timer_text, (650, 20))

            # End screens
            if game_over:
                box = pygame.Rect(200, 250, 400, 100)
                pygame.draw.rect(screen, (30,30,50), box, border_radius=12)
                if win:
                    msg = f"Level {level} Complete!"
                else:
                    msg = "You Lose!"
                mfont = pygame.font.SysFont(None, 48)
                mtext = mfont.render(msg, True, (255,255,255))
                screen.blit(mtext, (box.x+60, box.y+30))
                # Show restart instructions
                rfont = pygame.font.SysFont(None, 32)
                if win:
                    rtext = rfont.render("Press R for Next Level", True, (255,255,0))
                else:
                    rtext = rfont.render("Press R to Restart", True, (255,255,0))
                screen.blit(rtext, (box.x+70, box.y+70))

            pygame.display.flip()
            clock.tick(FPS)
        # If player won, increase level and speed
        if win:
            level += 1
            firewall_speed = max(60, firewall_speed - 40)  # Increase speed (min 60ms)

FONT = pygame.font.SysFont("Segoe UI", 32, bold=True)

if __name__ == "__main__":
    main()