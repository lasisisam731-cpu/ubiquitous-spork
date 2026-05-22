import pygame
pygame.init()
screen_width,screen_height = 500,500
diplay_surface = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("My Game")
backround_image = pygame.transform.scale(pygame.image.load("222.jpeg"), (screen_width, screen_height))
regular_show = pygame.transform.scale(pygame.image.load("download.jpeg").convert_alpha(), (200, 200))
regular_show_rect = regular_show.get_rect(center=(screen_width//2, screen_height//2-30))

text=pygame.font.Font(None, 30).render("Hello World", True, (255, 255, 255))
text_rect = text.get_rect(center=(screen_width//2, screen_height//2+100))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        diplay_surface.blit(backround_image, (0, 0))
        diplay_surface.blit(regular_show, regular_show_rect)
        diplay_surface.blit(text, text_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
if __name__=="__main__":
    game_loop()
