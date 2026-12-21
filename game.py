from config import * 
from sprites import Player, Richard
import json
import random


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Richard_Math_Marathon")

        self.clock = pygame.time.Clock()

        
        self.score = 0
        self.highscore = 0
        self.time = 0
        self.input = None
  
        self.correct = False
        self.incorrect = False
        self.delayBetweenQuest = 0
        self.delayBetweenobj = 0
        self.doublestarduration = 0
        self.slowtimeduration = 0
        self.shieldduration = 0
        self.buttonpressed = 0
        self.lives = 3
        self.questspeed = 5


        self.livesfade = False 
        self.livestime =  0
        self.lives_y = 0

        self.livesgainfade = False 
        self.livesgaintime =  0

        self.livesgainfade2 = False 
        self.livesgaintime2 =  0

        self.combofade = False 
        self.combotime =  0
        self.combo_y = 500
#========================RdEL received text========================
        self.RdEL_textfade = False 
        self.RdEL_texttime =  0
        self.RdEL_text_y = 100

        self.receivedRdEL = "None"
        self.receivedRdEL_duration = "None"
        self.receivedRdEL_color = "None"

        self.starsfade = False 
        self.starstime =  0
        self.stars_y = 0

        self.starcollected = 0    

        self.combo = 0 
        self.lastcombo = self.combo

        self.running = True
        self.clicking = False

      
        self.loselives = False

        self.pause = False
        self.settings_open = False
        self.settings_difficulty_open = False
        self.settings_music_open = False
        self.settings_setkeybinds_open = False


        self.losethegame = False
        self.state_lost = False
        self.gamerunning = True
        self.start = False
        self.doubledstars = False
        self.slowtime = False
        self.shieldactive = False

        self.keyA = False
        self.keyB = False
        self.keyC = False

        self.changingkeyA = False
        self.changingkeyB = False
        self.changingkeyC = False

        self.doublestarelapsed = 0
        self.slowtimelapsed = 0
        self.shieldelapse = 0

        self.obstacle_pos = (1300, 400)

        self.RdEL_pos = (1300, 370)
        self.obstacle_ENDpos = (-200, 400)
        self.RdEL_ENDpos = (-200, 370)

        self.RdELspeed = 10
        self.obstaclespeed = 15

        self.countdowntimer = pygame.time.get_ticks()
        self.elapsed = 0
        

        self.player = Player((WINDOW_WIDTH//2 - 500, WINDOW_HEIGHT//2 + 100), [])
        self.richard = Richard((WINDOW_WIDTH//2 + 500, WINDOW_HEIGHT//2 + 50), [])
        self.formula = (self.richard.rect.x, self.richard.rect.y)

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

                    self.slot1using = data["Slot1using"]
                    self.slot2using = data["Slot2using"]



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

                    self.highscore = data["HIGH_SCORE"]
                    self.starcollected = data["STARS"]
                    self.difficulty = data["DIFFICULTY"]
                    self.mutesound = data["MUTE_SOUND"]
                    self.toggle_hitbox = data["HITBOX_ON"]
                    self.keyA_bind = data["ButtonA"]
                    self.keyB_bind = data["ButtonB"]
                    self.keyC_bind = data["ButtonC"]

        
        pygame.mixer.music.load(os.path.join(BASE_DIR, 'data', 'music', 'Bgmusic.wav'))
        pygame.mixer.music.set_volume(0.3)

        self.setup()
        self.obstacle_setup()
        self.roadelements_setup()
        
#=============SETUPS=================================================
              
    def setup(self):

        if self.slot1using and not self.slot2using :
            self.choosedbg = 0
        elif self.slot2using and not self.slot1using:
            self.choosedbg = 1
            
        
        self.backgfile =[ 
                            'Background.png',
                            'Cloudnightbg.png'        
                        ]
                    
        self.backg = self.backgfile[self.choosedbg]   

        self.bg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', self.backg)).convert_alpha()
        self.bg = pygame.transform.scale(self.bg,(WINDOW_WIDTH, WINDOW_HEIGHT))

        self.midg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'Midground.png')).convert_alpha()
        self.midg = pygame.transform.scale(self.midg,(WINDOW_WIDTH, WINDOW_HEIGHT - 300))

        self.foreg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'Foreground.png')).convert_alpha()
        self.foreg = pygame.transform.scale(self.foreg,(WINDOW_WIDTH, WINDOW_HEIGHT))

        self.ui = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'UIelem.png')).convert_alpha()
        self.ui = pygame.transform.scale(self.ui,(WINDOW_WIDTH, (WINDOW_HEIGHT - 200)))

        self.buttonslist = [
            pygame.image.load(os.path.join(BASE_DIR, 'data', 'buttons', 'Normal.png')).convert_alpha(),
            pygame.image.load(os.path.join(BASE_DIR, 'data', 'buttons', 'Highlighted.png')).convert_alpha(),
            pygame.image.load(os.path.join(BASE_DIR, 'data', 'buttons', 'Correct.png')).convert_alpha(),
            pygame.image.load(os.path.join(BASE_DIR, 'data', 'buttons', 'Incorrect.png')).convert_alpha()
        ]

        

        self.questions_equations = {
            "Ans12.5" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Equations', 'Ans12.5.png')).convert_alpha(),
            "Ans12" :pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Equations', 'Ans12.png')).convert_alpha(),
            "Ans13" :pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Equations', 'Ans13.png')).convert_alpha(),
            "Ans17" :pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Equations', 'Ans17.png')).convert_alpha(),
            "Ans17(2)" :pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Equations', 'Ans17(2).png')).convert_alpha()
        }

       

        self.questions_formulas = {
            "F-test" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'F-test.png')).convert_alpha(),
            "T-test" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'T-test.png')).convert_alpha(),
            "Mean" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'Mean.png')).convert_alpha(),
            "Median_even" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'Median_even.png')).convert_alpha(),
            "Median_odd" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'Median_odd.png')).convert_alpha(),
            "Range" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'Range.png')).convert_alpha(),
            "STD" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'STD.png')).convert_alpha(),
            "Var" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Formulas', 'Var.png')).convert_alpha()
        }

       

        self.questions_examples = {
            "Modeexamp" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Examples', 'Modeexamp.png')).convert_alpha(),
            "Medianexamp" : pygame.image.load(os.path.join(BASE_DIR, 'data', 'Questions', 'Examples', 'Medianexamp.png')).convert_alpha(),
        }

        
        
        self.options = {
            "Ans12.5" : [12.5,9,5],
            "Ans12" : [12,5,8],
            "Ans13" : [8,9,13],
            "Ans17" : [15,16,17],
            "Ans17(2)" : [15,19,17],
            "F-test" : ["F-test","Mean","T-test"],
            "T-test" : ["Range","F-test","T-test"],
            "Mean" : ["StdDeviation","Mean","F-test"],
            "Median_even" : ["Median_even","Mean","Var"],
            "Median_odd" : ["Mode","Median_even","Median_odd"],
            "Range" : ["Mean","Range","Mode"],
            "STD" : ["Variance","StdDeviation","T-test"],
            "Var" : ["Range","StdDeviation","Variance"],
            "Modeexamp" : ["Mean","Mode","Range"],
            "Medianexamp" : ["Median","Mean","Variance"]
        }

        self.answers = {
            "Ans12.5" : 12.5,
            "Ans12" : 12,
            "Ans13" : 13,
            "Ans17" : 17,
            "Ans17(2)" : 17,
            "F-test" : "F-test",
            "T-test" : "T-test",
            "Mean" : "Mean",
            "Median_even" : "Median_even",
            "Median_odd" : "Median_odd",
            "Range" : "Range",
            "STD" : "StdDeviation",
            "Var" : "Variance",
            "Modeexamp" : "Mode",
            "Medianexamp" : "Median"
        }

        self.questions = (
                    list(self.questions_equations.keys()) +
                    list(self.questions_formulas.keys()) +
                    list(self.questions_examples.keys())
        
        )   #puck a question from the type of question

        self.thequestion = random.choice(self.questions) #pick what type ofquestion

        self.optionsforquest = self.options[self.thequestion]
        self.answerforquest = self.answers[self.thequestion]

        random.shuffle(self.optionsforquest) #random coices

    def obstacle_setup(self):
        
        self.obstacle = {
            "car_g" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'obstacle', 'green_car.png')).convert_alpha(), (175, 100)),
            "car_b" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'obstacle', 'blue_car.png')).convert_alpha(), (175, 100)),
            "cone"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'obstacle', 'cone.png')).convert_alpha(),  (50, 100))
        }
        if self.difficulty == "Easy" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [1,1,8]) [0] #random obsta

        elif self.difficulty == "Medium" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [2,2,6]) [0] #random obsta

        elif self.difficulty == "Hard" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [3,3,4]) [0] #random obsta

        self.obstaclerect = self.obstacle[self.theobstacle].get_rect()
        self.obstaclerect.topleft = (self.obstacle_pos[0] + 10, self.obstacle_pos[1] + 30)

        self.obstaclerect.inflate_ip(-40, -50)

    def roadelements_setup(self):
        

        self.RdEL = {
            "lives" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'lives.png')).convert_alpha(), (50, 50)),
            "star"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'stars.png')).convert_alpha(),  (50, 50)),
            "2xStar" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', '2xStars.png')).convert_alpha(), (50, 50)),
            "Slow" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'slow.png')).convert_alpha(), (50, 50)),
            "Shield" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'Shield.png')).convert_alpha(), (75, 50)),
            "Blackheart": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'Blackheart.png')).convert_alpha(), (75, 50)),
            "Goldheart": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'RoadElements', 'Goldheart.png')).convert_alpha(), (75, 50))
        }

        self.RdEL_list = []
        

        for i in range(random.randint(1, 1)):
            if self.difficulty == "Easy":
                self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 2,1,1,2,2,1,1 ]) [0] #percentage (note lso change NextRdEL)
            elif self.difficulty == "Medium":
                self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 1, 6 , 0.5 , 0.5 , 1 , 0.5 ,0.5 ]) [0] #percentage (note lso change NextRdEL)
            elif self.difficulty == "Hard":
                self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 0.50, 8, 0.25, 0.25, 0.25, 0.50, 0.25 ]) [0] #percentage (note lso change NextRdEL)
            
            
            self.RdEL_list.append({"type": self.TheRdEL,
                                    "x": 1100 + (i * 50),
                                    "y": 400 - (i ),
                                    "rect": self.RdEL[self.TheRdEL].get_rect()
                                    })

            self.RdEL_list[-1]["rect"].topleft = (
                self.RdEL_list[-1]["x"],
                self.RdEL_list[-1]["y"]
            )

            self.RdEL_list[i]["rect"].inflate_ip( 0, +30)

#====================================================================

    def buttons (self):
        
            mouse_X, mouse_Y = pygame.mouse.get_pos()


            self.showbuttons = self.buttonslist[0]
            self.showbuttons2 = self.buttonslist[0]
            self.showbuttons3 = self.buttonslist[0]
            
            buttonA_currentkeybind = pygame.key.name(self.keyA_bind).upper()
            buttonB_currentkeybind = pygame.key.name(self.keyB_bind).upper()
            buttonC_currentkeybind = pygame.key.name(self.keyC_bind).upper()

            font = pygame.font.Font(None, 55)
            bUttonA_text = font.render(f"{ buttonA_currentkeybind }"  , True, "white")
            bUttonA_rect = bUttonA_text.get_rect(topright =
                                                (180+ 150, 600 - 40)
                                        )

            font = pygame.font.Font(None, 55)
            bUttonB_text = font.render(f"{ buttonB_currentkeybind }", True, "white")
            bUttonB_rect = bUttonB_text.get_rect(topright =
                                                (580+ 150, 600 - 40)
                                        )

            font = pygame.font.Font(None, 55)
            bUttonC_text = font.render(f"{ buttonC_currentkeybind }", True, "white")
            bUttonC_rect = bUttonC_text.get_rect(topright =
                                                (980+ 150, 600 - 40)
                                        )


            self.showbuttons_1 = self.showbuttons.get_rect(center = (180,600 ))
            self.showbuttons_2 = self.showbuttons2.get_rect(center = (580,600 ))
            self.showbuttons_3 = self.showbuttons3.get_rect(center = (980,600 ))

            #I figure inflate ip works here as I also used them in my obstacle and it works fine  12/12
            self.showbuttons_1.inflate_ip(30,30)
            self.showbuttons_2.inflate_ip(30,30)
            self.showbuttons_3.inflate_ip(30,30)

            
            mouse_alligned_button1 = self.showbuttons_1.collidepoint((mouse_X, mouse_Y))
            mouse_alligned_button2 = self.showbuttons_2.collidepoint((mouse_X, mouse_Y))
            mouse_alligned_button3 = self.showbuttons_3.collidepoint((mouse_X, mouse_Y))

            if mouse_alligned_button1 :
                self.showbuttons = self.buttonslist[1]
            elif mouse_alligned_button2 :
                self.showbuttons2 = self.buttonslist[1]
            elif mouse_alligned_button3 :
                self.showbuttons3 = self.buttonslist[1]


           
            a, b, c = self.optionsforquest

            #assign self.input on button press
            
            if (mouse_alligned_button1 and self.clicking and self.buttonpressed == 0) or self.keyA :
                self.input = a
                self.buttonpressed = 1
                self.keyA = False
                
            elif( mouse_alligned_button2 and self.clicking and self.buttonpressed == 0) or self.keyB :
                self.input = b
                self.buttonpressed = 2
                self.keyB = False
      
            elif (mouse_alligned_button3 and self.clicking and self.buttonpressed == 0) or self.keyC :
                self.input = c
                self.buttonpressed = 3
                self.keyC = False


            #button press anf if correct and incorrect chnge button image respectively
                
            if self.buttonpressed == 1:   
                if self.input == self.answerforquest :
                    print("correct")
                    
                    
                    self.showbuttons = self.buttonslist[2]
                elif self.input == None:
                    pass
                    
                else: 
                    print("inc")
                    self.showbuttons = self.buttonslist[3]
                    
            elif self.buttonpressed == 2: 
                if self.input == self.answerforquest :
                    print("correct")
                                        
                    self.showbuttons2 = self.buttonslist[2]
                elif self.input == None:
                    pass
                else: 
                    print("inc")
                    self.showbuttons2 = self.buttonslist[3]
                    
            elif self.buttonpressed == 3:
                if self.input == self.answerforquest :
                    print("correct")
                                        
                    self.showbuttons3 = self.buttonslist[2]
                elif self.input == None:
                    pass
                else: 
                    print("inc")
                    self.showbuttons3 = self.buttonslist[3]
                    

            if self.input == self.answerforquest and self.delayBetweenQuest == 0 :
                self.delayBetweenQuest = pygame.time.get_ticks()
                self.score += 1
                self.combo += 1
                self.correct = True

                
            elif self.input == None:
                
                pass

            
            
            if ((self.input != self.answerforquest and self.input is not None) or self.loselives) and not self.incorrect :
                
                self.delayBetweenQuest = pygame.time.get_ticks()
               

                if not self.shieldactive :
                    
                    self.lives -= 1
                    self.combo = 0
                    self.incorrect = True
                    self.livesfade = True 
                    self.livestime = 1
                    self.lives_y = 0

                else:
                    self.shieldactive = False
                    self.incorrect = False
                    self.input = None
                    
                self.loselives = False   

          

            if self.delayBetweenQuest != 0 : #delayy before nect question
                    elapsed = pygame.time.get_ticks() - self.delayBetweenQuest 
                    

                    if elapsed >= 1000 :
                            self.nextquest()

                            self.delayBetweenQuest = 0
                            elapsed = 0
            

            self.showbuttons = pygame.transform.scale(self.showbuttons, (300,200))
            self.showbuttons2 = pygame.transform.scale(self.showbuttons2, (300,200))
            self.showbuttons3 = pygame.transform.scale(self.showbuttons3, (300,200))

            self.display_surface.blit(self.showbuttons , self.showbuttons_1)
            self.display_surface.blit(self.showbuttons2 , self.showbuttons_2)
            self.display_surface.blit(self.showbuttons3 , self.showbuttons_3)

            self.display_surface.blit(bUttonA_text, bUttonA_rect)
            self.display_surface.blit(bUttonB_text, bUttonB_rect)
            self.display_surface.blit(bUttonC_text, bUttonC_rect)

    

            font = pygame.font.Font(None, 40)
            a = font.render(str(a), True, "Blue")
            a_rect = a.get_rect(center = (self.showbuttons_1.centerx - 0, self.showbuttons_1.centery + 20))
            self.display_surface.blit(a, a_rect)

            font = pygame.font.Font(None, 40)
            b = font.render(str(b), True, "Blue")
            b_rect = b.get_rect(center = (self.showbuttons_2.centerx - 0, self.showbuttons_2.centery + 20))
            self.display_surface.blit(b, b_rect)

            font = pygame.font.Font(None, 40)
            c = font.render(str(c), True, "Blue")
            c_rect = c.get_rect(center = (self.showbuttons_3.centerx - 0, self.showbuttons_3.centery + 20))
            self.display_surface.blit(c, c_rect)
                      
    def questionsfunc(self):

         
        if self.thequestion in self.questions_equations:
            image = self.questions_equations[self.thequestion]
        elif self.thequestion in self.questions_formulas:
            image = self.questions_formulas[self.thequestion]
        elif self.thequestion in self.questions_examples:
            image = self.questions_examples[self.thequestion]

        image =  pygame.transform.scale(image, (250,100))

        
        
        self.display_surface.blit(image, self.formula)
  
    def lose(self):
            
        clicking = False
        
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        clicking = True

        self.losetransparent_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        self.losetransparent_dark.fill ((40, 0, 0, 120))
        self.display_surface.blit(self.losetransparent_dark, (0,0))

        LOSEdow = pygame.image.load(os.path.join(BASE_DIR,'data', 'images', 'LoseDOW.png')).convert_alpha()
        LOSEdow = pygame.transform.scale(LOSEdow, (1000, 500))

        mouse_X, mouse_Y = pygame.mouse.get_pos()


        font = pygame.font.Font(None, 50)
        retry_text = font.render(f"Retry", True, "Red")
        retry_rect = retry_text.get_rect(center =
                                        (650,510)
                                    )

        font = pygame.font.Font(None, 50)
        continue_text = font.render(f"Continue - cost 10 lives", True, "Red")
        continue_rect = continue_text.get_rect(center =
                                        (650,470)
                                    )
           
        self.display_surface.blit( LOSEdow, (150,120))

        
        self.display_surface.blit (retry_text, retry_rect)

        if self.starcollected >= 10 :
            self.display_surface.blit (continue_text, continue_rect)
        
        mouse_alligned_retry = retry_rect.collidepoint((mouse_X, mouse_Y))    
        mouse_alligned_continue = continue_rect.collidepoint((mouse_X, mouse_Y))

        if mouse_alligned_retry and clicking == True :
                pygame.quit()
                game = Game ()
                game.run()        

        if mouse_alligned_continue and clicking == True:
                self.lives = 1
                self.starcollected -= 10
                self.losethegame = False
                self.state_lost = False
                self.nextquest()
                self.nextobstacle()

                with open("savefile.json", "r") as savedata :
                    data = json.load(savedata)

                data["STARS"] = self.starcollected

                with open("savefile.json", "w") as savedata :
                    json.dump(data, savedata , indent = 4)
              
                

        pygame.display.update()

    def countdown(self):
        font = pygame.font.Font(None, 900)
        three = font.render("3", True, "Blue")

        font = pygame.font.Font(None, 900)
        two = font.render("2", True, "Yellow")

        font = pygame.font.Font(None, 900)
        one = font.render("1", True, "Red")

        font = pygame.font.Font(None, 700)
        go = font.render("GOOO !", True, "Green")

        threebg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        threebg.fill ((0, 0, 100, 100))

        twobg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        twobg.fill ((255, 255, 0, 100))

        onebg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        onebg.fill ((100, 0, 0, 100))

        gobg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        gobg.fill ((0, 100, 0, 100))
               
        
        if self.countdowntimer != 0 : 
                self.elapsed = pygame.time.get_ticks() - self.countdowntimer 
                

        if self.elapsed < 2000 :
            self.display_surface.blit(threebg, (0,0))
            self.display_surface.blit(three, (WINDOW_WIDTH // 2 - 200, WINDOW_HEIGHT // 2 - 300))
            
        elif self.elapsed < 3000 :
            self.display_surface.blit(two, (WINDOW_WIDTH // 2 - 200, WINDOW_HEIGHT // 2  - 300 ))
            self.display_surface.blit(twobg, (0,0))
        elif self.elapsed < 4000 :
            self.display_surface.blit(one, (WINDOW_WIDTH // 2 - 200 , WINDOW_HEIGHT // 2  - 300 ))
            self.display_surface.blit(onebg, (0,0))
        elif self.elapsed < 5000 :
            self.display_surface.blit(go, (WINDOW_WIDTH // 2 - 600,  WINDOW_HEIGHT // 2  - 300))
            self.display_surface.blit(gobg, (0,0))
        elif self.elapsed < 5100 :
            self.start = True

    def answerseffect(self):


        if self.correct :
            self.correctbg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.correctbg.fill ((0, 100, 0, 70))
            self.display_surface.blit(self.correctbg, (0,10))
        if self.incorrect :
            self.incorrectbg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.incorrectbg.fill ((100, 0, 0, 70))
            self.display_surface.blit(self.incorrectbg, (0,10))
            
    def pausemenu(self):
        

        self.colorbutton = "white"

        
        self.colorbutton_resume = self.colorbutton
        self.colorbutton_settings = self.colorbutton
        self.colorbutton_reset = self.colorbutton
        self.colorbutton_return = self.colorbutton
        self.colorbutton_quit = self.colorbutton
        
        clicking = False
        returning = False 
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    clicking = True
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    clicking = False
            if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE :
                            returning = True
        if not self.settings_open :
        
            self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.pausebg_dark.fill ((0, 0, 0, 100))
            self.display_surface.blit(self.pausebg_dark, (0,0))

            menupause = pygame.Rect(0, 0, 400, 550)
            menupause.center = (
                    WINDOW_WIDTH // 2,
                    WINDOW_HEIGHT // 2
            )

            pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)

            mouse_X, mouse_Y = pygame.mouse.get_pos()
            

            font = pygame.font.Font(None, 90)
            resume_text = font.render(f"Resume", True, self.colorbutton_resume)
            resume_rect = resume_text.get_rect(center =
                                                (600,130)
                                        )

            font = pygame.font.Font(None, 90)
            settings_text = font.render(f"Settings", True, self.colorbutton_settings)
            settings_rect = settings_text.get_rect(center =
                                                (600,230)
                                        )
            
            font = pygame.font.Font(None, 100)
            return_text = font.render(f"Return", True, self.colorbutton_return)
            return_rect = return_text.get_rect(center =
                                                (600,430)
                                        )

            font = pygame.font.Font(None, 100)
            reset_text = font.render(f"Reset", True, self.colorbutton_reset)
            reset_rect = reset_text.get_rect(center =
                                                (600,330)
                                        )

            font = pygame.font.Font(None, 100)
            quit_text = font.render(f"Quit", True, self.colorbutton_quit)
            quit_rect = quit_text.get_rect(center =
                                                (600,530)
                                        )

            
            self.mouse_alligned_resume = resume_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_settings = settings_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_return = return_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_reset = reset_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_quit = quit_rect.collidepoint((mouse_X, mouse_Y))

            if self.mouse_alligned_resume:
                self.colorbutton_resume = "yellow"
            else:
                self.colorbutton_resume = self.colorbutton 

            if self.mouse_alligned_settings:
                self.colorbutton_settings = "yellow"
            else:
                self.colorbutton_settings = self.colorbutton 

            if self.mouse_alligned_return :
                self.colorbutton_return = "yellow"
            else:
                self.colorbutton_return = self.colorbutton

            if self.mouse_alligned_reset :
                self.colorbutton_reset = "yellow"
            else:
                self.colorbutton_reset = self.colorbutton

            if self.mouse_alligned_quit :
                self.colorbutton_quit = "yellow"
            else:
                self.colorbutton_quit = self.colorbutton 

            resume_text = font.render(f"Resume", True, self.colorbutton_resume)
            settings_text = font.render(f"Settings", True, self.colorbutton_settings)
            return_text = font.render(f"Return", True, self.colorbutton_return)
            reset_text = font.render(f"Reset", True, self.colorbutton_reset)
            quit_text = font.render(f"Quit", True, self.colorbutton_quit)

            self.display_surface.blit(resume_text, resume_rect)
            self.display_surface.blit(settings_text, settings_rect)
            self.display_surface.blit(return_text, return_rect)
            self.display_surface.blit(reset_text, reset_rect)
            self.display_surface.blit(quit_text, quit_rect)

#===============================SETTINGS==========================================================================
        def pausemenu_settings(self, clicking):
            

            def pausemenu_settings_difficulty(self, clicking):
                self.colorbutton = "white"
                                        
                self.colorbutton_Easy = self.colorbutton
                self.colorbutton_Medium = self.colorbutton
                self.colorbutton_Hard = self.colorbutton
                self.colorbutton_BackToSettings = self.colorbutton

                self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.pausebg_dark.fill ((0, 0, 0, 100))
                self.display_surface.blit(self.pausebg_dark, (0,0))

                menupause = pygame.Rect(0, 0, 400, 550)
                menupause.center = (
                        WINDOW_WIDTH // 2,
                        WINDOW_HEIGHT // 2
                )
        
                pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)
        
                mouse_X, mouse_Y = pygame.mouse.get_pos()

                font = pygame.font.Font(None, 100)
                Easy_text = font.render(f"Easy", True, self.colorbutton_Easy)
                Easy_rect = Easy_text.get_rect(center =
                                                    (670,330)
                                            )
        
                font = pygame.font.Font(None, 100)
                Medium_text = font.render(f"Medium", True, self.colorbutton_Medium)
                Medium_rect = Medium_text.get_rect(center =
                                                    (670,430)
                                            )
                
                font = pygame.font.Font(None, 100)
                Hard_text = font.render(f"Hard", True, self.colorbutton_Hard)
                Hard_rect = Hard_text.get_rect(center =
                                                    (670,530)
                                            )

                font = pygame.font.Font(None, 100)
                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)
                BackToSettings_rect = BackToSettings_text.get_rect(center =
                                                    (550,130)
                                            )

                self.mouse_alligned_Easy = Easy_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_Medium = Medium_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_Hard = Hard_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_BackToSettings = BackToSettings_rect.collidepoint((mouse_X, mouse_Y))

                if self.mouse_alligned_Easy or self.difficulty == "Easy":
                    self.colorbutton_Easy = "yellow"
                else:
                    self.colorbutton_Easy = "White" 
        
                if self.mouse_alligned_Medium or self.difficulty == "Medium":
                    self.colorbutton_Medium = "yellow"
                else:
                    self.colorbutton_Medium = "White" 
        
                if self.mouse_alligned_Hard or self.difficulty == "Hard" :
                    self.colorbutton_Hard = "yellow"
                else:
                    self.colorbutton_Hard = "White"
        
                if self.mouse_alligned_BackToSettings :
                    self.colorbutton_BackToSettings = "yellow"
                else:
                    self.colorbutton_BackToSettings = "White"

                Easy_text = font.render(f"Easy", True, self.colorbutton_Easy)
                Medium_text = font.render(f"Medium", True, self.colorbutton_Medium)
                Hard_text = font.render(f"Hard", True, self.colorbutton_Hard)
                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)

                self.display_surface.blit(Easy_text, Easy_rect)
                self.display_surface.blit(Medium_text, Medium_rect)
                self.display_surface.blit(Hard_text, Hard_rect)
                self.display_surface.blit(BackToSettings_text, BackToSettings_rect)

                if self.mouse_alligned_BackToSettings and clicking == True :
                    self.settings_difficulty_open = False
                    clicking = False
                     

                if self.mouse_alligned_Easy and clicking == True:
                    self.difficulty = "Easy"
                if self.mouse_alligned_Medium and clicking == True:
                    self.difficulty = "Medium"
                if self.mouse_alligned_Hard and clicking == True:
                    self.difficulty = "Hard"

            def pausemenu_settings_music(self, clicking):
                self.colorbutton = "white"

                self.colorbutton_background_sound = self.colorbutton
                self.colorbutton_BackToSettings = self.colorbutton

                self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.pausebg_dark.fill ((0, 0, 0, 100))
                self.display_surface.blit(self.pausebg_dark, (0,0))
        
                menupause = pygame.Rect(0, 0, 400, 550)
                menupause.center = (
                        WINDOW_WIDTH // 2,
                        WINDOW_HEIGHT // 2
                )
        
                pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)
        
                mouse_X, mouse_Y = pygame.mouse.get_pos()

                font = pygame.font.Font(None, 50)
                background_sound_text = font.render(f"BackgroundSound", True, self.colorbutton_background_sound)
                background_sound_rect = background_sound_text.get_rect(center =
                                                    (600,230)
                                                        )

                font = pygame.font.Font(None, 50)
                mutesound_text = font.render("Mute", True, "Green")
                mutesound_rect = mutesound_text.get_rect(center =
                                                    (630,280)
                                                        )

                font = pygame.font.Font(None, 50)
                unmutesound_text = font.render("Unmute", True, "Red")
                unmutesound_rect = unmutesound_text.get_rect(center =
                                                    (630,280)
                                                        )
                

                font = pygame.font.Font(None, 100)
                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)
                BackToSettings_rect = BackToSettings_text.get_rect(center =
                                                    (550,130)
                                            )

                self.mouse_alligned_BackToSettings = BackToSettings_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_background_sound = background_sound_rect.collidepoint((mouse_X, mouse_Y))

                self.mouse_alligned_mutesound = mutesound_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_unmutesound = unmutesound_rect.collidepoint((mouse_X, mouse_Y))

                if self.mouse_alligned_BackToSettings :
                    self.colorbutton_BackToSettings = "yellow"
                else:
                    self.colorbutton_BackToSettings = "White"


                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)

                font = pygame.font.Font(None, 50)
                background_sound_text = font.render(f"Background Sound", True, self.colorbutton_background_sound)

                self.display_surface.blit(BackToSettings_text, BackToSettings_rect)
                self.display_surface.blit(background_sound_text, background_sound_rect)

                if not self.mutesound :
                    self.display_surface.blit(mutesound_text, mutesound_rect)
                else:
                    self.display_surface.blit(unmutesound_text, unmutesound_rect)

                if self.mouse_alligned_BackToSettings and clicking == True :
                    self.settings_music_open = False
                    clicking = False

                if self.mouse_alligned_mutesound and clicking == True and not self.mutesound :
                    pygame.mixer.music.pause()
                    self.mutesound = True
                    clicking = False
                if self.mouse_alligned_unmutesound and clicking == True and self.mutesound :
                    pygame.mixer.music.unpause()
                    self.mutesound = False
                    clicking = False

            def pausemenu_settings_setkeybinds(self, clicking):
                self.colorbutton = "white"
               

                self.setkeybindA_text_color = self.colorbutton 
                self.setkeybindB_text_color = self.colorbutton 
                self.setkeybindC_text_color = self.colorbutton 

                self.colorbutton_BackToSettings = self.colorbutton

                self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.pausebg_dark.fill ((0, 0, 0, 100))
                self.display_surface.blit(self.pausebg_dark, (0,0))
        
                menupause = pygame.Rect(0, 0, 400, 550)
                menupause.center = (
                        WINDOW_WIDTH // 2,
                        WINDOW_HEIGHT // 2
                )
        
                pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)

                mouse_X, mouse_Y = pygame.mouse.get_pos()

                font = pygame.font.Font(None, 100)
                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)
                BackToSettings_rect = BackToSettings_text.get_rect(center =
                                                    (550,130)
                                            )

                buttonA_currentkeybind = pygame.key.name(self.keyA_bind).upper()
                buttonB_currentkeybind = pygame.key.name(self.keyB_bind).upper()
                buttonC_currentkeybind = pygame.key.name(self.keyC_bind).upper()

                font = pygame.font.Font(None, 75)
                setkeybindA_text = font.render(f"Button A = { buttonA_currentkeybind }"  , True, self.setkeybindA_text_color)
                setkeybindA_rect = setkeybindA_text.get_rect(center =
                                                    (600,230)
                                            )

                font = pygame.font.Font(None, 75)
                setkeybindB_text = font.render(f"Button B = { buttonB_currentkeybind }", True, self.setkeybindB_text_color)
                setkeybindB_rect = setkeybindB_text.get_rect(center =
                                                    (600,330)
                                            )

                font = pygame.font.Font(None, 75)
                setkeybindC_text = font.render(f"Button C = { buttonC_currentkeybind }", True, self.setkeybindC_text_color)
                setkeybindC_rect = setkeybindC_text.get_rect(center =
                                                    (600,430)
                                            )



                self.mouse_alligned_BackToSettings = BackToSettings_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_setkeybindA = setkeybindA_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_setkeybindB = setkeybindB_rect.collidepoint((mouse_X, mouse_Y))
                self.mouse_alligned_setkeybindC = setkeybindC_rect.collidepoint((mouse_X, mouse_Y))

                if self.mouse_alligned_BackToSettings :
                    self.colorbutton_BackToSettings = "yellow"
                else:
                    self.colorbutton_BackToSettings = "White"

                if self.mouse_alligned_setkeybindA and clicking:
                    self.changingkeyA = True
                if self.changingkeyA: 
                    self.setkeybindA_text_color = "yellow"
                else:
                    self.setkeybindA_text_color = "white"

                if self.mouse_alligned_setkeybindB and clicking:
                    self.changingkeyB = True
                if self.changingkeyB: 
                    self.setkeybindB_text_color = "yellow"
                else:
                    self.setkeybindB_text_color = "white"

                if self.mouse_alligned_setkeybindC and clicking:
                    self.changingkeyC = True
                if self.changingkeyC: 
                    self.setkeybindC_text_color = "yellow"
                else:
                    self.setkeybindC_text_color = "white"
                    
                

                BackToSettings_text = font.render(f"Back", True, self.colorbutton_BackToSettings)
                setkeybindA_text = font.render(f"Button A = { buttonA_currentkeybind }", True, self.setkeybindA_text_color)
                setkeybindB_text = font.render(f"Button B = { buttonB_currentkeybind }", True, self.setkeybindB_text_color)
                setkeybindC_text = font.render(f"Button C = { buttonC_currentkeybind }", True, self.setkeybindC_text_color)

                self.display_surface.blit(BackToSettings_text, BackToSettings_rect)
                self.display_surface.blit(setkeybindA_text, setkeybindA_rect)
                self.display_surface.blit(setkeybindB_text, setkeybindB_rect)
                self.display_surface.blit(setkeybindC_text, setkeybindC_rect)




                #====== if condtions =======================


                if self.mouse_alligned_BackToSettings and clicking == True :
                        self.settings_setkeybinds_open = False
                        clicking = False

                


                

            self.colorbutton = "white"
           
            self.colorbutton_Music = self.colorbutton
            self.colorbutton_difficulty = self.colorbutton
            self.colorbutton_Back = self.colorbutton
            self.colorbutton_keybinds = self.colorbutton
            self.colorbutton_hitboxON = "green"
            self.colorbutton_hitboxOFF = "red"
            

            self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.pausebg_dark.fill ((0, 0, 0, 100))
            self.display_surface.blit(self.pausebg_dark, (0,0))
    
            menupause = pygame.Rect(0, 0, 400, 550)
            menupause.center = (
                    WINDOW_WIDTH // 2,
                    WINDOW_HEIGHT // 2
            )
    
            pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)
    
            mouse_X, mouse_Y = pygame.mouse.get_pos()
            
    
            

            font = pygame.font.Font(None, 100)
            Music_text = font.render(f"Music", True, self.colorbutton_Music)
            Music_rect = Music_text.get_rect(center =
                                                (630,230)
                                                    )
            
            font = pygame.font.Font(None, 75)
            difficulty_settings_text = font.render(f"Difficulty", True, self.colorbutton_difficulty)
            difficulty_settings_rect = difficulty_settings_text.get_rect(center =
                                                (600,330)
                                                    )

            font = pygame.font.Font(None, 70 )
            keybinds_text = font.render(f"Set Keybinds", True, self.colorbutton_difficulty)
            keybinds_rect = keybinds_text.get_rect(center =
                                                (610,430)
                                                    )

            font = pygame.font.Font(None, 80)
            hitbox_on_text = font.render(f"Hitbox_ON", True, self.colorbutton_hitboxON)
            hitbox_on_rect = hitbox_on_text.get_rect(center =
                                                (610,530)
                                                    )

            font = pygame.font.Font(None, 80)
            hitbox_off_text = font.render(f"Hitbox_OFF", True, self.colorbutton_hitboxOFF)
            hitbox_off_rect = hitbox_off_text.get_rect(center =
                                                (610,530)
                                                    )
    
            font = pygame.font.Font(None, 100)
            Back_text = font.render(f"Back", True, self.colorbutton_Back)
            Back_rect = Back_text.get_rect(center =
                                                (550,130)
                                        )
    
    
        
            self.mouse_alligned_Back = Back_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_Music = Music_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_difficulty_settings = difficulty_settings_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_keybinds = keybinds_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_hitbox_on = hitbox_on_rect.collidepoint((mouse_X, mouse_Y))
            self.mouse_alligned_hitbox_off = hitbox_off_rect.collidepoint((mouse_X, mouse_Y))
            
            if self.mouse_alligned_Back :
                self.colorbutton_Back = "yellow"
            else:
                self.colorbutton_Back = "White"

            if self.mouse_alligned_difficulty_settings :
                self.colorbutton_difficulty = "yellow"
            else:
                self.colorbutton_difficulty = "white"

            if self.mouse_alligned_Music :
                self.colorbutton_Music = "yellow"
            else:
                self.colorbutton_Music = "white"

            if self.mouse_alligned_keybinds :
                self.colorbutton_keybinds = "yellow"
            else:
                self.colorbutton_keybinds = "white"

            

            

    
            Back_text = font.render(f"Back", True, self.colorbutton_Back)
            Music_text = font.render(f"Music", True, self.colorbutton_Music)
            difficulty_settings_text = font.render(f"Difficulty", True, self.colorbutton_difficulty)
            hitbox_on_text = font.render(f"Hitbox_ON", True, self.colorbutton_hitboxON)
            hitbox_off_text = font.render(f"Hitbox_OFF", True, self.colorbutton_hitboxOFF)
                

            font = pygame.font.Font(None, 75 )
            keybinds_text = font.render(f"Set Keybinds", True, self.colorbutton_keybinds)
           
    
            self.display_surface.blit(Back_text, Back_rect)
            self.display_surface.blit(Music_text, Music_rect)
            self.display_surface.blit(difficulty_settings_text, difficulty_settings_rect)
            self.display_surface.blit(keybinds_text, keybinds_rect)

            if self.toggle_hitbox :
                self.display_surface.blit(hitbox_on_text, hitbox_on_rect)
            else:
                self.display_surface.blit(hitbox_off_text, hitbox_off_rect)


            if self.mouse_alligned_Back and clicking == True and not self.settings_difficulty_open                  and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open:
                self.settings_open = False
                clicking = False
                

            if self.mouse_alligned_difficulty_settings and clicking == True and not self.settings_difficulty_open   and not self.settings_difficulty_open and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open:
                self.settings_difficulty_open = True
                clicking = False

            if self.mouse_alligned_Music and clicking == True and not self.settings_music_open                      and not self.settings_difficulty_open and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open  :
                self.settings_music_open = True
                clicking = False

            if self.mouse_alligned_keybinds and clicking == True and not self.settings_setkeybinds_open             and not self.settings_difficulty_open and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open :
                self.settings_setkeybinds_open = True
                clicking = False

            if self.mouse_alligned_hitbox_on and clicking == True and self.toggle_hitbox                            and not self.settings_difficulty_open and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open:
                self.toggle_hitbox = False
                clicking = False

            if self.mouse_alligned_hitbox_off and clicking == True and not self.toggle_hitbox                       and not self.settings_difficulty_open and not self.settings_music_open and not self.settings_difficulty_open and not self.settings_setkeybinds_open:
                self.toggle_hitbox = True
                clicking = False

            if self.settings_difficulty_open:
                pausemenu_settings_difficulty(self, clicking)
            if self.settings_music_open:
                pausemenu_settings_music(self, clicking)
            if self.settings_setkeybinds_open:
                pausemenu_settings_setkeybinds(self, clicking)


            with open("savefile.json", "r") as savedata :
                data = json.load(savedata)

            data["DIFFICULTY"] = self.difficulty
            data["MUTE_SOUND"] = self.mutesound
            data["HITBOX_ON"] = self.toggle_hitbox
            data["ButtonA"] = self.keyA_bind
            data["ButtonB"] = self.keyB_bind
            data["ButtonC"] = self.keyC_bind
            
            with open("savefile.json", "w") as savedata :
                json.dump(data, savedata , indent = 4)

                
                 
     #============IF conditions====================================
        
        if self.mouse_alligned_resume and clicking == True or returning:
            self.pause = False
        if self.mouse_alligned_settings and clicking == True and not self.settings_open :
            self.settings_open = True
            clicking = False
            
        if self.mouse_alligned_reset and clicking == True :
            pygame.quit()
            game = Game ()
            game.run() 
            self.pause = False
        if self.mouse_alligned_return and clicking == True  :
            self.running = False
            from main import Menu
            menu = Menu()
            menu.runmenu()  

            pygame.quit()    
        if self.mouse_alligned_quit and clicking == True :
            
            self.running = False
            pygame.quit()
            sys.exit(1)

        
        if self.settings_open:
            pausemenu_settings(self, clicking)
        

    def loadingobstacle(self):
        
        image = self.obstacle[self.theobstacle]

        self.display_surface.blit(image, (self.obstacle_pos))

    def loadingRdEL(self):
        for RdEL in self.RdEL_list:    
            image = self.RdEL[RdEL["type"]]
        
            self.display_surface.blit(image, (RdEL["x"] - 40, RdEL["y"] + 50))


    def questmovement(self):

        target = pygame.math.Vector2(self.player.rect.center)
        questpos = pygame.math.Vector2(self.formula)
        newquestpos = pygame.math.Vector2(self.formula)
        min_d = 50
        

        distance = questpos.distance_to(target)

        

        if not self.state_lost and not self.input == self.answerforquest and self.input != self.answerforquest and self.input == None  and not self.delayBetweenQuest != 0: 

            if distance > min_d :
                    direction = (target - questpos)/ distance 

                    newquestpos = questpos + direction * self.questspeed

                    self.formula = newquestpos 
        if distance <= min_d and not self.incorrect :
                self.combo = 0
                if self.shieldactive:
                    self.shieldactive = False
                    self.incorrect = False
                    self.loselives = False
                    self.nextquest()
                else:
                    self.loselives = True
                    self.delayBetweenQuest = pygame.time.get_ticks()

   
        else:
                pass

    def obstaclemovement(self):
        target = pygame.math.Vector2(self.obstacle_ENDpos)
        obstaclepos = pygame.math.Vector2(self.obstacle_pos)
        min_d = 5
        

        distance = obstaclepos.distance_to(target)

        if self.toggle_hitbox:
            pygame.draw.rect(self.display_surface, (255,0,0), self.obstaclerect, 2) 

        if not self.state_lost and not self.pause: 

            if distance > min_d :
                        direction = (target - obstaclepos)/ distance 

                        newobstaclepos = obstaclepos + direction * self.obstaclespeed 

                        self.obstacle_pos = newobstaclepos 

                        self.obstaclerect.topleft = (self.obstacle_pos[0] + 10, self.obstacle_pos[1] + 30)

        if distance <= min_d and not self.incorrect :              
            self.nextobstacle()           
        if self.obstaclerect.colliderect(self.player.rect) and not self.incorrect:
            self.combo = 0
            if not self.shieldactive  :
                self.delayBetweenobj = pygame.time.get_ticks()               
                self.lives -= 1
                self.incorrect = True
                self.livesfade = True 
                self.livestime = 1
                self.lives_y = 0

            else:
                self.shieldactive = False
                self.incorrect = False
                self.nextobstacle()
             
         

        if self.delayBetweenobj != 0 : #delayy before nect question
            elapsed = pygame.time.get_ticks() - self.delayBetweenobj 

            if elapsed >= 1000 :
              
                self.delayBetweenobj = 0
                elapsed = 0
                self.nextobstacle()

        else:
                pass

    def RdELmovement(self):

        for RdEL in self.RdEL_list:
            target = pygame.math.Vector2(self.RdEL_ENDpos)

            RdELpos = pygame.math.Vector2(
                RdEL["x"],
                RdEL["y"]

            )
            min_d = 5
            

            distanced = RdELpos.distance_to(target)

            if self.toggle_hitbox:
                pygame.draw.rect(self.display_surface, (255,0,0), RdEL["rect"], 2) 

            if not self.state_lost and not self.pause: 

                if distanced > min_d :
                            direction = (target - RdELpos)/ distanced 

                            newRdELpos = RdELpos + direction * self.RdELspeed

                            RdEL["x"] = newRdELpos[0]
                            RdEL["y"] = newRdELpos[1]

                            RdEL["rect"].topleft = (RdEL["x"] - 40, RdEL["y"] + 50)

            if distanced <= min_d  :              
                self.nextRdEL(RdEL)  

            if RdEL["rect"].colliderect(self.player.rect):
                self.textRdEL(RdEL)

                if RdEL["type"] == "star":
                    self.starcollection()
                    self.starsfade = True 
                    self.starstime = 1
                    self.stars_y = 0
                    with open("savefile.json", "r") as savedata :
                        data = json.load(savedata)

                    data["STARS"] = self.starcollected

                    with open("savefile.json", "w") as savedata :
                        json.dump(data, savedata , indent = 4)

                elif RdEL["type"] == "lives":
                    self.lives += 1
                    self.livesgainfade = True
                    self.livesgaintime =  1
                    self.livesgain_y = 0

                elif RdEL["type"] == "2xStar":
                    self.doubledstars = True
                    self.doublestarduration = pygame.time.get_ticks()

                elif RdEL["type"] == "Slow":
                    self.slowtime = True
                    self.slowtimeduration = pygame.time.get_ticks()
                elif RdEL["type"] == "Shield":
                    self.shieldactive = True
                    self.shieldduration = pygame.time.get_ticks()
                elif RdEL["type"] == "Blackheart" :
                    self.losethegame = True
                elif RdEL["type"] == "Goldheart" :
                    self.lives += 2
                    self.livesgainfade2 = True 
                    self.livesgaintime2 =  1
        
                self.nextRdEL(RdEL)


    def nextquest(self):
        self.setup()
        self.formula = (self.richard.rect.x, self.richard.rect.y)

        self.correct = False
        self.incorrect = False

         
        self.buttonpressed = 0
        self.input = None
        
        self.loselives = False
    
        self.questionsfunc()

    def nextRdEL(self, RdEL):
        if self.difficulty == "Easy":
            self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 2,1,1,2,2,1,1 ]) [0] #percentage (note lso change NextRdEL)
        elif self.difficulty == "Medium":
            self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 1, 6 , 0.5 , 0.5 , 1 , 0.5 ,0.5 ]) [0] #percentage (note lso change NextRdEL)
        elif self.difficulty == "Hard":
            self.TheRdEL = random.choices(list(self.RdEL.keys()), weights = [ 0.50, 8, 0.25, 0.25, 0.25, 0.50, 0.25 ]) [0] #percentage (note lso change NextRdEL)
                    
        RdEL["type"] = self.TheRdEL #use the new element fro the line above
            
        RdEL["x"] = 1300 # for setting pos bck
        RdEL["y"] = 370
        
        self.RdELspeed = 10

        
        RdEL["rect"] = self.RdEL[RdEL['type']].get_rect()
        RdEL["rect"].inflate_ip(0, +30)

        RdEL["rect"].topleft = (RdEL["x"], RdEL["y"] )
            
        self.loadingRdEL()    
        
    def nextobstacle(self):
        if self.difficulty == "Easy" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [1,1,8]) [0] #random obsta

        elif self.difficulty == "Medium" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [2,2,6]) [0] #random obsta

        elif self.difficulty == "Hard" :
            self.theobstacle = random.choices(list(self.obstacle.keys()), weights = [3,3,4]) [0] #random obsta
    
        self.obstacle_pos = (1300, 400)
        self.obstacle_ENDpos = (-200, 400)

        self.incorrect = False
        
        self.obstaclespeed = 15

        image = self.obstacle[self.theobstacle]
    
        self.loadingobstacle()

        
        self.obstaclerect = self.obstacle[self.theobstacle].get_rect()
        self.obstaclerect.topleft = (self.obstacle_pos[0] + 10, self.obstacle_pos[1] + 30)

        self.obstaclerect.inflate_ip(-40, -50)


    def difficultyGAME(self):
        if self.difficulty == "Easy":
            self.questspeed = 5
            self.RdELspeed = 10
            self.obstaclespeed = 15
        if self.difficulty == "Medium":
            self.questspeed = 10
            self.RdELspeed = 7
            self.obstaclespeed = 20
        if self.difficulty == "Hard":
            self.questspeed = 15
            self.RdELspeed = 3
            self.obstaclespeed = 25
        

    def starcollection(self ):

        if self.doubledstars :
            self.starcollected += 2
        else :
            self.starcollected += 1

    def slowdowntime(self):

        if self.slowtime:
            self.slowtime_effect = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.slowtime_effect.fill ((0, 0, 10, 100))
            self.display_surface.blit(self.slowtime_effect, (0,0))
            self.questspeed = 3
            self.RdELspeed = 5
            self.obstaclespeed = 5

            self.player.gravity = 0.5
            self.player.jumpheight = -15
           
        
        else:
            self.difficultyGAME()

            self.player.gravity = 2
            self.player.jumpheight = -25

    def combotext(self):
        if self.combo > self.lastcombo:
            if self.combo >= 2 :

                self.combofade = True 
                self.combotime = 1.5
                self.combo_y = 500

        self.lastcombo = self.combo

    def textRdEL(self, RdEL):
                
        self.RdEL_textfade = True 
        self.RdEL_texttime = 2
        self.RdEL_text_y = 100
        if RdEL["type"] == "2xStar":
            self.receivedRdEL = "2x stars"
            self.receivedRdEL_duration = "20s"
            self.receivedRdEL_color = "Yellow"
        elif RdEL["type"] == "Slow":
            self.receivedRdEL = "Slow Time"
            self.receivedRdEL_duration = "10s"
            self.receivedRdEL_color = "Gray"
        elif RdEL["type"] == "Shield":
            self.receivedRdEL = "Shield"
            self.receivedRdEL_duration = "15s"
            self.receivedRdEL_color = "Green"
        else:
            self.receivedRdEL = "None"
            self.receivedRdEL_duration = "None"
            self.RdEL_textfade = False
            self.RdEL_texttime = 0
            self.RdEL_text_y = 250
        

         
#==================================MAIN======================================================================================================

    def run (self): 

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
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE :
                            self.pause = True

                    if self.changingkeyA:
                        self.keyA_bind = event.key
                        self.changingkeyA = False
                    if self.changingkeyB:
                        self.keyB_bind = event.key
                        self.changingkeyB = False
                    if self.changingkeyC:
                        self.keyC_bind = event.key
                        self.changingkeyC = False
                   

                    #key bindigs
                    if event.key == self.keyA_bind :
                            self.keyA = True
                    if event.key == self.keyB_bind :
                            self.keyB = True
                    if event.key == self.keyC_bind :
                            self.keyC = True


                
               
                    if event.key == pygame.K_SPACE :
                        self.player.jumping()
                

            dt = self.clock.tick() / 1000 #clock--------------------------------------
          

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            if not self.state_lost and not self.pause and self.start :
                self.time += dt * 2
                
            font = pygame.font.Font(None, 50)
            timer = font.render(f"Score: {int(self.score)}", True, "white")

            
                       

            font = pygame.font.Font(None, 38)
            highesttimer = font.render(f"HighScore: {int(self.highscore)}", True, "white")

            if self.highscore <= self.score :
                self.highscore = self.score
                with open("savefile.json", "r") as savedata :
                    data = json.load(savedata)

                data["HIGH_SCORE"] = self.score

                with open("savefile.json", "w") as savedata :
                    json.dump(data, savedata , indent = 4)

            if self.lives <= 0 :
                self.losethegame = True

            if self.losethegame:
                self.state_lost = True
                

            font = pygame.font.Font(None, 50)
            star = font.render(f"Star: {int(self.starcollected)}", True, "Yellow")

            font = pygame.font.Font(None, 50)
            lives = font.render(f"Lives: {int(self.lives)}", True, "Red")

            font = pygame.font.Font(None, 55)
            book = font.render("Book", True, "Green")
            book_rect = book.get_rect (
                  center = (60,90))

            book_rect = book_rect.inflate(40,80)


            self.display_surface.blit(self.bg, (0,0))
            self.display_surface.blit(self.midg, (0,100))
            self.display_surface.blit(self.foreg, (0,0))
            self.answerseffect()
            self.display_surface.blit(self.ui, (0,0))

            #basic scores
            self.display_surface.blit(lives, ( 270,30))
            self.display_surface.blit(book, (15,100))
            self.display_surface.blit(timer, ( 550,30))
            self.display_surface.blit(highesttimer, ( 800,30))
            self.display_surface.blit(star, ( 1105,30))

            
            self.display_surface.blit(self.player.image, self.player.rect)
            self.display_surface.blit(self.richard.image, self.richard.rect)

            mouse_alligned_book = book_rect.collidepoint((mouse_X, mouse_Y))

            if mouse_alligned_book and self.clicking :
                from book import Book
                pygame.quit()
                book = Book()
                book.book()

            
#==================FADING TEXT =======================================================================================================               

            #fading text for lives    
            if self.livestime > 0 :

                self.livestime -= dt

                font = pygame.font.Font(None, 50)
                lives = font.render("Lives: -1", True, "Red")

                lives.set_alpha(int(255 * (self.livestime)))

                self.display_surface.blit(lives, (270, self.lives_y) )

             #fading text for livesgain   
            if self.livesgaintime > 0 :

                self.livesgaintime -= dt

                font = pygame.font.Font(None, 50)
                livesg = font.render("Lives: +1", True, "Red")

                livesg.set_alpha(int(255 * (self.livesgaintime)))

                self.display_surface.blit(livesg, (270, self.lives_y) )

            #double lives gain
            if self.livesgaintime2 > 0 :
            
                self.livesgaintime2 -= dt

                font = pygame.font.Font(None, 50)
                livesg2 = font.render("Lives: +2", True, "Red")

                livesg2.set_alpha(int(255 * (self.livesgaintime2)))

                self.display_surface.blit(livesg2, (270, self.lives_y) )

            #fading text for stars    
            if self.starstime > 0 :

                self.starstime -= dt

                font = pygame.font.Font(None, 50)

                if self.doubledstars:
                    stars = font.render("stars +2", True, "Yellow")
                else:
                    stars = font.render("stars +1", True, "Yellow")

                stars.set_alpha(int(255 * (self.starstime)))

                self.display_surface.blit(stars, (1105, self.stars_y) )

            #fading text for combo  
            if self.combotime > 0 :
    
                self.combotime -= dt
    
                font = pygame.font.Font(None, 70)
                combo_Text = font.render(f"{int(self.combo)}x COMBOO ", True, "Yellow")
    
                combo_Text.set_alpha(int(255 * (self.combotime)))
    
                self.display_surface.blit(combo_Text, (900, self.combo_y)) 

            if self.RdEL_texttime > 0 :
                
                self.RdEL_texttime -= dt
    
                font = pygame.font.Font(None, 80)
                RdEL_texttime = font.render(f"Gained {self.receivedRdEL}[{self.receivedRdEL_duration}] " , True,  self.receivedRdEL_color)
    
                RdEL_texttime.set_alpha(int(255 * (self.RdEL_texttime)))
    
                self.display_surface.blit(RdEL_texttime, (700, self.RdEL_text_y))

            self.countdown()
            self.difficultyGAME()

        

#=================ELAPSE============================================================================================================

            if self.doublestarduration != 0  and not self.pause : #delayy before 2xstar ruj out
                self.doublestarelapsed += dt * 1000
                
                if self.doublestarelapsed >= 20000 :
                    self.doubledstars = False
                    self.doublestarduration = 0


            if self.slowtimeduration != 0  and not self.pause : #delayy before slowtime ruj out
                self.slowtimelapsed  += dt * 1000
                
                if self.slowtimelapsed >= 10000 :
                    self.slowtime = False
                    self.slowtimeduration = 0

            if self.shieldduration != 0  and not self.pause : #delayy before slowtime ruj out
                self.shieldelapse += dt * 1000 
                
                if self.shieldelapse >= 15000 :
                    self.shieldactive = False
                    self.shieldduration = 0



#================== Duartion =======================================================================================================  
        

            if self.doubledstars  : #2xstar cooldown bar

                self.doublestars_effect = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.doublestars_effect.fill ((50, 50, 0, 100))
                self.display_surface.blit(self.doublestars_effect, (0,0))

                for RdEL in self.RdEL_list:    
                    image = self.RdEL["2xStar"]
                    image = pygame.transform.scale(image,(60, 50))
                
                    self.display_surface.blit(image, (7, 230))

                DoubleStarBar_width = 60
                DoubleStarBar_height = 13
                duration = 20000 - self.doublestarelapsed
                fill_ratio = duration / 20000
                fill_width = int(DoubleStarBar_width * fill_ratio)


                DoubleStarBar_bg_rect = pygame.Rect(7,280, DoubleStarBar_width, DoubleStarBar_height)
                pygame.draw.rect(self.display_surface, (50, 50, 50), DoubleStarBar_bg_rect, border_radius = 4)

                if fill_width > 0 :
                        fill_rect = pygame.Rect(7,280, fill_width, DoubleStarBar_height)
                        pygame.draw.rect(self.display_surface, (0,191,255), fill_rect, border_radius = 4)

                pygame.draw.rect(self.display_surface, (255, 255, 255), DoubleStarBar_bg_rect, width=2, border_radius=4)



            if self.slowtime : #slowtime cooldown bar
                for RdEL in self.RdEL_list:    
                    image = self.RdEL["Slow"]
                    image = pygame.transform.scale(image,(60, 50))
                
                    self.display_surface.blit(image, (7, 310))

                SlowTIMEBar_width = 60
                SlowTIMEBar_height = 13
                duration = 10000 - self.slowtimelapsed
                fill_ratio = duration / 10000
                fill_width = int(SlowTIMEBar_width * fill_ratio)


                SlowTIMEBar_bg_rect = pygame.Rect(7,365, SlowTIMEBar_width, SlowTIMEBar_height)
                pygame.draw.rect(self.display_surface, (50, 50, 50), SlowTIMEBar_bg_rect, border_radius = 4)

                if fill_width > 0 :
                        fill_rect = pygame.Rect(7,365, fill_width, SlowTIMEBar_height)
                        pygame.draw.rect(self.display_surface, (0,191,255), fill_rect, border_radius = 4)

                pygame.draw.rect(self.display_surface, (255, 255, 255), SlowTIMEBar_bg_rect, width=2, border_radius=4)


            if self.shieldactive : #shield cooldown bar
                self.shieldeffect_effect = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.shieldeffect_effect.fill ((0, 50, 0, 100))
                self.display_surface.blit(self.shieldeffect_effect, (0,0))


                for RdEL in self.RdEL_list:    
                    image = self.RdEL["Shield"]
                    image = pygame.transform.scale(image,(60, 50))
                
                    self.display_surface.blit(image, (7, 400))

                    image = pygame.transform.scale(image,(100, 100))
                    self.display_surface.blit(image, (self.player.rect.x + 65 , self.player.rect.y))

                shieldBar_width = 60
                shieldBar_height = 13
                duration = 15000 - self.shieldelapse
                fill_ratio = duration / 15000
                fill_width = int(shieldBar_width * fill_ratio)


                shieldBar_bg_rect = pygame.Rect(7,445, shieldBar_width, shieldBar_height)
                pygame.draw.rect(self.display_surface, (50, 50, 50), shieldBar_bg_rect, border_radius = 4)

                if fill_width > 0 :
                        fill_rect = pygame.Rect(7,445, fill_width, shieldBar_height)
                        pygame.draw.rect(self.display_surface, (0,191,255), fill_rect, border_radius = 4)

                pygame.draw.rect(self.display_surface, (255, 255, 255), shieldBar_bg_rect, width=2, border_radius=4)
            

           
#================================================================================================================================            

            if  self.start and not self.state_lost and not self.pause and not self.mutesound:
                if not pygame.mixer.music.get_busy():
                    pygame.mixer.music.play(-1)
                 
            if self.pause or self.state_lost or self.mutesound:
                pygame.mixer.music.pause()
            else:
                pygame.mixer.music.unpause()

            if not self.state_lost and not self.pause and self.start:
                

                
                self.slowdowntime()

                self.player.update(dt)
                self.buttons()
                self.questmovement()
                self.questionsfunc()
                self.obstaclemovement()
                self.loadingobstacle()

                self.combotext()
   
                
                
                self.loadingRdEL()
                self.RdELmovement()
                
                
                
            elif self.state_lost:
                self.lose()
            elif self.pause:
                self.pausemenu()
                

            
            pygame.display.update()


game = Game ()
game.run()     
pygame.quit()     