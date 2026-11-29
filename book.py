from config import *



class Book():
    def __init__(self):
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Book")
        self.display_surface.fill ((15, 25, 60))

        self.setup()
       
    def setup(self):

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

        self.questions_formulas["F-test"] = pygame.transform.scale(self.questions_formulas["F-test"],(250,100))
        self.questions_formulas["T-test"] = pygame.transform.scale(self.questions_formulas["T-test"],(250,100))
        self.questions_formulas["Mean"] = pygame.transform.scale(self.questions_formulas["Mean"],(250,100))
        self.questions_formulas["Median_even"] = pygame.transform.scale(self.questions_formulas["Median_even"],(250,100))
        self.questions_formulas["Median_odd"] = pygame.transform.scale(self.questions_formulas["Median_odd"],(250,100))
        self.questions_formulas["Range"] = pygame.transform.scale(self.questions_formulas["Range"],(250,100))
        self.questions_formulas["STD"] = pygame.transform.scale(self.questions_formulas["STD"],(250,100))
        self.questions_formulas["Var"] = pygame.transform.scale(self.questions_formulas["Var"],(250,100))

        self.questions_examples["Modeexamp"] = pygame.transform.scale(self.questions_examples["Modeexamp"],(250,100))
        self.questions_examples["Medianexamp"] = pygame.transform.scale(self.questions_examples["Medianexamp"],(250,100))

    def img(self):
        self.display_surface.blit (self.questions_formulas["F-test"], (10,50))
        self.display_surface.blit (self.questions_formulas["T-test"], (350,50))
        self.display_surface.blit (self.questions_formulas["Median_even"],(700,50))
        self.display_surface.blit (self.questions_formulas["Median_odd"], (1000,50))

        self.display_surface.blit (self.questions_formulas["Mean"], (10,300))
        self.display_surface.blit (self.questions_formulas["Range"], (350,300))
        self.display_surface.blit (self.questions_formulas["STD"], (700,300))
        self.display_surface.blit (self.questions_formulas["Var"], (1000,300))


        self.display_surface.blit (self.questions_examples["Modeexamp"], (300,550))
        self.display_surface.blit (self.questions_examples["Medianexamp"], (670,550))
       
    def textes(self):
        font = pygame.font.Font(None, 50)
        Ttest_text = font.render("Ttest", True, "White")
        Ttest_rect =  Ttest_text.get_rect(
            center = (450,200 ))

        font = pygame.font.Font(None, 50)
        Ftest_text = font.render("Ftest", True, "White")
        Ftest_rect = Ftest_text.get_rect(
            center = (100,200 ))

        font = pygame.font.Font(None, 50)
        Mean_text = font.render("Mean", True, "White")
        Mean_rect = Mean_text.get_rect(
            center = (100,450 ))

        font = pygame.font.Font(None, 50)
        MedianEven_text = font.render("Median Even", True, "White")
        MedianEven_rect = MedianEven_text.get_rect(
            center = (800,200 ))

        font = pygame.font.Font(None, 50)
        MedianOdd_text = font.render("Median Odd", True, "White")
        MedianOdd_rect = MedianOdd_text.get_rect(
            center = (1100,200 ))

        font = pygame.font.Font(None, 50)
        Range_text = font.render("Range", True, "White")
        Range_rect = Range_text.get_rect(
            center = (450,450 ))

        font = pygame.font.Font(None, 50)
        STD_text = font.render("Standard Deviation", True, "White")
        STD_rect = STD_text.get_rect(
            center = (800,450 ))

        font = pygame.font.Font(None, 50)
        Var_text = font.render("Variance", True, "White")
        Var_rect = Var_text.get_rect(
            center = (1100,450 ))

        font = pygame.font.Font(None, 50)
        Modeexamp_text = font.render("Mode", True, "White")
        Modeexamp_rect = Modeexamp_text.get_rect(
            center = (200,600 ))

        font = pygame.font.Font(None, 50)
        Medianexamp_text = font.render("Median", True, "White")
        Medianexamp_rect = Medianexamp_text.get_rect(
            center = (1000,600 ))


        self.display_surface.blit (Ttest_text, Ttest_rect)
        self.display_surface.blit (Ftest_text, Ftest_rect)
        self.display_surface.blit (MedianEven_text, MedianEven_rect)
        self.display_surface.blit (MedianOdd_text, MedianOdd_rect)
        self.display_surface.blit (Mean_text, Mean_rect)
        self.display_surface.blit (Range_text, Range_rect)
        self.display_surface.blit (STD_text, STD_rect)
        self.display_surface.blit (Var_text, Var_rect)

        self.display_surface.blit (Medianexamp_text, Medianexamp_rect)
        self.display_surface.blit (Modeexamp_text, Modeexamp_rect)

    def book(self):
        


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
                center = (50,10 ))

            font = pygame.font.Font(None, 50)
            Title_text = font.render("Book of Math", True, "White")
            Title_rect =Title_text.get_rect(
                center = (670,10 ))

            font = pygame.font.Font(None, 40)
            PageCount_text = font.render("Page 1", True, "White")
            PageCount_rect = PageCount_text.get_rect(
                center = (650,700 ))
           
            


            mouse_alligned_BACKbutton = BACKbutton_rect.collidepoint((mouse_X, mouse_Y))



            #display
            self.display_surface.blit (BACKbutton_text, BACKbutton_rect)
            self.display_surface.blit (Title_text, Title_rect)
            self.display_surface.blit (PageCount_text, PageCount_rect)
            
            self.img()
            self.textes()


            

            if mouse_alligned_BACKbutton and clicking :
                from main import Game
                pygame.quit
                game = Game ()
                game.run() 
            else:
                pass  

            
        

           #ifs
            if mouse_alligned_BACKbutton and clicking == True:
                return "Back"
           
            pygame.display.update()

book = Book()
book.book()
    

pygame.quit()

