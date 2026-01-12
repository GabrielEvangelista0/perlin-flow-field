# Importações necessárias
import pygame 
from perlin_noise import PerlinNoise
import random
import math

# Inicialização do Pygame
pygame.init()
width, height = 800, 600  # Dimensões da janela
screen = pygame.display.set_mode((width, height))  # Cria a janela
pygame.display.set_caption("Perlin Noise Flow Field")  # Título da janela
clock = pygame.time.Clock()  # Controle de FPS
noise = PerlinNoise(octaves=1, seed=1)  # Instância do ruído de Perlin com 1 oitava e semente 1

# Offsets para escalar as coordenadas no ruído de Perlin
xoffset = 0.01
yoffset = 0.01

pontos = []  # Lista para armazenar as posições dos pontos

running = True  # Flag para controlar o loop principal

# Função para inicializar os pontos aleatoriamente
def inicializar_pontos():
    print("Inicializando pontos...")
    for i in range(500):  # Cria 500 pontos
        ponto = (random.randint(0, width), random.randint(0, height))
        pontos.append(ponto)

# Função para desenhar os pontos na tela
def display_pontos():
    for ponto in pontos:
        pygame.draw.circle(screen, (255, 255, 255), ponto, 1)

# Função para atualizar as posições dos pontos baseado no ruído de Perlin
def atualizar_pontos():
    for i in range(len(pontos)):
        ponto = pontos[i]
        # Se o ponto sair da tela, reposiciona aleatoriamente
        if ponto[0] < 0 or ponto[0] >= width or ponto[1] < 0 or ponto[1] >= height:
            pontos[i] = (random.randint(0, width), random.randint(0, height))
        else:
            x, y = ponto
            # Calcula o valor do ruído para a posição atual
            n = noise([x * xoffset, y * yoffset])
            n = (n + 1) / 2  # Normaliza o ruído para entre [0, 1]
            angulo = n * (2 * math.pi)  # Converte para ângulo em radianos (0 a 2π)
            velocidade = 2  # Velocidade de movimento
            # Atualiza a posição usando trigonometria
            x += velocidade * math.cos(angulo)
            y += velocidade * math.sin(angulo)
            pontos[i] = (int(x), int(y))  # Converte para inteiros e atualiza a lista

# Inicializa os pontos
inicializar_pontos()
print("Pontos inicializados:", pontos)

# Loop principal do jogo
while running:    
    # Verifica eventos (como fechar a janela)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Cria um efeito de fade aplicando uma superfície semi-transparente preta
    # Isso faz os pontos anteriores desvanecerem lentamente, criando trilhas
    alpha_surface = pygame.Surface((width, height))
    alpha_surface.set_alpha(5)  # Transparência baixa para fade suave
    alpha_surface.fill((0, 0, 0))  # Preenche com preto
    screen.blit(alpha_surface, (0, 0))  # Aplica sobre a tela
    
    # Alternativa: limpar a tela completamente (descomente para remover fade)
    # screen.fill((0, 0, 0))
    
    # Atualiza as posições dos pontos
    atualizar_pontos()    
    # Desenha os pontos na tela
    display_pontos()
    # Atualiza a tela
    pygame.display.flip()
    # Limita a 60 FPS
    clock.tick(60)

# Finaliza o Pygame
pygame.quit()
