import pygame
import random
from car import Rato
from colision import verificar_colisao

pygame.init()

LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Rato e Queijo")

clock = pygame.time.Clock()

class Queijo:
  def __init__(self, x, y):
    self.image = pygame.image.load("assets/queijo.png")
    self.image = pygame.transform.scale(self.image, (64, 64))
    self.rect = self.image.get_rect()
    self.rect.topleft = (x, y)

  def desenhar(self, tela):
    tela.blit(self.image, self.rect)

rato = Rato(100, 100)
queijo = Queijo(random.randint(0, 736), random.randint(0, 536))

rodando = True

while rodando:
  clock.tick(60)

  for evento in pygame.event.get():
    if evento.type == pygame.QUIT:
      rodando = False

  teclas = pygame.key.get_pressed()
  rato.mover(teclas)

  verificar_colisao(rato, queijo, LARGURA, ALTURA)

  tela.fill((30, 30, 30))

  rato.desenhar(tela)
  queijo.desenhar(tela)

  pygame.display.flip()

pygame.quit()