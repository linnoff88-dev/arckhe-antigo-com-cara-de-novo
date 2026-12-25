# Playbook: da pasta vazia ao kit funcionando

Para quem quer construir o próprio kit com o Codex ou o Claude Code, entendendo cada parte. Quem só quer usar pode partir do `antigo.py`.

## O desenho

```mermaid
flowchart LR
  C[Cartão do aparelho] -->|copiar| K[Cópia conferida]
  K -->|raio-x| R[Resumo sem conteúdo]
  R -->|pedido| I[A sua IA]
  I -->|menor teste| A[Aparelho]
  A -->|registro dos botões| I
  I -->|telas novas| T[Conferir tamanho]
  T --> A
  K -->|devolver| C
```

A cópia é o centro. Tudo sai dela, e é ela que permite voltar.

## A pasta

```
antigo-com-cara-de-novo/
  antigo.py        o programa: 8 comandos, sem dependências
  bancada/         o painel simulado: index.html, bancada.css, textos.js, bancada.js
  testes/          test_antigo.py
  VISTORIA.md      a ficha para quem atende outras pessoas
```

## Etapa 1: a cópia que se prova

```
Crie um programa em Python, sem dependências, com os comandos copiar, conferir e devolver. Copiar grava os arquivos numa pasta nova e a impressão digital SHA-256 de cada um. Conferir compara tudo. Devolver só escreve com --sim, recusa se a cópia mudou, põe de volta só o que mudou e nunca apaga arquivo novo. Não siga atalhos nem caminhos que saiam da pasta.
```

Pronto quando: você muda um arquivo do cartão de mentira, devolve, e ele volta igual.

## Etapa 2: o raio-x

```
Crie o comando raiox. Leia só o começo de cada arquivo. No cabeçalho dos programas do Windows, o campo "subsystem" igual a 9 quer dizer Windows CE; leia também o processador. Reconheça programas ELF, sinais de Android e QNX, e o tamanho e as cores de BMP, PNG, GIF e JPG. Separe os nomes que podem ter dado pessoal e os ligados a segurança. O resumo leva nomes, nunca conteúdo.
```

Pronto quando: o resumo do exemplo diz “Windows CE, processador ARM”.

## Etapa 3: os botões

```
Crie o comando botoes. O registro tem uma linha MARK_NOME antes de cada aperto e depois os sinais que chegaram. Um sinal é do botão se aparece em todos os apertos dele e em nenhum outro. Diga quando nenhum sinal chegou e quando o sinal é dividido com outro botão. Não chute.
```

Pronto quando: um sinal que aparece em todos os botões, como um relógio, não é dado a nenhum.

## Etapa 4: as telas

```
Crie o comando telas, que compara as imagens novas com as originais pelo nome, formato, largura, altura e cores, e diz o que está diferente.
```

Pronto quando: ele acha a barra de 90 pontos de altura no lugar da de 72.

## Etapa 5: o pedido

```
Crie o comando pedido. Ele junta o aparelho, o que eu quero e o raio-x num texto para a IA, com regras: trabalhar na cópia, menor teste primeiro, uma mudança por vez, como voltar, separar o testado do palpite e parar perto de qualquer coisa que possa machucar alguém.
```

## Etapa 6: a bancada

```
Crie uma página sem dependências com um painel de carro simulado: tela antiga, tela nova, botões do volante, câmera de ré e um gravador de sinais. O botão de próxima música falha na tela nova até eu gravar o sinal dele. A câmera de ré entra por cima de tudo e a tela anterior volta sozinha. Funcione no celular e pelo teclado.
```

## Etapa 7: os testes

```bash
python3 -m unittest discover -s testes
python3 antigo.py exemplo pratica
```

## Quando algo falha

| O que acontece | O que olhar |
|---|---|
| “já tem conteúdo” | escolha uma pasta nova para a cópia |
| “saiu diferente na cópia” | o cartão pode estar com defeito; tente outro leitor |
| O raio-x não acha programa | o sistema está dentro do aparelho; o cartão só tem dados |
| “Nenhum sinal chegou” | o botão usa outro fio; pare antes de abrir o volante |
| “só chegaram sinais que outros botões também mandam” | grave de novo, um botão por vez |
| A tela nova não abre no aparelho | confira sistema, processador, nome e tamanho das imagens; devolva o original |

## Manter

Guarde a cópia do original pelo tempo de vida do aparelho. Se mudar o aparelho de novo, faça uma cópia nova antes.
