from pyboy import PyBoy
from pyboy import WindowEvent

with PyBoy('ROM\Street Fighter Alpha - Warriors\' Dreams (USA).gbc') as pyboy:
    while not pyboy.tick():
        pil_image = pyboy.screen_image()
        pil_image.save('screenshot.png')
