from config import *
import random
import json


class Shop():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Shop Window")
        self.display_surface.fill ((15, 25, 60))

        self.clock = pygame.time.Clock()

        self.stars20fade = False 
        self.stars20time =  0
        self.stars20_y = 40


        self.stars30fade = False 
        self.stars30time =  0
        self.stars30_y = 40



        if not os.path.exists("owned.json") or os.path.getsize("owned.json") == 0:
            with open("owned.json", "w") as f :  
                    json.dump({ 
                                "Slot1": True, 
                                "Slot1using" : True,
                                "Slot2" : False, 
                                "Slot2using" : False,
                                "Slot3" : True, 
                                "Slot3using" : True , 
                                "Slot4" : False ,
                                "Slot4using" : False

                                }, f) 

        if os.path.exists("owned.json"):
            with open("owned.json", "r") as owned :
                    data = json.load(owned)

                    self.slot1buy = data["Slot1"]
                    self.slot2buy = data["Slot2"]
                    self.slot3buy = data["Slot3"]
                    self.slot4buy = data["Slot4"]

                    self.slot1using = data["Slot1using"]
                    self.slot2using = data["Slot2using"]
                    self.slot3using = data["Slot3using"]
                    self.slot4using = data["Slot4using"]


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

    def boughttext(self):
        self.shoptext_color_slot1bought = "white"
        self.shoptext_color_slot2bought = "white"
        self.shoptext_color_slot3bought = "white"
        self.shoptext_color_slot4bought = "white"

        mouse_X, mouse_Y = pygame.mouse.get_pos()
        
        font = pygame.font.Font(None, 70)
        self.shop_slot1bought_text = font.render(f"USE", True, self.shoptext_color_slot1bought)
        self.shop_slot1bought_rect = self.shop_slot1bought_text.get_rect(
            center = ( 300 , 330 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot2bought_text = font.render(f"USE", True, self.shoptext_color_slot2bought)
        self.shop_slot2bought_rect = self.shop_slot2bought_text.get_rect(
            center = ( 300 , 580 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot3bought_text = font.render(f"USE", True, self.shoptext_color_slot3bought)
        self.shop_slot3bought_rect = self.shop_slot3bought_text.get_rect(
            center = ( 720 , 340 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot4bought_text = font.render(f"USE", True, self.shoptext_color_slot4bought)
        self.shop_slot4bought_rect = self.shop_slot4_text.get_rect(
            center = ( 800 , 580 )
        )

        self.mouse_alligned_shop_slot1bought = self.shop_slot1bought_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot2bought = self.shop_slot2bought_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot3bought = self.shop_slot3bought_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot4bought = self.shop_slot4bought_rect.collidepoint((mouse_X, mouse_Y)) 

        if self.mouse_alligned_shop_slot1bought :
            self.shoptext_color_slot1bought = "yellow"
        else:
            self.shoptext_color_slot1bought = "white"

        if self.mouse_alligned_shop_slot2bought :
            self.shoptext_color_slot2bought = "yellow"
        else:
            self.shoptext_color_slot2bought = "white"

        if self.mouse_alligned_shop_slot3bought :
            self.shoptext_color_slot3bought = "yellow"
        else:
            self.shoptext_color_slot3bought = "white"

        if self.mouse_alligned_shop_slot4bought :
            self.shoptext_color_slot4bought = "yellow"
        else:
            self.shoptext_color_slot4bought = "white"

        self.shop_slot1bought_text = font.render(f"USE", True, self.shoptext_color_slot1bought)
        self.shop_slot2bought_text = font.render(f"USE", True, self.shoptext_color_slot2bought)
        self.shop_slot3bought_text = font.render(f"USE", True, self.shoptext_color_slot3bought)
        self.shop_slot4bought_text = font.render(f"USE", True, self.shoptext_color_slot4bought)

        if self.mouse_alligned_shop_slot1bought and self.clicking and not self.slot1using and self.slot1buy :
            self.slot1using = True
            self.slot2using = False

        elif self.mouse_alligned_shop_slot2bought and self.clicking and not self.slot2using and self.slot2buy :
            self.slot2using = True
            self.slot1using = False

        if self.mouse_alligned_shop_slot3bought and self.clicking and not self.slot3using and self.slot3buy :
            self.slot3using = True
            self.slot4using = False

        elif self.mouse_alligned_shop_slot4bought and self.clicking and not self.slot4using and self.slot4buy : 
            self.slot4using = True
            self.slot3using = False


        if self.slot1buy and not self.slot1using :
            self.display_surface.blit(self.shop_slot1bought_text, self.shop_slot1bought_rect)
            
        if self.slot2buy and not self.slot2using :
            self.display_surface.blit(self.shop_slot2bought_text, self.shop_slot2bought_rect)
            
        if self.slot3buy and not self.slot3using :
            self.display_surface.blit(self.shop_slot3bought_text, self.shop_slot3bought_rect)
            
        if self.slot4buy and not self.slot4using :
            self.display_surface.blit(self.shop_slot4bought_text, self.shop_slot4bought_rect)
            
    def usingtext(self):

        self.shoptext_color_slot1using = "white"
        self.shoptext_color_slot2using = "white"
        self.shoptext_color_slot3using = "white"
        self.shoptext_color_slot4using = "white"

        mouse_X, mouse_Y = pygame.mouse.get_pos()
        
        font = pygame.font.Font(None, 70)
        self.shop_slot1using_text = font.render(f"USING", True, self.shoptext_color_slot1using)
        self.shop_slot1using_rect = self.shop_slot1using_text.get_rect(
            center = ( 300 , 330 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot2using_text = font.render(f"USING", True, self.shoptext_color_slot2using)
        self.shop_slot2using_rect = self.shop_slot2using_text.get_rect(
            center = ( 300 , 580 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot3using_text = font.render(f"USING", True, self.shoptext_color_slot3using)
        self.shop_slot3using_rect = self.shop_slot3using_text.get_rect(
            center = ( 720 , 340 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot4using_text = font.render(f"USING", True, self.shoptext_color_slot4using)
        self.shop_slot4using_rect = self.shop_slot4_text.get_rect(
            center = ( 800 , 580 )
        )

        self.mouse_alligned_shop_slot1using = self.shop_slot1using_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot2using = self.shop_slot2using_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot3using = self.shop_slot3using_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot4using = self.shop_slot4using_rect.collidepoint((mouse_X, mouse_Y)) 


        self.shop_slot1using_text = font.render(f"USING", True, self.shoptext_color_slot1using)
        self.shop_slot2using_text = font.render(f"USING", True, self.shoptext_color_slot2using)
        self.shop_slot3using_text = font.render(f"USING", True, self.shoptext_color_slot3using)
        self.shop_slot4using_text = font.render(f"USING", True, self.shoptext_color_slot4using)



        if self.slot1using and self.slot1buy :
            self.display_surface.blit(self.shop_slot1using_text, self.shop_slot1using_rect)
            
        if self.slot2using and self.slot2buy :
            self.display_surface.blit(self.shop_slot2using_text, self.shop_slot2using_rect)
            
        if self.slot3using and self.slot3buy :
            self.display_surface.blit(self.shop_slot3using_text, self.shop_slot3using_rect)
            
        if self.slot4using and self.slot4buy:
            self.display_surface.blit(self.shop_slot4using_text, self.shop_slot4using_rect)

    def shoptexts(self):

        self.shoptext_color_slot1 = "white"
        self.shoptext_color_slot2 = "white"
        self.shoptext_color_slot3 = "white"
        self.shoptext_color_slot4 = "white"

        mouse_X, mouse_Y = pygame.mouse.get_pos()
        
        font = pygame.font.Font(None, 70)
        self.shop_slot1_text = font.render(f"BUY 20 stars", True, self.shoptext_color_slot1)
        self.shop_slot1_rect = self.shop_slot1_text.get_rect(
            center = ( 300 , 330 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot2_text = font.render(f"BUY 20 stars", True, self.shoptext_color_slot2)
        self.shop_slot2_rect = self.shop_slot2_text.get_rect(
            center = ( 300 , 580 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot3_text = font.render(f"BUY 30 stars", True, self.shoptext_color_slot3)
        self.shop_slot3_rect = self.shop_slot3_text.get_rect(
            center = ( 720 , 340 )
        )

        font = pygame.font.Font(None, 70)
        self.shop_slot4_text = font.render(f"BUY 30 stars", True, self.shoptext_color_slot4)
        self.shop_slot4_rect = self.shop_slot4_text.get_rect(
            center = ( 720 , 580 )
        )

        self.mouse_alligned_shop_slot1 = self.shop_slot1_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot2 = self.shop_slot2_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot3 = self.shop_slot3_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop_slot4 = self.shop_slot4_rect.collidepoint((mouse_X, mouse_Y)) 

        if self.mouse_alligned_shop_slot1 :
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


        if self.mouse_alligned_shop_slot1 and self.clicking and not self.slot1buy and self.stars >= 20 :
            
            self.stars -= 20

            self.stars20fade = True
            self.stars20time = 1
            self.stars20_y = 40

            self.slot1buy = True
            self.clicking = False
        elif self.mouse_alligned_shop_slot2 and self.clicking and not  self.slot2buy and self.stars >= 20 :
            
            self.stars -= 20

            self.stars20fade = True
            self.stars20time = 1
            self.stars20_y = 40

            self.slot2buy = True
            self.clicking = False
        elif self.mouse_alligned_shop_slot3 and self.clicking and not  self.slot3buy and self.stars >= 30 :
            
            self.stars -= 30

            self.stars30fade = True
            self.stars30time = 1
            self.stars30_y = 40

            self.slot3buy = True
            self.clicking = False
        elif self.mouse_alligned_shop_slot4 and self.clicking and not  self.slot4buy and self.stars >= 30 :
            
            self.stars -= 30

            self.stars30fade = True
            self.stars30time = 1
            self.stars30_y = 40

            self.slot4buy = True
            self.clicking = False


        self.shop_slot1_text = font.render(f"BUY 20 stars", True, self.shoptext_color_slot1)
        self.shop_slot2_text = font.render(f"BUY 20 stars", True, self.shoptext_color_slot2)
        self.shop_slot3_text = font.render(f"BUY 30 stars", True, self.shoptext_color_slot3)
        self.shop_slot4_text = font.render(f"BUY 30 stars", True, self.shoptext_color_slot4)

        if not self.slot1buy: 
            self.display_surface.blit(self.shop_slot1_text, self.shop_slot1_rect)
        if not self.slot2buy:
            self.display_surface.blit(self.shop_slot2_text, self.shop_slot2_rect)
        if not self.slot3buy:
            self.display_surface.blit(self.shop_slot3_text, self.shop_slot3_rect)
        if not self.slot4buy:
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

            dt = self.clock.tick() / 1000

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
            self.boughttext()
            self.usingtext()


            if self.stars20time > 0 :
               
                self.stars20time -= dt

                font = pygame.font.Font(None, 50)
                stars20 = font.render("-20", True, "Yellow")

                stars20.set_alpha(int(255 * (self.stars20time)))

                self.display_surface.blit(stars20, (1150, self.stars20_y))

            if self.stars30time > 0 :
            
                self.stars30time -= dt

                font = pygame.font.Font(None, 50)
                stars30 = font.render("-30", True, "Yellow")

                stars30.set_alpha(int(255 * (self.stars30time)))

                self.display_surface.blit(stars30, (1150, self.stars30_y) )



            with open("owned.json", "r") as owned :
                data = json.load(owned)

            data["Slot1"] = self.slot1buy
            data["Slot2"] = self.slot2buy
            data["Slot3"] = self.slot3buy
            data["Slot4"] = self.slot4buy

            data["Slot1using"] = self.slot1using 
            data["Slot2using"] = self.slot2using 
            data["Slot3using"] = self.slot3using 
            data["Slot4using"] = self.slot4using 
            
            with open("owned.json", "w") as owned :
                json.dump(data, owned , indent = 4)



            with open("savefile.json", "r") as savedata :
                data = json.load(savedata)

            data["STARS"] = self.stars

            with open("savefile.json", "w") as savedata :
                json.dump(data, savedata , indent = 4)



            if mouse_alligned_BACKbutton and self.clicking == True :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu()
            

            pygame.display.update()

shop = Shop()
shop.run()
pygame.quit()