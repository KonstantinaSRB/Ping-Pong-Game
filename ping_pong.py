import pygame

pygame.init()

# Window size
WIDTH = 1000
HEIGHT = 600

# Create window
window = pygame.display.set_mode((WIDTH, HEIGHT))

# Window title
pygame.display.set_caption("Blue Screen")

# Game loop
running = True

while running:

    # Check events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background with light green
    window.fill((155, 222, 142))

    # Update window
    pygame.display.update()

pygame.quit()
