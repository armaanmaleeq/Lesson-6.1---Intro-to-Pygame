import pygame

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Adding image and background image")

pyImg = pygame.image.load('background.png').convert()
background_img = pygame.transform.scale(pyImg,(SCREEN_WIDTH, SCREEN_HEIGHT))

penImg = pygame.image.load('hello penguin.png').convert_alpha()
penguin_img = pygame.transform.scale(penImg, (200, 200))
penguin_rect = penguin_img.get_rect(center =(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))

text1 = pygame.font.Font(None, 36).render("Hello World", True, pygame.Color("black"))
text1_rect = text1.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

text2 = pygame.font.Font(None, 26).render("Introduction to Pygame", True, pygame.Color("black"))
text2_rect = text2.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 140))


def game_loop():
    clock = pygame.time.Clock()
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display_surface.blit(background_img, (0, 0))
        display_surface.blit(penguin_img, penguin_rect)
        display_surface.blit(text1, text1_rect)
        display_surface.blit(text2, text2_rect)

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == '__main__':
    game_loop()