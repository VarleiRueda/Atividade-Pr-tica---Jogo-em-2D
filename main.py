import pygame
import random
import os

pygame.init()

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

LARGURA = 900
ALTURA = 700

# Tamanho da tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Desvie dos Carrinhos!")

CARRO_LARGURA = 50
CARRO_ALTURA = 80

# Diretório base para recursos
base_dir = os.path.dirname(__file__)

# Caminhos para os recursos
musica_inicial_path = os.path.join(base_dir, "asset", "fool.mp3")  # Música da tela inicial
musica_jogo_path = os.path.join(base_dir, "asset", "grits.mp3")   # Música do jogo
imagem_path = os.path.join(base_dir, "asset", "image.png")
carro_imagem_path = os.path.join(base_dir, "asset", "carro.png")
carro_inimigo_imagem_path = os.path.join(base_dir, "asset", "carro.png")

# Carregar imagens dos carros
carro_imagem = pygame.image.load(carro_imagem_path)
carro_imagem = pygame.transform.scale(carro_imagem, (CARRO_LARGURA, CARRO_ALTURA))

carro_inimigo_imagem = pygame.image.load(carro_inimigo_imagem_path)
carro_inimigo_imagem = pygame.transform.scale(carro_inimigo_imagem, (CARRO_LARGURA, CARRO_ALTURA))

def desenhar_carro(x, y):
    tela.blit(carro_imagem, (x, y))

def desenhar_inimigos(inimigos):
    for inimigo in inimigos:
        tela.blit(carro_inimigo_imagem, (inimigo[0], inimigo[1]))

def desenhar_fundo():
    fundo = pygame.image.load(imagem_path)
    fundo = pygame.transform.scale(fundo, (LARGURA, ALTURA))
    tela.blit(fundo, (0, 0))

def gerar_inimigos(qtd):
    """Gera inimigos sem sobreposição."""
    inimigos = []
    tentativas_max = 100  # Limite para evitar loop infinito
    for _ in range(qtd):
        tentativas = 0
        while tentativas < tentativas_max:
            novo_x = random.randint(0, LARGURA - CARRO_LARGURA)
            novo_y = random.randint(-300, -50)
            # Verifica se há sobreposição
            sobrepoe = any(abs(novo_x - i[0]) < CARRO_LARGURA and abs(novo_y - i[1]) < CARRO_ALTURA for i in inimigos)
            if not sobrepoe:
                inimigos.append([novo_x, novo_y])
                break
            tentativas += 1
    return inimigos

def jogo():
    pygame.mixer.music.load(musica_jogo_path)
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    x_carro = LARGURA // 2 - CARRO_LARGURA // 2
    y_carro = ALTURA - 100
    velocidade_carro = 35

    mover_esquerda = mover_direita = False

    inimigos = gerar_inimigos(5)
    velocidade_inimigos = 20

    clock = pygame.time.Clock()
    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    mover_esquerda = True
                if evento.key == pygame.K_RIGHT:
                    mover_direita = True
            if evento.type == pygame.KEYUP:
                if evento.key == pygame.K_LEFT:
                    mover_esquerda = False
                if evento.key == pygame.K_RIGHT:
                    mover_direita = False

        # Movimento do jogador
        if mover_esquerda and x_carro > 0:
            x_carro -= velocidade_carro
        if mover_direita and x_carro < LARGURA - CARRO_LARGURA:
            x_carro += velocidade_carro

        # Movimento dos inimigos
        for inimigo in inimigos:
            inimigo[1] += velocidade_inimigos
            if inimigo[1] > ALTURA:
                inimigo[1] = random.randint(-300, -50)
                inimigo[0] = random.randint(0, LARGURA - CARRO_LARGURA)

        # Verifica colisão
        for inimigo in inimigos:
            if (inimigo[0] < x_carro < inimigo[0] + CARRO_LARGURA or inimigo[0] < x_carro + CARRO_LARGURA < inimigo[0] + CARRO_LARGURA) and \
               (inimigo[1] < y_carro < inimigo[1] + CARRO_ALTURA or inimigo[1] < y_carro + CARRO_ALTURA < inimigo[1] + CARRO_ALTURA):
                rodando = False

        desenhar_fundo()
        desenhar_carro(x_carro, y_carro)
        desenhar_inimigos(inimigos)

        pygame.display.update()
        clock.tick(60)

    pygame.mixer.music.stop()

def tela_inicial():
    pygame.mixer.music.load(musica_inicial_path)
    pygame.mixer.music.set_volume(0.1)
    pygame.mixer.music.play(-1)

    fonte = pygame.font.SysFont(None, 55)
    texto = fonte.render("Para jogar aperte ENTER", True, BRANCO)
    desenhar_fundo()
    tela.blit(texto, [LARGURA // 4, ALTURA // 3])
    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    esperando = False

    pygame.mixer.music.stop()

def main():
    tela_inicial()
    jogo()
    pygame.quit()

if __name__ == "__main__":
    main()
