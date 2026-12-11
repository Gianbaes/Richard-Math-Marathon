from config import *



class Practice():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Practice")
        self.display_surface.fill ((15, 25, 60))


 
    def run(self):
        running = True
        
        pygame.event.clear()
        
        while running:
            clicking = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        clicking = True  

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            font = pygame.font.Font(None, 50)
            BACKbutton_text = font.render("BACK", True, "Yellow")
            BACKbutton_rect = BACKbutton_text.get_rect(
                center = (50,40 ))

            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))

            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)

            if mouse_alligned_BACKbutton and clicking :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu() 
            else:
                pass  

            pygame.display.update()

prc = Practice()
prc.run()
pygame.quit()