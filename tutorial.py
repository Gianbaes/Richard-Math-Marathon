from config import *



class Tutorial():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Tutorial")
        self.display_surface.fill ((15, 25, 60))

        self.setup()

    def setup(self):

        self.img = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'preview.png')).convert_alpha()
        self.img = pygame.transform.scale(self.img, (WINDOW_WIDTH - 700, WINDOW_HEIGHT - 325))

    def text(self):
        font = pygame.font.Font(None, 45)

        line_space = [65, 65, 65, 75, 65, 75, 75, 75, 65]

        text_text = "--In this game you need _-_to correctly answer_-_ " \
        "a question by using the 3 buttons_-_" \
        "--you get 3 tries, 3 hearts to survive_-_ and collect items to restore_-_" \
        "--collect stars _-_" \
        "--master statistic and math with a fun game_-_" \
        "--use book to learn formulas"

        for i, textlines in enumerate(text_text.split("_-_")):

            text = font.render(textlines, True, "White")
            rect = text.get_rect(
                topleft = (750, 125 + line_space[i] * i ))

            self.display_surface.blit(text, rect)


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

            font = pygame.font.Font(None, 75)
            Title_text = font.render("How TO Play?", True, "Yellow")
            Title_rect = Title_text.get_rect(
                center = (650,40 ))

            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))

            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)
            self.display_surface.blit (Title_text, Title_rect)
            self.display_surface.blit (self.img, (100, 100))

            self.text()


            if mouse_alligned_BACKbutton and clicking :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu() 
            else:
                pass  

            pygame.display.update()

tut = Tutorial()
tut.run()
    

pygame.quit()
            


