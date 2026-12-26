# Antigo com Cara de Novo: modernize um aparelho antigo com a IA

[![Antigo com Cara de Novo: um carro de 15 anos ganhou CarPlay com a ajuda da IA](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você tem um aparelho que ainda funciona, mas parou no tempo. Este kit gratuito ajuda você e a sua IA a dar a ele uma tela ou uma função nova, sem perder o original. A ideia vem de um caso real: com a ajuda da IA, um motorista pôs CarPlay e um painel novo num carro de 15 anos, mantendo a central de fábrica. O kit traz um programa que copia, examina, confere e devolve os arquivos do aparelho, um painel de carro simulado para treinar e o pedido pronto para a IA. Você precisa de um computador com Python, de uma IA que programa e de um aparelho seu com cartão ou USB. O kit foi testado em aparelho simulado, não num carro de verdade.

## 📖 Guia de uso

Guia completo: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/** · Painel simulado: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)**

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo (README e antigo.py). Me explique em linguagem simples o que o kit faz e o que ele não faz. Não instale nada antes do meu sim.
Depois do meu sim:
1. Baixe o kit nesta pasta, rode os testes e crie o aparelho de mentira com o comando exemplo. Me mostre a cópia, o raio-x, os botões e as telas, um por vez.
2. Me pergunte qual é o meu aparelho, o que ele controla e se é meu. Se controlar algo que possa machucar alguém, pare e me explique por quê.
3. Me guie para copiar o cartão dele. Só siga com a cópia conferida.
4. Faça o raio-x e me diga o que é certo, o que é palpite e o que pode ter dado meu.
5. Proponha o menor teste possível, ao lado do original. Diga como eu testo e como volto atrás.
Uma mudança por vez. Não troque os programas originais, não quebre proteção e não mande comprar peça antes do primeiro teste funcionar.
```

## Quanto custa

O guia, o kit e o painel simulado são grátis. Você precisa de uma IA que programa: o Codex, que vem nos planos do ChatGPT, ou o Claude Code, que vem nos planos pagos do Claude; confira o preço no site oficial. O kit não chama nenhum serviço pago. A peça, se for preciso, depende do aparelho.

## O que vem no kit

Este kit serve para você modernizar um aparelho antigo com a ajuda da IA, sem perder o original. Para isso, você recebe:

**Um programa que faz 7 coisas (`antigo.py`, respostas em português):**

| Peça | Para que serve |
|---|---|
| Copiar e conferir | guarda o cartão e prova que a cópia está igual |
| Devolver | põe de volta os arquivos originais, só com o seu sim |
| Raio-x | mostra o sistema, as imagens e o que pode ter dado seu |
| Botões | lê o registro e diz qual sinal é de qual botão |
| Telas | confere se as imagens novas cabem no lugar das antigas |
| Pedido | escreve o texto para a IA com 10 regras de segurança |
| Exemplo | cria um aparelho de mentira para treinar |

**E o que vem junto:**

- **[Painel simulado](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/)**: a tela antiga, a nova, o botão que falha e a câmera de ré, mais o teste “dá no meu aparelho?”.
- **[Ficha de vistoria](VISTORIA.md)**: para quem quer oferecer como serviço.
- **[Playbook](PLAYBOOK.md)**: como construir tudo do zero.
- **[12 testes automáticos](testes/)** do programa.

---

## Instalação técnica

Python 3.9 ou mais novo, sem dependências. Testado em Linux com Python 3.12 (25/12/2026); Mac e Windows não foram testados.

```bash
git clone https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo
cd antigo-com-cara-de-novo
python3 -m unittest discover -s testes

python3 antigo.py exemplo pratica
python3 antigo.py copiar pratica/cartao pratica/copia
python3 antigo.py raiox pratica/copia --salvar pratica/raiox.md
python3 antigo.py botoes pratica/registro.txt
python3 antigo.py telas pratica/cartao pratica/telas-novas
python3 antigo.py pedido --aparelho "central do carro, 2011" --quero "mapa do celular na tela" --raiox pratica/raiox.md
```

| Comando | Escreve onde | Saída 1 quando |
|---|---|---|
| `copiar <cartão> <cópia>` | só na cópia, que precisa ser uma pasta nova | algo impede uma cópia fiel |
| `conferir <cópia> [--cartao <pasta>]` | em lugar nenhum | a cópia mudou |
| `raiox <cópia> [--salvar x.md]` | só no arquivo do `--salvar`, fora da cópia | a pasta está vazia |
| `botoes <registro.txt>` | em lugar nenhum | algum botão ficou sem sinal próprio |
| `telas <originais> <novas>` | em lugar nenhum | formato, tamanho ou cores não batem |
| `devolver <cópia> <cartão> [--sim]` | no cartão, só com `--sim` | a cópia não está inteira |

**Formato do registro de botões:** uma linha `MARK_NOME` antes de cada aperto e, abaixo, o que chegou (`WM_KEYDOWN 0x000000D2`). Hora no começo da linha é ignorada. Um sinal só vale para um botão se aparecer em todos os apertos dele e em nenhum outro.

**O que o raio-x reconhece:** Windows CE, Windows, Linux, Android e QNX pelo cabeçalho dos programas; imagens BMP, PNG, GIF e JPG. São pistas, não certeza.

## O processo, do início ao fim

1. 🧠 **Você** responde às quatro perguntas do [painel simulado](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/) e decide se dá para seguir.
2. ⚙️ `antigo.py copiar` e `conferir` guardam o original.
3. ⚙️ `antigo.py raiox` diz o que há dentro. 🧠 Você tira o que tem dado seu.
4. ⚙️ `antigo.py pedido` escreve o pedido. 🤖 A IA cria o menor teste.
5. 🧠 Você testa no aparelho e conta o que viu.
6. 🧠 Você grava os botões. ⚙️ `antigo.py botoes` acha o sinal de cada um. 🤖 A IA liga os sinais.
7. 🤖 A IA redesenha as telas. ⚙️ `antigo.py telas` confere o tamanho.
8. ⚙️ Se algo falhar, `antigo.py devolver` põe o original de volta.

## Cuidados

Só tela, música, mapa e arquivos. Nada de freio, direção, airbag, motor, pressão, calor ou aparelho médico. Teste com o carro parado e a câmera de ré funcionando. CarPlay é marca da Apple, Windows é marca da Microsoft; este projeto não tem ligação com elas nem com fabricantes de carros ou adaptadores.

## Mais no ARCKHÉ AI

Conteúdo aberto e gratuito em [arckhe](https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo). Licença: veja [LICENSE](LICENSE).
