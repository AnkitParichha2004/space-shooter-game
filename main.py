import pygame
import random
from settings import *
from player import Player
from enemy import Enemy
from bullet import Bullet
from explosion import Explosion

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter – Extreme Edition")
clock = pygame.time.Clock()

# Background
bg = pygame.image.load("assets/background.png").convert()
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# Sounds
shoot_sound = pygame.mixer.Sound("assets/sounds/shoot.wav")
explosion_sound = pygame.mixer.Sound("assets/sounds/explosion.wav")

# Background music (comment if not available)
pygame.mixer.music.load("assets/sounds/background.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

# Font
font = pygame.font.SysFont("arialblack", 28)


def run_game():
    # Sprites (RESET every restart)
    player = Player()
    player_group = pygame.sprite.Group(player)
    enemies = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    explosions = pygame.sprite.Group()

    score = 0
    player_health = 100
    level = 1

    enemy_timer = pygame.USEREVENT + 1
    pygame.time.set_timer(enemy_timer, 800)

    running = True
    while running:
        clock.tick(FPS)
        keys = pygame.key.get_pressed()

        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == enemy_timer:
                enemies.add(Enemy(level))

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullets.add(Bullet(player.rect.centerx, player.rect.top))
                    shoot_sound.play()

        # UPDATE
        player.update(keys)
        enemies.update()
        bullets.update()
        explosions.update()

        # COLLISIONS + EXPLOSIONS
        hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
        for enemy in hits:
            score += 1

            if score % 5 == 0:
                level += 1
                pygame.time.set_timer(
                    enemy_timer,
                    max(300, 800 - level * 50)
                )

            explosions.add(
                Explosion(enemy.rect.centerx, enemy.rect.centery)
            )
            explosion_sound.play()

        # PLAYER HIT
        if pygame.sprite.spritecollide(player, enemies, True):
            player_health -= 20
            explosion_sound.play()

        if player_health <= 0:
            return score

        # DRAW
        screen.blit(bg, (0, 0))
        player_group.draw(screen)
        enemies.draw(screen)
        bullets.draw(screen)
        explosions.draw(screen)

        score_text = font.render(f"SCORE : {score}", True, (255, 255, 255))
        level_text = font.render(f"LEVEL : {level}", True, (255, 255, 0))

        screen.blit(score_text, (15, 15))
        screen.blit(level_text, (15, 80))

        # HEALTH BAR
        pygame.draw.rect(screen, (255, 0, 0), (15, 50, 200, 20))
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (15, 50, 2 * player_health, 20)
        )

        pygame.display.flip()


# ---------- MAIN PROGRAM ----------
final_score = run_game()

game_over = True
while game_over:
    screen.blit(bg, (0, 0))

    over_text = font.render("GAME OVER", True, (255, 0, 0))
    score_text = font.render(
        f"FINAL SCORE : {final_score}",
        True,
        (255, 255, 255)
    )
    restart_text = font.render(
        "Press R to Restart | Q to Quit",
        True,
        (200, 200, 200)
    )

    screen.blit(
        over_text,
        over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
    )
    screen.blit(
        score_text,
        score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    )
    screen.blit(
        restart_text,
        restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40))
    )

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                game_over = False

            if event.key == pygame.K_r:
                final_score = run_game()

pygame.quit()
