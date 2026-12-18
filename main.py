from config import  *
import json


class Menu :
    def __init__(self):
        pygame.init()
       
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Main_Menu")

        self.menubg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'menu.png')).convert_alpha()
        self.menubg = pygame.transform.scale(self.menubg,(WINDOW_WIDTH, WINDOW_HEIGHT ))

        self.running = True
        self.pickingdiff = False 

        

        self.display_surface.fill('yellow')

        self.colorbutton = "yellow"

        self.colorbutton_start = self.colorbutton
        self.colorbutton_difficulty = self.colorbutton
        self.colorbutton_book = self.colorbutton
        self.colorbutton_tutorial = self.colorbutton
        self.colorbutton_quit = self.colorbutton
        self.colorbutton_practice = self.colorbutton
        self.colorbutton_shop = self.colorbutton

        self.colorbutton_Easy = "white" 
        self.colorbutton_Medium = "white" 
        self.colorbutton_Hard = "white" 

        self.choice_rect = pygame.Rect(0, 0, 310, 240)
                    
        self.choice_rect.center = (
                        WINDOW_WIDTH // 2 - 120,
                        WINDOW_HEIGHT // 2 
                )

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

                    self.difficulty = data["DIFFICULTY"]


    def menubuttons(self):

        mouse_X, mouse_Y = pygame.mouse.get_pos()

        font = pygame.font.Font(None, 70)
        start_text = font.render(f"Start", True, self.colorbutton_start)
        start_rect = start_text.get_rect(
            center = (WINDOW_WIDTH//2 - 350,
                    WINDOW_HEIGHT//2 - 100)
        )

        font = pygame.font.Font(None, 70)
        difficulty_text = font.render(f"Difficulty", True, self.colorbutton_difficulty)
        difficulty_rect = difficulty_text.get_rect(
            center = (WINDOW_WIDTH//2 - 350,
                    WINDOW_HEIGHT//2)
        )
        

        font = pygame.font.Font(None, 70)
        book_text = font.render(f"Book", True, self.colorbutton_book)
        book_rect = book_text.get_rect(
        center = (WINDOW_WIDTH//2 - 350,
            WINDOW_HEIGHT//2 + 100 )
        )

        font = pygame.font.Font(None, 70)
        tutorial_text = font.render(f"Guide", True, self.colorbutton_tutorial)
        tutorial_rect = tutorial_text.get_rect(
            center = (WINDOW_WIDTH//2 - 350,
                    WINDOW_HEIGHT//2 + 200)
        )

     #Lower Part =====================================================================
        font = pygame.font.Font(None, 80)
        quit_text = font.render(f"Quit", True, self.colorbutton_quit)
        quit_rect = quit_text.get_rect(
            center = (WINDOW_WIDTH//2 - 550,
                    WINDOW_HEIGHT//2 + 325)
        )

        font = pygame.font.Font(None, 80)
        practice_text = font.render(f"Practice", True, self.colorbutton_practice)
        practice_rect = practice_text.get_rect(
            center = (WINDOW_WIDTH//2 - 150,
                    WINDOW_HEIGHT//2 + 325)
        )

        font = pygame.font.Font(None, 80)
        shop_text = font.render(f"Shop", True, self.colorbutton_shop)
        shop_rect = shop_text.get_rect(
            center = (WINDOW_WIDTH//2 + 240,
                    WINDOW_HEIGHT//2 + 325)
        )


        
        self.display_surface.blit (start_text, start_rect)
        self.display_surface.blit (difficulty_text, difficulty_rect)
        self.display_surface.blit (book_text, book_rect)
        self.display_surface.blit (tutorial_text, tutorial_rect)
        self.display_surface.blit (quit_text, quit_rect)
        self.display_surface.blit (practice_text, practice_rect)
        self.display_surface.blit (shop_text, shop_rect)

        self.mouse_alligned_choices = self.choice_rect.collidepoint((mouse_X , mouse_Y))

        self.mouse_alligned_start = start_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_difficulty = difficulty_rect.collidepoint((mouse_X, mouse_Y))
        self.mouse_alligned_book = book_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_tutorial = tutorial_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_quit = quit_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_practice = practice_rect.collidepoint((mouse_X, mouse_Y)) 
        self.mouse_alligned_shop = shop_rect.collidepoint((mouse_X, mouse_Y))

    def difficultychoice(self):
    
            #pygame.draw.rect(self.display_surface,(0, 0, 15), self.choice_rect, border_radius = 20)
    
            mouse_X, mouse_Y = pygame.mouse.get_pos()
    
            font = pygame.font.Font(None, 50)
            Easy_text = font.render(f"Easy", True, self.colorbutton_Easy)
            Easy_rect = Easy_text.get_rect(
                center = (WINDOW_WIDTH//2 - 130,
                        WINDOW_HEIGHT//2 - 100)
            )
    
            font = pygame.font.Font(None, 50)
            Medium_text = font.render(f"Medium", True, self.colorbutton_Medium)
            Medium_rect = Medium_text.get_rect(
                center = (WINDOW_WIDTH//2 - 130,
                        WINDOW_HEIGHT//2)
            )
            
    
            font = pygame.font.Font(None, 50)
            Hard_text = font.render(f"Hard", True, self.colorbutton_Hard)
            Hard_rect = Hard_text.get_rect(
            center = (WINDOW_WIDTH//2 - 130,
                WINDOW_HEIGHT//2 + 100 )
            )
    
           
            self.display_surface.blit (Easy_text, Easy_rect)
            self.display_surface.blit (Medium_text, Medium_rect)
            self.display_surface.blit (Hard_text, Hard_rect)
           
            #self.mouse_alligned_choices = choice_rect.collidepoint((mouse_X , mouse_Y))
            self.mouse_alligned_Easy = Easy_rect.collidepoint((mouse_X, mouse_Y)) 
            self.mouse_alligned_Medium = Medium_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_Hard = Hard_rect.collidepoint((mouse_X, mouse_Y)) 

            if self.mouse_alligned_Easy or self.difficulty == "Easy":
                self.colorbutton_Easy = "yellow"
               
            else:
                self.colorbutton_Easy = "white"
             
            if self.mouse_alligned_Medium or self.difficulty == "Medium":
                self.colorbutton_Medium = "yellow" 
            else:
                self.colorbutton_Medium = "white" 
    
            if self.mouse_alligned_Hard or self.difficulty == "Hard":
                self.colorbutton_Hard = "yellow"
            else:
                self.colorbutton_Hard = "white" 

            if self.mouse_alligned_Easy and self.clicking == True:
                self.difficulty = "Easy"
            if self.mouse_alligned_Medium and self.clicking == True:
                self.difficulty = "Medium"
            if self.mouse_alligned_Hard and self.clicking == True:
                self.difficulty = "Hard"

            with open("savefile.json", "r") as savedata :
                data = json.load(savedata)

            data["DIFFICULTY"] = self.difficulty
            
            with open("savefile.json", "w") as savedata :
                json.dump(data, savedata , indent = 4)
                     
    


    def button_highlights(self):
        if self.mouse_alligned_start :
            self.colorbutton_start = "white"
        else:
            self.colorbutton_start = self.colorbutton 

        if self.mouse_alligned_difficulty:
            self.colorbutton_difficulty = "white" 
        else:
            self.colorbutton_difficulty = self.colorbutton

        if self.mouse_alligned_book :
            self.colorbutton_book = "white"
        else:
            self.colorbutton_book = self.colorbutton

        if self.mouse_alligned_tutorial :
            self.colorbutton_tutorial = "white"
        else:
            self.colorbutton_tutorial = self.colorbutton

        if self.mouse_alligned_quit :
            self.colorbutton_quit = "white"
        else:
            self.colorbutton_quit = self.colorbutton

        if self.mouse_alligned_practice :
            self.colorbutton_practice = "white"
        else:
            self.colorbutton_practice = self.colorbutton  

        if self.mouse_alligned_shop :
            self.colorbutton_shop = "white"
        else:
            self.colorbutton_shop = self.colorbutton  

    def buttonfunctions(self):
        if self.mouse_alligned_start and self.clicking == True:
            from game import Game
            game = Game ()
            game.run()     
            pygame.quit() 

        if self.mouse_alligned_difficulty or self.pickingdiff:
            self.difficultychoice()

            if self.mouse_alligned_choices:
                self.pickingdiff = True 
            else:
                self.pickingdiff = False
       

        elif self.mouse_alligned_book and self.clicking == True:
            from book import Book
            pygame.quit()
            book = Book()
            book.book()
            
        elif self.mouse_alligned_tutorial and self.clicking == True:
            from guide import Tutorial
            tut = Tutorial()
            tut.run()
            pygame.quit()

        elif self.mouse_alligned_quit and self.clicking == True:
            self.running = False
            pygame.quit()
            sys.exit(1)

        elif self.mouse_alligned_practice and self.clicking == True:
            from practice import Practice
            prc = Practice()
            prc.run()
            pygame.quit()

        elif self.mouse_alligned_shop and self.clicking == True:
            from shop import Shop
            shop = Shop()
            shop.run()
            pygame.quit()
            
                    

    def runmenu(self):

        self.clicking = False

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    sys.exit(1)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                            self.clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                            self.clicking = False

            self.display_surface.blit(self.menubg, (0,0))


            self.menubuttons()

            self.button_highlights()

            self.buttonfunctions()

          


            pygame.display.update()                
                
menu = Menu()
menu.runmenu()  

pygame.quit()                



