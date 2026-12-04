'''this is the player  class that manages all of the player activities'''
import pygame
from mapManager import Wall

# player class
class Player():
    def __init__(self,map):
        self.__position = [0,0]
        self.__sizex = map.Height()
        self.__map = map
        self.__sizey = map.Columns()#
        self.__offsetx,self.__offsety = map.Offset()
        self.__cellSize = map.cellSize()
        #makes its own grid to keep track of its position thats the same size as the maps grid
        #this is to ensure flexibility , incase i wanted to implement a co op version in the future
        self.__grid = [[0 for _ in range(self.__sizey)] for _ in range(self.__sizex)]
        self.__grid[0][0] = 1
        self.numrows = (800/self.__cellSize)-1
        self.numcols = (600/self.__cellSize)-1
        self.Image = pygame.image.load("Assets/Robot.png")
        self.Image = pygame.transform.scale(self.Image, (40, 40))

    # function that makes sure player is in bounds and moves the player one grid in the direction needed    
    def move(self, direction):
        dx, dy = direction
        row, col = self.__position
        new_row = row + dx
        new_col = col + dy
        if (0 <= new_row < len(self.__grid) and
            0 <= new_col < len(self.__grid[0]) and not isinstance(self.__map.Grid()[new_row][new_col],Wall)):
            self.__position = [new_row, new_col]
            self.__grid[new_row][new_col] = 1
            if self.__position[0] > self.numrows:
                self.__map.setOffset(0,-100)
                self.numrows += 1
            elif self.__position[0] < (self.numrows-(800/self.__cellSize)+1):
                self.__map.setOffset(0,100)
                self.numrows -= 1
            elif self.__position[1] < (self.numcols - (600/self.__cellSize)+1):
                self.__map.setOffset(100,0)
                self.numcols -= 1
            elif self.__position[1] > self.numcols:
                self.__map.setOffset(-100,0)
                self.numcols += 1               
     #checks where the player is and attaches itself to the screen at that grid coordinate of the maps grid       
    def drawPlayer(self,screen):
        x,y = self.__position
        ox,oy = self.__map.Offset()
        screen.blit(self.Image,(x* self.__cellSize + self.__offsetx + ox, y * self.__cellSize + self.__offsety + oy))

    def __str__(self):
        return str(self.__grid)
    #getter method
    def Position(self):
        return self.__position
