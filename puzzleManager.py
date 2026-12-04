'''this file runs the level and checks the connections of each battery and checks the win conditions'''

#import all of the required libraries
import math
from puzzles import Wire,Battery,Gate

#function to find the  battery in the map, arguably its better to store the position in the map class and get the position instead of searching the whole grid
def findStarting(mymap):
  grid = mymap.Grid()
  for row in grid:
    for cell in row:
      if type(cell) == Battery:
        return cell
#function that actually runs the game
def runLevel(mymap):
  battery = findStarting(mymap)
  connections = battery.connections()
  check = -1

  #for every wire thats connected to the battery
  for wire in connections:
    wireConnections = wire.connections()
    #get that wires connections
    check = 1 ^ wireConnections.index(battery) # sets the checking index to the index other than the one that the battery is in
    currentWire = wire # sets the wire as te current wire
    
    Charge = math.floor(battery.discharge())#gets the charge from the battery to each wire
    done = [currentWire]#list of all the wires already checked
    while Charge > 0:
      if currentWire:
        #checks if the item is the gate and if the current is enough to open the gate
        if isinstance(currentWire,Gate):
          currentWire.checkOpened(Charge)
          if currentWire.opened():
            return True,done
          else:
            return False,done
        #current passing through the wire, changes the state of the wire and then reduces the ongoing current by the wires ressitance
        Charge -= currentWire.resistance()
        currentWire.changeCurrent()
        #checks the wire in the check index if that wire is already done then it flips the checking index
        if currentWire.connections()[check]:
          if currentWire.connections()[check] in done:
            check = 1 ^ check
          #sets current wire to the new wire and adds it to the list of the ones that are already done
          currentWire = currentWire.connections()[check]
          if isinstance(currentWire,Wire):
            done.append(currentWire)
          
        else:
          return False,done
      else:
        return False,done
    return False,done
  return False,[]
