import pygame

class Rato:
  def __init__(self, x, y):
    self.image = pygame.image.load("assets/rato.png")
    self.image = pygame.transform.scale(self.image, (64, 64))
    self.rect = self.image.get_rect()
    self.rect.topleft = (x, y)
    self.vel = 5

  def mover(self, teclas):
    if teclas[pygame.K_LEFT]:
      self.rect.x -= self.vel
    if teclas[pygame.K_RIGHT]:
      self.rect.x += self.vel
    if teclas[pygame.K_UP]:
      self.rect.y -= self.vel
    if teclas[pygame.K_DOWN]:
      self.rect.y += self.vel

  def desenhar(self, tela):
    tela.blit(self.image, self.rect)