from config import *
import random


class Practice():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Practice")
        self.display_surface.fill ((15, 25, 60))

        self.delayBetweenQuest = 0
        self.buttonpressed = 0
        self.input = None
        self.clicking = False

        self.formula = (210,100)

        self.setup()

        

    def setup(self):

        self.bg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'images', 'practicebg.png' )).convert_alpha()
        self.bg = pygame.transform.scale(self.bg, ( WINDOW_WIDTH, WINDOW_HEIGHT))
        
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

    def questionsfunc(self):
         
        if self.thequestion in self.questions_equations:
            image = self.questions_equations[self.thequestion]
        elif self.thequestion in self.questions_formulas:
            image = self.questions_formulas[self.thequestion]
        elif self.thequestion in self.questions_examples:
            image = self.questions_examples[self.thequestion]

        image =  pygame.transform.scale(image, (700,300))

        
        
        self.display_surface.blit(image, self.formula)

    def nextquest(self):
        self.setup()
        
        self.formula = (270, 80)


        self.buttonpressed = 0
        self.input = None
        
        self.loselives = False
    
        self.questionsfunc()

    def buttons (self):
    
        mouse_X, mouse_Y = pygame.mouse.get_pos()


        self.showbuttons = self.buttonslist[0]
        self.showbuttons2 = self.buttonslist[0]
        self.showbuttons3 = self.buttonslist[0]

        self.showbuttons_1 = self.showbuttons.get_rect(center = (180,600 ))
        self.showbuttons_2 = self.showbuttons2.get_rect(center = (580,600 ))
        self.showbuttons_3 = self.showbuttons3.get_rect(center = (980,600 ))

        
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
        
        if mouse_alligned_button1 and self.clicking and self.buttonpressed == 0:
            self.input = a
            self.buttonpressed = 1
            
        elif mouse_alligned_button2 and self.clicking and self.buttonpressed == 0:
            self.input = b
            self.buttonpressed = 2
    
        elif mouse_alligned_button3 and self.clicking and self.buttonpressed == 0:
            self.input = c
            self.buttonpressed = 3



        #button press anf if correct and incorrect chnge button image respectively
            
        if self.buttonpressed == 1:   
            if self.input == self.answerforquest :
                
                
                
                self.showbuttons = self.buttonslist[2]
            elif self.input == None:
                pass
                
            else: 
                
                self.showbuttons = self.buttonslist[3]
                
        elif self.buttonpressed == 2: 
            if self.input == self.answerforquest :
             
                                    
                self.showbuttons2 = self.buttonslist[2]
            elif self.input == None:
                pass
            else: 
            
                self.showbuttons2 = self.buttonslist[3]
                
        elif self.buttonpressed == 3:
            if self.input == self.answerforquest :
               
                                    
                self.showbuttons3 = self.buttonslist[2]
            elif self.input == None:
                pass
            else: 
               
                self.showbuttons3 = self.buttonslist[3]

 

        if self.input == self.answerforquest and self.delayBetweenQuest == 0 :
            self.delayBetweenQuest = pygame.time.get_ticks()
            
      
        elif self.input == None:
            
            pass

        
        if (self.input != self.answerforquest and self.input is not None)  and self.delayBetweenQuest == 0 :
            self.delayBetweenQuest = pygame.time.get_ticks()

        if (self.input != self.answerforquest and self.input is not None):
            if self.answerforquest == a :
                self.showbuttons = self.buttonslist[2]
            if self.answerforquest == b :
                self.showbuttons2 = self.buttonslist[2]
            if self.answerforquest == c :
                self.showbuttons3 = self.buttonslist[2]
        

        if self.delayBetweenQuest != 0 : #delayy before next question
            elapsed = pygame.time.get_ticks() - self.delayBetweenQuest 
           
            

            if elapsed >= 1000 :
                
                self.nextquest()
             
                elapsed = 0
                self.delayBetweenQuest = 0

        self.showbuttons = pygame.transform.scale(self.showbuttons, (300,200))
        self.showbuttons2 = pygame.transform.scale(self.showbuttons2, (300,200))
        self.showbuttons3 = pygame.transform.scale(self.showbuttons3, (300,200))

        self.display_surface.blit(self.showbuttons , self.showbuttons_1)
        self.display_surface.blit(self.showbuttons2 , self.showbuttons_2)
        self.display_surface.blit(self.showbuttons3 , self.showbuttons_3)

        
            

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
                            self.clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                            self.clicking = False  

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            font = pygame.font.Font(None, 75)
            BACKbutton_text = font.render("BACK", True, "Yellow")
            BACKbutton_rect = BACKbutton_text.get_rect(
                center = (100,500 ))

            font = pygame.font.Font(None, 50)
            book_text = font.render("BOOK", True, "Yellow")
            book_rect =book_text.get_rect(
                center = (1150,40 ))

            

            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))

            mouse_alligned_book = book_rect.collidepoint((mouse_X, mouse_Y))

            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit( self.bg, (0,0))

            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)

            self.display_surface.blit (book_text, book_rect)


            self.buttons()

            self.questionsfunc()




            if mouse_alligned_BACKbutton and self.clicking == True :
                from main import Menu
                pygame.quit
                menu = Menu()
                menu.runmenu()
            elif mouse_alligned_book and self.clicking == True:
                from book import Book
                pygame.quit()
                book = Book()
                book.book() 
            else:
                pass  

            pygame.display.update()

prc = Practice()
prc.run()
pygame.quit()