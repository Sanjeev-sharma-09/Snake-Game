import pygame
from pygame.math import Vector2 as vector
from sys import exit
from random import randint

class SNAKE():

    def __init__(self):
        
        self.body= [vector(1,10), vector(0,10), vector(-1,10)]
        self.direction= vector(1,0)
        self.collided= False


    def draw(self):

        for block in self.body:

            block_rect= pygame.Rect(int(block.x* GRID_SIZE), int(block.y* GRID_SIZE), GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, (0, 255, 0), block_rect) 

    
    def move(self):

        if self.collided== True:
            body_= self.body[:]
            body_.insert(0, body_[0]+ self.direction)
            self.body= body_[:]
            self.collided= False
        else:
            body_= self.body[:-1]
            body_.insert(0, body_[0]+ self.direction)
            self.body= body_[:]

    def add_block(self):

        self.collided= True


class FRUIT():
    
    def __init__(self):

        self.respawn()

    def draw(self):

        fruit_rect= pygame.Rect(int(self.pos.x* GRID_SIZE), int(self.pos.y* GRID_SIZE), GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, (255, 0, 0), fruit_rect)

    def respawn(self):

        self.x= randint(0, GRID_NUMBER- 1)
        self.y= randint(0, GRID_NUMBER- 1)
        self.pos= vector(self.x, self.y)

class MAIN():

    def __init__(self):
        
        self.snake= SNAKE()
        self.fruit= FRUIT()
        self.speed= 150
        self.sfx= pygame.mixer.Sound("music/munch.wav")

    def update(self):

        self.snake.move()
        self.check_collision()
        self.check_fail()
        
    def draw(self):

        self.fruit.draw()
        self.score()
        self.snake.draw()

    def check_collision(self):

        if self.fruit.pos== self.snake.body[0]:
            self.sfx.play()
            self.fruit.respawn()
            self.snake.add_block()

            if self.speed>= 50:
                self.speed-= 5

    def check_fail(self):

        if not 0<= self.snake.body[0].x< GRID_NUMBER or  not 0<= self.snake.body[0].y< GRID_NUMBER:

            self.game_over()

        for block in self.snake.body[1:]:
            if block== self.snake.body[0]:
                self.game_over()

    def score(self):

        score= str(len(self.snake.body)- 3)
        score_surface= font.render(score, True, (255, 255, 255))
        score_rect= score_surface.get_rect(center= (int(GRID_NUMBER* GRID_SIZE -20), int(GRID_NUMBER* GRID_SIZE- 380))) 

        screen.blit(score_surface, score_rect)

    def game_over(self):

        pygame.quit()
        exit()


pygame.init()
pygame.display.set_caption("Snake Game")

GRID_SIZE= 20
GRID_NUMBER= 20
screen = pygame.display.set_mode((GRID_SIZE* GRID_NUMBER, GRID_SIZE* GRID_NUMBER))
clock = pygame.time.Clock()
font= pygame.font.SysFont("arial", 20)

main= MAIN()

MOVEMENT_UPDATE= pygame.USEREVENT
pygame.time.set_timer(MOVEMENT_UPDATE, 150)

while True:

    for event in pygame.event.get():

        if event.type== pygame.QUIT:
            pygame.quit()
            exit()

        if event.type== MOVEMENT_UPDATE:
            main.update()
            pygame.time.set_timer(MOVEMENT_UPDATE, main.speed)

        if event.type== pygame.KEYDOWN:
            
            if event.key== pygame.K_UP:
                if main.snake.direction!= vector(0, 1):
                    main.snake.direction= vector(0, -1)
            
            if event.key== pygame.K_DOWN:
                if main.snake.direction!= vector(0, -1):
                    main.snake.direction= vector(0, 1)
            
            if event.key== pygame.K_RIGHT:
                if main.snake.direction!= vector(-1, 0):
                    main.snake.direction= vector(1, 0)
    
            if event.key== pygame.K_LEFT:
                if main.snake.direction!= vector(1, 0):
                    main.snake.direction= vector(-1, 0)


    screen.fill((0,0,0))
    main.draw()

    pygame.display.update()
    clock.tick(60)