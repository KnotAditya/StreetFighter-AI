import numpy as np
from pyboy import PyBoy #imports needed for the AI, Pyboy is the main program that runs the game
import PIL #This is for PIL images and such
from pyboy import WindowEvent #from pyboy this gives the windows keys 
#import io (CHANGE OR RENMOVE)
import gym #used to create the environment for the AI
from gym import spaces

##################### line #####################

class StreetFighterEnv(gym.Env):  # Environment for the AI
    def __init__(self, rom_path):
        super().__init__()  # takes stuff from the parent class inside the gym module
        self.action_space = spaces.Discrete(8)  # how many actions there are

        self.pyboy = PyBoy(rom_path)  # Create an instance of PyBoy and assign it to self.pyboy

        screen_width = 160
        screen_height = 144
        num_color_channels = 3
        self.observation_space = spaces.Box(
            low=0,
            high=255,
            shape=(screen_height, screen_width, num_color_channels),
            dtype=np.uint8,
        )

        # Define game variable addresses for player health, opponent health, and score
        self.player_health_address = 0x0000
        self.opponent_health_address = 0x0000
        self.score_address = 0x0000

    def step(self):
        # self._apply_action(action) # perform the action

        # extract the game variables
        player_health = self.pyboy.get_memory_value(self.player_health_address)
        opponent_health = self.pyboy.get_memory_value(self.opponent_health_address)
        score = self.pyboy.get_memory_value(self.score_address)
        print(player_health)
        print(opponent_health)
        print(score)

    def close(self):  # to stop the environment
        self.pyboy.stop()

address = StreetFighterEnv('ROM/Street Fighter Alpha - Warriors\' Dreams (USA).gbc')
game = PyBoy('ROM/Street Fighter Alpha - Warriors\' Dreams (USA).gbc')
while True:
    game.tick()
    address.step()