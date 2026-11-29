import asyncio
import os
import random

import pygame
from game import Game

# Keep asset paths relative to this file.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()

SCREEN_WIDTH = 750
SCREEN_HEIGHT = 700
OFFSET = 50

BG_TOP = (10, 8, 30)
BG_BOTTOM = (38, 12, 62)
ACCENT = (64, 224, 255)
ACCENT_2 = (255, 70, 200)
TEXT = (235, 240, 255)

screen = pygame.display.set_mode((SCREEN_WIDTH + OFFSET, SCREEN_HEIGHT + 2 * OFFSET))
pygame.display.set_caption("NEBULA DEFENDERS")

W, H = screen.get_size()
font = pygame.font.Font("Font/monogram.ttf", 40)
big_font = pygame.font.Font("Font/monogram.ttf", 72)
small_font = pygame.font.Font("Font/monogram.ttf", 28)

clock = pygame.time.Clock()
game = Game(SCREEN_WIDTH, SCREEN_HEIGHT, OFFSET)

# Build the background once instead of drawing the gradient every frame.
background = pygame.Surface((W, H))
for y in range(H):
    t = y / H
    color = tuple(
        int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t)
        for i in range(3)
    )
    pygame.draw.line(background, color, (0, y), (W, y))

stars = []
for count, speed, size, shade in (
    (40, 0.2, 1, 90),
    (25, 0.5, 2, 150),
    (12, 1.0, 2, 230),
):
    for _ in range(count):
        stars.append([
            random.uniform(0, W),
            random.uniform(0, H),
            speed,
            size,
            shade,
        ])


def draw_stars():
    for star in stars:
        star[1] += star[2]
        if star[1] > H:
            star[0] = random.uniform(0, W)
            star[1] = 0

        shade = star[4]
        pygame.draw.rect(
            screen,
            (shade, shade, min(255, shade + 20)),
            (int(star[0]), int(star[1]), star[3], star[3]),
        )


SHOOT_LASER = pygame.USEREVENT
pygame.time.set_timer(SHOOT_LASER, 300)

MYSTERYSHIP = pygame.USEREVENT + 1
pygame.time.set_timer(MYSTERYSHIP, random.randint(4000, 8000))


def centered(surface, y):
    screen.blit(surface, surface.get_rect(center=(W // 2, y)))


async def main():
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == SHOOT_LASER and game.run:
                game.alien_shoot_laser()
            elif event.type == MYSTERYSHIP and game.run:
                game.create_mystery_ship()
                pygame.time.set_timer(MYSTERYSHIP, random.randint(4000, 8000))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and not game.run:
            game.reset()

        if game.run:
            game.spaceship_group.update()
            game.move_aliens()
            game.alien_lasers_group.update()
            game.mystery_ship_group.update()
            game.check_for_collisions()

        screen.blit(background, (0, 0))
        draw_stars()

        pygame.draw.rect(screen, ACCENT, (10, 10, 780, 780), 2, 0, 60, 60, 60, 60)
        pygame.draw.line(screen, ACCENT_2, (25, 730), (775, 730), 3)

        status = "WAVE 01" if game.run else "GAME OVER"
        screen.blit(font.render(status, False, ACCENT_2), (570, 740))

        for index in range(game.lives):
            screen.blit(game.spaceship_group.sprite.image, (50 + index * 70, 742))

        screen.blit(font.render("SCORE", False, ACCENT), (50, 15))
        screen.blit(font.render(str(game.score).zfill(5), False, TEXT), (50, 40))
        screen.blit(font.render("BEST", False, ACCENT), (600, 15))
        screen.blit(font.render(str(game.highscore).zfill(5), False, TEXT), (600, 40))

        game.spaceship_group.draw(screen)
        game.spaceship_group.sprite.lasers_group.draw(screen)

        for obstacle in game.obstacles:
            obstacle.blocks_group.draw(screen)

        game.aliens_group.draw(screen)
        game.alien_lasers_group.draw(screen)
        game.mystery_ship_group.draw(screen)

        if not game.run:
            centered(big_font.render("GAME OVER", False, ACCENT_2), 330)
            centered(small_font.render("PRESS SPACE TO PLAY AGAIN", False, TEXT), 390)

        pygame.display.flip()
        clock.tick(60)

        # Yield control to the browser so it can process input and render frames.
        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())
