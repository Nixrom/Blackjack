import pygame
import random
import constants

base_deck=[]
for i in range(1,15):
  for j in ["H","D","C","S"]:
    base_deck.append(str(i)+j)

card_width = screen_width/12 - seperator
card_height = card_width*1.4

class Card(pygame.sprite.Sprite):
  def __init__(self, x, y, radius):
    if hasattr(self, "containers"):
      super().__init__(self.containers)
    else:
      super().__init__()
  def draw(self, screen):

  def update(self
