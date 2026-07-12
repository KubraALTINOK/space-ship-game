from pgzero.builtins import Actor, keyboard 
import random

class Shoot :
    def __init__(self, x,y):
        self.actor = Actor('laser')
        self.actor.pos = (x,y)
        self.speed = 10
        
    def draw(self):
        self.actor.draw()
        
    def update(self):
        self.actor.y -= self.speed

class Player :
    def __init__(self , first_x, first_y):
        self.space_ship = Actor('player_ship')
        self.space_ship.pos = (first_x, first_y)
        self.parking_frame = [
            'fire_parking_1',
            'fire_parking_2'
        ]
        self.move_frame = [
            'fire_move_1',
            'fire_move_2',
            'fire_move_3'
        ]
        
        self.engine = Actor(self.parking_frame[0])
        self.speed  = 5
        #self.space_ship.x += 5
        self.frame_index = 0
        self.animation_timer = 0
        self.is_moving =   False
        self.cooldown = 0
    
    def draw(self):
        self.space_ship.draw()
        self.engine.pos = (self.space_ship.x , self.space_ship.y + 35)
        self.engine.draw()
        
    def update(self):
        self.is_moving = False
        if keyboard.left and self.space_ship.left > 0 :
            self.space_ship.x -=  self.speed
            self.is_moving = True
        if keyboard.right and self.space_ship.right < 800 :
            self.space_ship.x += self.speed
            self.is_moving = True
        if keyboard.up and self.space_ship.top > 0 :
            self.space_ship.y -= self.speed 
            self.is_moving = True
        if keyboard.down and self.space_ship.bottom < 600 :
            self.space_ship.y += self.speed
            self.is_moving = True
         
        if self.cooldown > 0:
            self.cooldown -= 1   
        
        self.animation_timer += 1
        
        if self.animation_timer > 8:
            self.animation_timer = 0

        if self.is_moving:
            self.frame_index = (self.frame_index + 1) % len(self.move_frame)
            self.engine.image = self.move_frame[self.frame_index]
        else :
            self.frame_index = (self.frame_index + 1) % len(self.parking_frame)
            self.engine.image = self.parking_frame[self.frame_index]
            
    def weapon (self):
        if  self.cooldown == 0:
            self.cooldown = 15
            return Shoot(self.space_ship.x, self.space_ship.top)
        return None
    
class Alien :
    def __init__(self, first_y, min_x, max_x, speed_multiplier):
        self.actor = Actor('alien_ship')
        self.actor.pos = (random.randint(min_x, max_x), first_y)
        
        self.min_x = min_x
        self.max_x = max_x
        
        self.speed_y = random.uniform(1.0, 2.0) * speed_multiplier
        self.speed_x = random.choice([-2, 2])
        
        self.parking_frame = ['enemy_idle_1', 'enemy_idle_2']
        self.move_frame = ['enemy_move_1', 'enemy_move_2']
        self.frame_index = 0
        self.animation_timer = 0
        
    def draw (self):
        self.actor.draw()
        
    def update (self):
        self.actor.y += self.speed_y
        self.actor.x += self.speed_x
        
        if self.actor.x <= self.min_x or self.actor.x >= self.max_x :
            self.speed_x *= -1
            
        self.animation_timer += 1
        if self.animation_timer > 10 :
            self.animation_timer = 0
            frame = self.move_frame if self.speed_y > 2 else self.parking_frame
            self.frame_index = (self.frame_index + 1) % len(frame)
            self.actor.image = frame[self.frame_index]
            
class Meteor:
    def __init__(self, first_y, min_x, max_x, speed_multiplier):
        self.actor = Actor('meteor_1')
        self.actor.pos = (random.randint(min_x, max_x), first_y)

        self.speed_y = random.uniform(2.0, 4.0) * speed_multiplier
        
        self.frame = ['meteor_1', 'meteor_2']
        self.frame_index = 0
        self.animation_timer = 0
        
    def draw(self):
        self.actor.draw()
        
    def update(self):
        self.actor.y += self.speed_y
        
        self.animation_timer += 1
        if self.animation_timer > 10:
            self.animation_timer = 0
            self.frame_index = (self.frame_index + 1) % len(self.frame)
            self.actor.image = self.frame[self.frame_index]