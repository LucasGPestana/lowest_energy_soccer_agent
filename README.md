# Lowest Energy Soccer Agent

Um agente baseado em objetivos que precisa chegar ao gol com o menor gasto de energia.

## Contexto do Problema

Um jogador de futebol precisa marcar um gol para que sua equipe vença uma partida do campeonato nacional. Após um ataque adversário, seus companheiros permaneceram na defesa, deixando o jogador sozinho contra os defensores adversários. Como o jogador está cansado e a partida está próxima do fim, ele precisa encontrar o caminho que minimize o gasto de energia até o gol.

## Componentes do Problema

### Estado Inicial

O jogador inicia com a posse da bola em uma determinada posição do campo, enquanto os defensores adversários ocupam posições específicas entre o jogador e o gol.

### Estados

Cada estado representa a posição atual do jogador com a bola no campo.

### Ações

O jogador pode executar as seguintes ações:

- Mover para a esquerda;
- Mover para a direita;
- Mover para cima;
- Mover para a diagonal superior esquerda;
- Mover para a diagonal superior direita.

Movimentos diagonais consomem mais energia. O jogador não pode se mover para trás devido à limitação de tempo da partida.

### Modelo de Transição

Ao executar uma ação de movimento, o jogador passa para a região correspondente à direção escolhida, desde que ela não esteja ocupada por um defensor ou fora dos limites do campo.

### Teste de Objetivo

O objetivo é alcançado quando o jogador chega à posição do gol com a bola.

### Custo do Caminho

Movimento | Energia (J)
--------- | -----------
Direita | 1
Esquerda | 1
Cima | 1
Diagonal superior direita | 3
Diagonal superior esquerda | 3

## Limitações

- O jogador não pode se mover para trás;
- Os defensores não tem capacidade de se movimentar conforme o jogador se movimenta.


