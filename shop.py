from config import *
import random


class Shop():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Shop Window")
        self.display_surface.fill ((15, 25, 60))


    

    def run(self):
        running = True
        self.clicking = False
        
        
        pygame.event.clear()
        
        while running:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                            self.clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                            self.clicking = False  

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            font = pygame.font.Font(None, 50)
            BACKbutton_text = font.render("BACK", True, "Yellow")
            BACKbutton_rect = BACKbutton_text.get_rect(
                center = (50,40 ))

           
            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))

            

            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)

            




            if mouse_alligned_BACKbutton and self.clicking == True :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu()
            

            pygame.display.update()

shop = Shop()
shop.run()
pygame.quit()