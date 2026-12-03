import json
import pygame
class Background(pygame.sprite.Sprite):
    def __init__(self, image_file, location):
        pygame.sprite.Sprite.__init__(self)  #call Sprite initializer
        self.image = pygame.image.load(image_file)
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = location
starter = {
    "name" : "placeHolder",
    "party" : ["pikachu"],
    "bag" : {
        "items" : {
            "potion" : 5,
        },
        "balls" : {
            "nrmBall" : 5
        }
    }
}

def newSave():

    print("Welcome to the world of pokemon!")
    starter["name"] = input("What is your name? : ")
    with open("../data/player.json", "w") as f:
        json.dump(starter, f)
    with open("../data/player.json", "r") as f:
        try:
            j = json.load(f)
            print(f"Welcome! {j["name"]}")
        except:
            f.close()
            newSave()
pygame.init()

# Set up the game window
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("Pokemon: Python")
bg = pygame.image.load("bg.png")

    

#INSIDE OF THE GAME LOOP

# Game loop
running = True
while running:
    screen.blit(bg, (0, 0))
    screen.fill([255, 255, 255])
    bg.blit(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# Quit Pygame
pygame.quit()