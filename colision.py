import random

def verificar_colisao(rato, queijo, largura, altura):
  if rato.rect.colliderect(queijo.rect):
    queijo.rect.x = random.randint(0, largura - 64)
    queijo.rect.y = random.randint(0, altura - 64)