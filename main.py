import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    pygame.init() 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
  
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (bullets, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    # Game state
    score = 0
    lives = PLAYER_STARTING_LIVES
    respawn_timer = 0.0
    is_respawning = False

    Player.containers = (updatable, drawable)
    player_1 = Player(x, y)

    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Handle respawn timer
        if is_respawning:
            respawn_timer -= dt
            if respawn_timer <= 0:
                # Respawn player
                player_1 = Player(x, y)
                is_respawning = False
        
        # Update game objects (asteroids continue moving during respawn)
        updatable.update(dt)
        
        # Collision detection (only if player is alive)
        if not is_respawning and player_1.alive():
            for asteroid_obj in asteroids:
                result = asteroid_obj.collision(player_1)
                if result == True:
                    # Player died
                    player_1.kill()
                    lives -= 1
                    
                    if lives <= 0:
                        # Game over
                        print(f"Game over! Final score: {score}")
                        sys.exit()
                    
                    # Start respawn timer
                    is_respawning = True
                    respawn_timer = RESPAWN_DELAY
                    break
            
        # Check bullet-asteroid collisions (always check, even during respawn)
        for asteroid_obj in list(asteroids): 
            for bullet_obj in list(bullets):
                result_2 = asteroid_obj.collision(bullet_obj)
                if result_2 == True:
                    bullet_obj.kill()
                    
                    asteroid_size = asteroid_obj.radius
                    if asteroid_size >= ASTEROID_MIN_RADIUS * 3:
                        score += SCORE_LARGE_ASTEROID
                    elif asteroid_size >= ASTEROID_MIN_RADIUS * 2:
                        score += SCORE_MEDIUM_ASTEROID
                    else:
                        score += SCORE_SMALL_ASTEROID
                    
                    asteroid_obj.split()

        # Rendering
        screen.fill("black")
        
        # Draw game objects
        for draw_obj in drawable:
            draw_obj.draw(screen)
        
        # Draw UI (score and lives)
        score_text = font.render(f"Score: {score}", True, "white")
        lives_text = font.render(f"Lives: {lives}", True, "white")
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (10, 50))
        
        # Show respawn message
        if is_respawning:
            respawn_text = font.render(f"Respawning in {respawn_timer:.1f}...", True, "yellow")
            text_rect = respawn_text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
            screen.blit(respawn_text, text_rect)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
