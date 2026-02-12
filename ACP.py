import pygame

pygame.init()
SCRREEN_WIDTH, SCREEN_HEIGHT = 500, 600

display_surface = pygame.display.set_mode((SCRREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Adding image and background image')

# Load the image
background_image = pygame.transform.scale(
    pygame.image.load('bgimg.jpg').convert(), (SCRREEN_WIDTH, SCREEN_HEIGHT))

penguin_image = pygame.transform.scale(
    pygame.image.load('puppy.jpg').convert_alpha(), (220, 300))
penguin_rect = penguin_image.get_rect(center=(SCRREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))


text = pygame.font.Font(None, 36).render('My first game screen' , True, pygame.Color('black'))
text_rect = text.get_rect(center=(SCRREEN_WIDTH // 2, SCREEN_HEIGHT - 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display_surface.blit(background_image, (0, 0))
        display_surface.blit(penguin_image, penguin_rect)
        display_surface.blit(text, text_rect)

        pygame.display.flip()
        
        clock.tick(30)
        
    pygame.quit()
    
if __name__ == "__main__":
    game_loop()