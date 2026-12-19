from config import *
import random
import json


class Shop():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Shop Window")
        self.display_surface.fill ((15, 25, 60))

        if not os.path.exists("savefile.json") or os.path.getsize("savefile.json") == 0:
            with open("savefile.json", "w") as f :  
                    json.dump({"HIGH_SCORE": 0, 
                                "STARS" : 0,
                                "DIFFICULTY" : "Easy", 
                                "MUTE_SOUND" : False,
                                "HITBOX_ON" : False, 
                                "ButtonA" : pygame.K_a , 
                                "ButtonB" : pygame.K_s ,
                                "ButtonC" : pygame.K_d}, f) 

        if os.path.exists("savefile.json"):
            with open("savefile.json", "r") as savedata :
                    data = json.load(savedata)

                    self.stars = data["STARS"]

        self.setup()

    def setup(self):
        self.bg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'shopbg.png' )).convert_alpha()
        self.bg = pygame.transform.scale(self.bg, ( WINDOW_WIDTH, WINDOW_HEIGHT))
    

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

            font = pygame.font.Font(None, 120)
            starcount_text = font.render( f" {self.stars} ", True, "Yellow")
            starcount_rect = starcount_text.get_rect(
                center = (1100,80 ))

           
            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))

            

            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit(self.bg , (0,0))

            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)

            self.display_surface.blit(starcount_text, starcount_rect)

            



            if mouse_alligned_BACKbutton and self.clicking == True :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu()
            

            pygame.display.update()

shop = Shop()
shop.run()
pygame.quit()