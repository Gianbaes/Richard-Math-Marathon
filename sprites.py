from config import * 
import json


class Player(pygame.sprite.Sprite):
    def __init__ (self, pos, groups):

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
                    self.slot3using = data["Slot3using"]
                    self.slot4using = data["Slot4using"]

        if self.slot3using and not self.slot4using :
            self.choosedskin = 0
        elif self.slot4using and not self.slot3using:
            self.choosedskin = 1
    

        self.playerskinfile =[ 
                            'Skin1',
                            'Skin2'        
                        ]
            
        self.playerskin = self.playerskinfile[self.choosedskin]


        self.frames_right = [
            pygame.image.load (os.path.join(BASE_DIR, 'data', 'Player', self.playerskin , 'person0.png')).convert_alpha(),
            pygame.image.load (os.path.join(BASE_DIR, 'data', 'Player', self.playerskin , 'person1.png')).convert_alpha(),
            pygame.image.load (os.path.join(BASE_DIR, 'data', 'Player', self.playerskin , 'person2.png')).convert_alpha()
            ]
        
        self.moving = True

        self.clock = pygame.time.Clock
        
        self.frame_index = 0
        self.animation_speed = 8
        self.facing = 'right'
        self.image = self.frames_right[0]

        self.image = pygame.transform.scale(self.image, (100,100))
        self.rect = self.image.get_frect(center = pos)

        self.gravity = 2
        self.jumpheight = -25
        self.jumpspeed = 150
        self.ground = self.rect.bottom
        
    def jumping(self):
        if self.rect.bottom == self.ground :
            self.jumpspeed = self.jumpheight

    def animation(self, dt):
            
                    
                    frames = self.frames_right
                         

                    
                    if self.moving:
                         self.frame_index += self.animation_speed * dt 
                         self.frame_index %= len(frames)
                    else:
                         self.frame_index = 0

                    self.image = frames[int(self.frame_index)]

                    self.image = pygame.transform.scale(self.image, (100,100))

                         
    def update(self, dt):
        self.jumpspeed += self.gravity 
        self.rect.y += self.jumpspeed

        if self.rect.bottom >= self.ground :
              self.rect.bottom = self.ground
              self.jumpspeed = 0

        
        self.animation(dt)

class Richard(pygame.sprite.Sprite):
    def __init__ (self, pos, groups):
            self.image =  pygame.image.load(os.path.join(BASE_DIR, 'data', 'Richard', 'richard0.png')).convert_alpha()
            self.image = pygame.transform.scale(self.image, (300,300))
            self.rect = self.image.get_frect(center = pos)