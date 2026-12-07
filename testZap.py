from puzzles import Wire,Battery,Gate,Resistor,TextBox
from mapManager import Map
import math


testMap = Map(10,10)
testWire = Wire((5,5),["LEFT","RIGHT"],testMap)
testWire2 = Wire((5,6),["LEFT","RIGHT"],testMap)
testWire3 = Wire((0,0),["LEFT","RIGHT"],testMap)
testWire4 = Wire((1,0),["LEFT","RIGHT"],testMap)
testWire5 = Wire((8,9),["LEFT","RIGHT"],testMap)
test_battery = Battery(10,testMap,(9,9))


def testDischarge():
    test_battery.connectWire(testWire)
    assert test_battery.discharge() == 10
    test_battery.connectWire(testWire2)
    assert test_battery.discharge() == 5
    test_battery.connectWire(testWire3)
    assert math.floor(test_battery.discharge()) == 3

def testPlace():
    grid = testMap.Grid()
    assert grid[9][9] == test_battery
    assert grid[5][5] == testWire
    assert grid[5][6] == testWire2

def testConnect():
    testWire4.connect()
    testWire3.connect()
    testWire5.connect()
    assert testWire4 in testWire3.connections()
    assert testWire3 in testWire4.connections()
    assert testWire not in testWire2.connections()
    assert testWire2 not in testWire.connections()
    assert test_battery in testWire5.connections()
    assert testWire5 in test_battery.connections()

