# Campo de Fluxo de Perlin (Perlin Flow Field)

Este projeto é uma simulação visual de um campo de fluxo usando ruído de Perlin. Pontos brancos se movem pela tela seguindo direções determinadas pelo ruído de Perlin, criando padrões orgânicos e fluidos.

## Funcionalidades

- **Inicialização de Pontos**: 500 pontos são criados aleatoriamente na tela.
- **Movimento Baseado em Perlin**: Cada ponto se move em uma direção calculada a partir do ruído de Perlin, criando trajetórias suaves.
- **Efeito de Fade**: Os pontos deixam trilhas que desvanecem lentamente, simulando movimento contínuo.
- **Controle de FPS**: A simulação roda a 60 quadros por segundo.

## Requisitos

- Python 3.x
- Bibliotecas:
  - `pygame`
  - `perlin-noise`

## Instalação

1. Instale as dependências:
   ```
   pip install pygame perlin-noise
   ```

2. Execute o script:
   ```
   python main.py
   ```

## Como Funciona

- O ruído de Perlin gera valores entre -1 e 1 para cada posição (x, y).
- Esses valores são normalizados para [0, 1] e convertidos em ângulos (0 a 2π).
- Cada ponto se move na direção do ângulo calculado, com velocidade constante.
- Se um ponto sair da tela, ele é reposicionado aleatoriamente.

## Personalização

- **Número de Pontos**: Altere o range em `inicializar_pontos()`.
- **Velocidade**: Modifique a variável `velocidade` em `atualizar_pontos()`.
- **Offsets**: Ajuste `xoffset` e `yoffset` para mudar a escala do ruído.
- **Fade**: Para remover o efeito de trilhas, descomente `screen.fill((0, 0, 0))` e comente o bloco de `alpha_surface`.

## Controles

- Feche a janela para sair da simulação.

## Licença

Este projeto é de código aberto e pode ser usado livremente.