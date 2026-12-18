import pygame
from view import interface

running = True

while running:
    running = interface.update_input()
    interface.update_logic()
    interface.render()
    interface.horloge.tick(60)

pygame.quit()