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

        self.shop_slot1 = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'Background.png' )).convert_alpha()
        self.shop_slot1 = pygame.transform.scale(self.shop_slot1, ( 300, 125 ))

        self.shop_slot2 = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'Cloudnightbg.png' )).convert_alpha()
        self.shop_slot2= pygame.transform.scale(self.shop_slot2, ( 300 , 125 ))

        self.shop_slot3 = pygame.image.load(os.path.join(BASE_DIR, 'data', 'Player','Skin1', 'person0.png')).convert_alpha()
        self.shop_slot3 = pygame.transform.scale(self.shop_slot3, ( 150 , 150 ))

        self.shop_slot4 =  pygame.image.load(os.path.join(BASE_DIR, 'data', 'Player','Skin2', 'person0.png')).convert_alpha()
        self.shop_slot4 = pygame.transform.scale(self.shop_slot4, ( 150, 150 ))
    

    def show_shops_items(self):

         self.display_surface.blit(self.shop_slot1, ( 200, 170 ))
         self.display_surface.blit(self.shop_slot2, ( 200, 420 ))

         self.display_surface.blit(self.shop_slot3, ( 630, 150 ))
         self.display_surface.blit(self.shop_slot4, ( 630, 400 ))

    def shoptexts(self):

        self.shoptext_color_slot1 = "white"
        self.shoptext_color_slot2 = "white"
        self.shoptext_color_slot3 = "white"
        self.shoptext_color_slot4 = "white"

        mouse_X, mouse_Y = pygame.mouse.get_pos()
        
        font = pygame.font.Font(None, 70)
        self.shop_slot1_text = font.render(f"BUY", True, self.shoptext_color_slot1)
        self.shop_slot1_rect = self.shop_slot1_text.get_rect(
            center = ( 320 , 330 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot2_text = font.render(f"BUY", True, self.shoptext_color_slot2)
        self.shop_slot2_rect = self.shop_slot2_text.get_rect(
            center = ( 320 , 580 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot3_text = font.render(f"BUY", True, self.shoptext_color_slot3)
        self.shop_slot3_rect = self.shop_slot1_text.get_rect(
            center = ( 720 , 340 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot4_text = font.render(f"BUY", True, self.shoptext_color_slot4)
        self.shop_slot4_rect = self.shop_slot2_text.get_rect(
            center = ( 720 , 580 )
        )

        self.mouse_alligned_shop_slot1_= self.shop_slot1_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot2 = self.shop_slot2_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot3 = self.shop_slot3_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot4 = self.shop_slot4_rect.collidepoint((mouse_X, mouse_Y)) 

        if self.mouse_alligned_shop_slot1_:
            self.shoptext_color_slot1 = "yellow"
        else:
            self.shoptext_color_slot1 = "white"

        if self.mouse_alligned_shop_slot2 :
            self.shoptext_color_slot2 = "yellow"
        else:
            self.shoptext_color_slot2 = "white"

        if self.mouse_alligned_shop_slot3 :
            self.shoptext_color_slot3 = "yellow"
        else:
            self.shoptext_color_slot3 = "white"

        if self.mouse_alligned_shop_slot4 :
            self.shoptext_color_slot4 = "yellow"
        else:
            self.shoptext_color_slot4 = "white"

        self.shop_slot1_text = font.render(f"BUY", True, self.shoptext_color_slot1)
        self.shop_slot2_text = font.render(f"BUY", True, self.shoptext_color_slot2)
        self.shop_slot3_text = font.render(f"BUY", True, self.shoptext_color_slot3)
        self.shop_slot4_text = font.render(f"BUY", True, self.shoptext_color_slot4)


        self.display_surface.blit(self.shop_slot1_text, self.shop_slot1_rect)
        self.display_surface.blit(self.shop_slot2_text, self.shop_slot2_rect)

        self.display_surface.blit(self.shop_slot3_text, self.shop_slot3_rect)
        self.display_surface.blit(self.shop_slot4_text, self.shop_slot4_rect)
         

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

            self.show_shops_items()
            self.shoptexts()



            if mouse_alligned_BACKbutton and self.clicking == True :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu()
            

            pygame.display.update()

shop = Shop()
shop.run()
pygame.quit()