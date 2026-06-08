from pyboy import PyBoy, WindowEvent
from PIL import Image
import time

game = PyBoy(r"\Users\adity\OneDrive\Desktop\coding\AI (python)\AI (personal project product)\game\ROM\Street Fighter Alpha - Warriors' Dreams (USA).gbc")
file_like_object = open(r"\Users\adity\OneDrive\Desktop\coding\AI (python)\AI (personal project product)\game\ROM\Street Fighter Alpha - Warriors' Dreams (USA).gbc.state", "rb")
game.load_state(file_like_object)
BotManager = game.botsupport_manager()
screen = BotManager.screen()
data = screen.screen_ndarray()

while True:
    game.tick()
    game.send_input(WindowEvent.PRESS_BUTTON_B)
    game.tick()
    game.send_input(WindowEvent.RELEASE_BUTTON_B)



   # print(str(game.get_memory_value(0x00A0))+'|'+str(game.get_memory_value(0xC0A1))+'|'+str(game.get_memory_value(0xC0A2))+'|'+str(game.get_memory_value(0xC0A3))+'|'+str(game.get_memory_value(0xC0A4))+'|'+str(game.get_memory_value(0xC0A5))+'|'+str(game.get_memory_value(0xC0A6))+'|'+str(game.get_memory_value(0xC0A7))+'|'+str(game.get_memory_value(0xC0A8))+'|'+str(game.get_memory_value(0xC0A9))+'|'+str(game.get_memory_value(0xC0AA))+'|'+str(game.get_memory_value(0xC0AB))+'|'+str(game.get_memory_value(0xC0AC))+'|'+str(game.get_memory_value(0xC0AD))+'|'+str(game.get_memory_value(0xC0AE))+'|'+str(game.get_memory_value(0xC0AF)))
