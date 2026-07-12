import pgzrun
import random
from pygame import Rect
import sys 
from objects import Player, Alien , Meteor

WIDTH = 800
HEIGHT = 600
TITLE = "Space ship"

game_state = "menu"
is_sound_on = True
score = 0

BTN_WIDTH = 200
BTN_HEIGHT = 50

center_x = (WIDTH // 2) - (BTN_WIDTH // 2)

btn_start = Rect(center_x, 250, BTN_WIDTH, BTN_HEIGHT)
btn_sound = Rect(center_x, 320, BTN_WIDTH, BTN_HEIGHT)
btn_exit = Rect(center_x, 390, BTN_WIDTH, BTN_HEIGHT)

hero = Player(WIDTH // 2, HEIGHT - 100)
aliens = []
shoots = []
meteors = []

def draw():
    screen.clear() 
    
    if game_state == "menu":
        screen.fill((20, 20, 40))
        screen.draw.text ("Space Ship", center=(WIDTH//2, 150), fontsize=60, color="white")
    
        screen.draw.filled_rect(btn_start, (70, 130, 180))
        screen.draw.text("Oyuna Başla", center=btn_start.center, fontsize=30)
       
        screen.draw.filled_rect(btn_sound, (70, 130, 180))
        sound_text = "Ses: AÇIK" if is_sound_on else "Ses: KAPALI"
        screen.draw.text(sound_text, center=btn_sound.center, fontsize=30)
     
        screen.draw.filled_rect(btn_exit, (200, 70, 70))
        screen.draw.text("Çıkış", center=btn_exit.center, fontsize=30)
        
    elif game_state == "play":
        screen.fill((10, 10, 25)) 
        
        hero.draw() 
        for alien in aliens:
            alien.draw() 
        for shoot in shoots:
            shoot.draw() 
        for meteor in meteors:
            meteor.draw()
               
        screen.draw.text(f"Skor: {score} / 200", topleft=(20, 20), fontsize=30, color="yellow")
        
    elif game_state == "game_over":
        screen.fill((50, 10, 10)) 
        screen.draw.text("OYUN BİTTİ! BİR DÜŞMANI KAÇIRDIN VEYA ÇARPTIN!", center=(WIDTH//2, HEIGHT//2 - 30), fontsize=40, color="red")
        screen.draw.text(f"Skorun: {score} - Menüye dönmek için tıkla", center=(WIDTH//2, HEIGHT//2 + 30), fontsize=30)
        
    elif game_state == "win":
        screen.fill((10, 50, 10)) 
        screen.draw.text("KAZANDIN!", center=(WIDTH//2, HEIGHT//2 - 30), fontsize=60, color="green")
        screen.draw.text("Menüye dönmek için tıkla", center=(WIDTH//2, HEIGHT//2 + 30), fontsize=30)


def update():
    global game_state, score
    
    if game_state == "play":
        hero.update() 
       
        if keyboard.space:
            new_shoot = hero.weapon()
            
            if new_shoot: 
                shoots.append(new_shoot) 
                if is_sound_on:
                    try: sounds.laser.play()
                    except: pass
        
     
        for shoot in shoots[:]: 
            shoot.update()
        
            if shoot.actor.bottom < 0: 
                shoots.remove(shoot)
                
        difficulty_multiplier = 1.0 + (score / 100.0) 
        
        if len(aliens) < 3:
        
            region = random.randint(0, 2)
            if region == 0:
                aliens.append(Alien(-50, 50, 250, difficulty_multiplier))
            elif region == 1:
                aliens.append(Alien(-50, 300, 500, difficulty_multiplier))
            else:
                aliens.append(Alien(-50, 550, 750, difficulty_multiplier))

        for alien in aliens[:]:
            alien.update()
            
         
            if alien.actor.top > HEIGHT:
                game_state = "game_over" 
                if is_sound_on:
                    try: sounds.crash.play()
                    except: pass
                
           
            if hero.space_ship.colliderect(alien.actor):
                game_state = "game_over"
                if is_sound_on:
                    try: sounds.crash.play()
                    except: pass
                    
           
            for shoot in shoots[:]:
               
                if shoot.actor.colliderect(alien.actor):
                    score += 10 
                    try: 
                        aliens.remove(alien)
                        shoots.remove(shoot) 
                    except ValueError:
                        pass 
                    
                    if is_sound_on:
                        try: sounds.explosion.play()
                        except: pass
                    break

        if len(meteors) < 2:
            if random.randint(1, 100) < 3:
                meteors.append(Meteor(-50, 50, 750, difficulty_multiplier))

        for meteor in meteors[:]:
            meteor.update()

            if meteor.actor.top > HEIGHT:
                meteors.remove(meteor)
                continue
                
            if hero.space_ship.colliderect(meteor.actor):
                game_state = "game_over"
                if is_sound_on:
                    try: sounds.crash.play()
                    except: pass
          
            for shoot in shoots[:]:
                if shoot.actor.colliderect(meteor.actor):
                    score += 5 
                    try: 
                        meteors.remove(meteor)
                        shoots.remove(shoot)
                    except ValueError:
                        pass
                    
                    if is_sound_on:
                        try: sounds.explosion.play()
                        except: pass
                    break
        if score >= 200:
            game_state = "win"
            if is_sound_on:
                try: sounds.win.play()
                except: pass


def on_mouse_down(pos):
    global game_state, is_sound_on, score, aliens, shoots
    
    if game_state == "menu":
        if btn_start.collidepoint(pos):
            score = 0
            aliens.clear()
            shoots.clear()
            hero.space_ship.pos = (WIDTH // 2, HEIGHT - 100)
            hero.cooldown = 0
            game_state = "play"
            meteors.clear()
            
        elif btn_sound.collidepoint(pos):
            is_sound_on = not is_sound_on 
            if is_sound_on:
                music.unpause()
            else:
                music.pause()
            
        elif btn_exit.collidepoint(pos):
            sys.exit()
            
    elif game_state in ["game_over", "win"]:
        game_state = "menu"


if is_sound_on:
    music.play('bg_music')

pgzrun.go()