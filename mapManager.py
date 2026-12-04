'''this is the map class that makes the map,
keeps track of whats on the map and draws all of the items on the map
additionally it also has a wall class because I wasnt sure where else to put it'''

#import all of the dependancies
import pygame
from puzzles import Battery,Wire,Gate,Resistor

class Map():
  def __init__(self,sizex,sizey):
    self.__x = sizex # this is the number of rows
    self.__y = sizey # this is the number of columns
    self.__grid = [[0 for _ in range(sizey)] for _ in range(sizex)] # creates the grid(filled with zeroes)
    self.__cellSize = 100
    self.__offsety = 0
    self.__offsetx = 0
    #loads the images of all the items
    self.HorizontalWire = pygame.image.load("Assets/Horizontal_wire.png")
    self.VerticalWire = pygame.image.load("Assets/Vertical_wire.png")
    self.VerticalWireG = pygame.image.load("Assets/Vertical_wireG.png")
    self.HorizontalWireG = pygame.image.load("Assets/Horizontal_WireG.png")
    self.Horizontalresistor = pygame.image.load("Assets/HorizontalResistor.png")
    self.VerticalResistor = pygame.image.load("Assets/Vertical_resistor.png")  
    self.BatteryImage = pygame.image.load("Assets/Battery.png") 
    self.WallImage = pygame.image.load("Assets/wall.png") 
    self.openGate = pygame.image.load("Assets/OpenGate.png")  
    self.closedGate = pygame.image.load("Assets/ClosedGate.png")


  def __str__(self):
    return str(self.__grid)

  
  #getter methods                               
  def Grid(self):
    return self.__grid
  
  def Height(self):
    return self.__x

  def Offset(self):
    return [self.__offsetx,self.__offsety]

  def cellSize(self):
    return self.__cellSize

  def Columns(self):
    return self.__y
  # setter for the offset
  def setOffset(self,y,x):
    self.__offsetx += x
    self.__offsety += y

  #places the item onto the coordinate of the grid
  def Place(self,coordinates,puzzle):
    x,y = coordinates
    if self.__grid[x][y]:
      return
    self.__grid[x][y] = puzzle

  #wires need to be updated, this updates all of the wires on the grid
  def updateWires(self):
    for row in self.__grid:
      for thing in row:
        if isinstance(thing,Wire):
          thing.connect()

  # draws every item on the grid.
  def drawGrid(self,screen):
    #first draws the actual grid
    for row in range(self.__y + 1):
      y = (row * self.__cellSize) + self.__offsety
      pygame.draw.line(screen, "white", (self.__offsetx, y), (self.__offsetx + self.__x * self.__cellSize, y), 1)

    for col in range(self.__x + 1):
      x = col * self.__cellSize + self.__offsetx
      pygame.draw.line(screen, "white", (x, self.__offsety), (x, self.__offsety + self.__y * self.__cellSize), 1)

    #variables
    resistor = False
    horizontal = False


    for r,row in enumerate(self.__grid):
      for i,item in enumerate(row):
        #checks each item, looks at what it is and then picks the right image and draws it
        if item:
          if isinstance(item,Wire):
            if isinstance(item,Resistor):
              resistor = True
            else:
              resistor = False
            for direction in item.facing():
              match direction:
                case "LEFT":
                  ox = 0
                  horizontal = True
                  oy = (self.__cellSize - 10) / 2
                case "RIGHT":
                  ox = self.__cellSize / 2
                  oy = (self.__cellSize - 10) / 2
                  horizontal = True
                case "DOWN":
                  oy = self.__cellSize / 2
                  ox = (self.__cellSize - 10) / 2
                  horizontal = False
                case "UP":
                  oy = 0
                  ox = (self.__cellSize - 10) / 2
                  horizontal = False
              if resistor:
                if horizontal:
                  object = self.Horizontalresistor
                else:
                  object = self.VerticalResistor
              else:
                if horizontal:
                  if item.Current():
                    object = self.HorizontalWireG
                  else:
                    object = self.HorizontalWire
                else:
                  if item.Current():
                    object = self.VerticalWireG
                  else:
                    object = self.VerticalWire
              screen.blit(object,((r)*self.__cellSize +   self.__offsetx + ox,(i)*self.__cellSize + self.__offsety + oy))

          elif isinstance(item,Battery):
            font = pygame.font.Font(None,30)
            text = font.render(f"{item.discharge()}", True ,"white")
            textpos = text.get_rect(centerx=self.__cellSize * (r) + self.__offsetx + 50, y=self.__cellSize * (i) + self.__offsety + 50)
            screen.blit(self.BatteryImage,(self.__cellSize * (r) + self.__offsetx + 20,self.__cellSize * (i) + self.__offsety + 20))
            screen.blit(text,textpos)
          elif isinstance(item,Gate):
            if item.opened():
              screen.blit(self.openGate,(self.__cellSize * (r) + self.__offsetx,self.__cellSize * (i) + self.__offsety))
            else:
              screen.blit(self.closedGate,(self.__cellSize * (r) + self.__offsetx,self.__cellSize * (i) + self.__offsety))
            font = pygame.font.Font(None,32)
            text = font.render(f"{item.Needed()}", True ,"white")
            textpos = text.get_rect(centerx=self.__cellSize * (r) + self.__offsetx + 50, y=self.__cellSize * (i) + self.__offsety + 40)
            
            screen.blit(text,textpos)
          elif isinstance(item,Wall):
            screen.blit(self.WallImage,(self.__cellSize * r + self.__offsetx, self.__cellSize * i + self.__offsety))

#the wall class just doesnt let player go through it             
class Wall():
  def __init__(self,map,position):
    map.Place(position,self)
