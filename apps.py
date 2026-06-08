from pyboy import PyBoy #imports needed for the AI, Pyboy is the main program that runs the game
import PIL #This is for PIL images and such
from pyboy import WindowEvent #from pyboy this gives the windows keys 
#import numpy as np (CHANGE OR REMOVE)
#import io (CHANGE OR RENMOVE)
import gym #used to create the environment for the AI
from gym import spaces

##################### line #####################

#Actions for the AI
arrow_down = WindowEvent.PRESS_ARROW_DOWN
arrow_up = WindowEvent.PRESS_ARROW_UP
arrow_left = WindowEvent.PRESS_ARROW_LEFT
arrow_right = WindowEvent.PRESS_ARROW_RIGHT
button_A = WindowEvent.PRESS_BUTTON_A
button_B = WindowEvent.PRESS_BUTTON_B
#start_game = WindowEvent.PRESS_BUTTON_START
#select = WindowEvent.PRESS_BUTTON_SELECT

##################### line #####################

class StreetFighterEnv(gym.Env): #Environment for the AI
    def __init__(self):
        super().__init__()  #takes stuff from the parent class inside the gym module
        self.action = spaces.Discrete(8) #how many actions there are

    def close(self): #to stop the environment
        self.pyboy.stop()

##################### line #####################

class StreetFighter: #Opening the game
    def __init__(self, rom_path):
        self.rom_path = rom_path #rom path from my pc so it can locate where the game is

    def play_game(self):
        game = PyBoy(self.rom_path) 
        game.set_emulation_speed(1) #sets how fast the emulation speed is
        while not game.tick():
            pass  #to keep an empty while loo
        game.stop() #to stop the game

street_fighter_game = StreetFighter('ROM\Street Fighter Alpha - Warriors\' Dreams (USA).gbc') #gives the path to the variable "rom_path"
street_fighter_game.play_game() # runs the game
