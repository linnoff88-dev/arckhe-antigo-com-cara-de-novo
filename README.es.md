# Antigo com Cara de Novo: moderniza un aparato antiguo con la IA

[![Antigo com Cara de Novo: un auto de 15 años recibió CarPlay con la ayuda de la IA](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Tienes un aparato que todavía funciona, pero se quedó en el tiempo. Antigo com Cara de Novo ("Antiguo con Cara de Nuevo") es un kit gratuito que te ayuda, junto con tu IA, a darle una pantalla o una función nueva sin perder el original. La idea viene de un caso real: con la ayuda de la IA, un conductor puso CarPlay y un tablero nuevo en un auto de 15 años, manteniendo la central multimedia de fábrica. El kit trae un programa que copia, examina, verifica y devuelve los archivos del aparato, un tablero de auto simulado para practicar y el pedido listo para la IA. Necesitas una computadora con Python, una IA que programe y un aparato tuyo con tarjeta o USB. El kit se probó en un aparato simulado, no en un auto de verdad.

## 📖 Guía de uso

Guía completa: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/guia/es/** · Tablero simulado: **https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=es** · Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo (README y antigo.py). Explícame en lenguaje sencillo qué hace el kit y qué no hace. No instales nada antes de mi sí.
Después de mi sí:
1. Descarga el kit en esta carpeta, ejecuta las pruebas y crea el aparato de mentira con el comando exemplo. Muéstrame la copia, la radiografía, los botones y las pantallas, uno a la vez.
2. Pregúntame cuál es mi aparato, qué controla y si es mío. Si controla algo que pueda lastimar a alguien, detente y explícame por qué.
3. Guíame para copiar su tarjeta. Sigue solo con la copia verificada.
4. Haz la radiografía y dime qué está confirmado, qué es suposición y qué puede tener datos míos.
5. Propón la prueba más pequeña posible, al lado del original. Di cómo la pruebo y cómo vuelvo atrás.
Un cambio a la vez. No reemplaces los programas originales, no rompas protecciones y no me mandes a comprar piezas antes de que funcione la primera prueba.
```

## Cuánto cuesta

La guía, el kit y el tablero simulado son gratis. Necesitas una IA que programe: Codex, que viene en los planes de ChatGPT, o Claude Code, que viene en los planes pagos de Claude; consulta el precio en el sitio oficial. El kit no llama a ningún servicio pago. La pieza, si hace falta, depende del aparato.

## Qué incluye el kit

Este kit sirve para que modernices un aparato antiguo con la ayuda de la IA, sin perder el original. Para eso, recibes:

**Un programa que hace 7 cosas (`antigo.py`, respuestas en portugués):**

| Pieza | Para qué sirve |
|---|---|
| Copiar y verificar | guarda la tarjeta y prueba que la copia es igual |
| Devolver | pone de vuelta los archivos originales, solo con tu sí |
| Radiografía | muestra el sistema, las imágenes y lo que puede tener datos tuyos |
| Botones | lee el registro y dice qué señal es de qué botón |
| Pantallas | verifica si las imágenes nuevas caben en el lugar de las antiguas |
| Pedido | escribe el texto para la IA con 10 reglas de seguridad |
| Ejemplo | crea un aparato de mentira para practicar |

**Y lo que viene junto:**

- **[Tablero simulado](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=es)**: la pantalla antigua, la nueva, el botón que falla y la cámara de reversa, más la prueba “¿funciona en mi aparato?”.
- **[Ficha de inspección](VISTORIA.es.md)**: para quien quiere ofrecerlo como servicio.
- **[Playbook](PLAYBOOK.es.md)**: cómo construir todo desde cero.
- **[12 pruebas automáticas](testes/)** del programa.

---

## Instalación técnica

Python 3.9 o más reciente, sin dependencias. Probado en Linux con Python 3.12 (25/12/2026); Mac y Windows no se probaron.

```bash
git clone https://github.com/linnoff88-dev/arckhe-antigo-com-cara-de-novo
cd antigo-com-cara-de-novo
python3 -m unittest discover -s testes

python3 antigo.py exemplo pratica
python3 antigo.py copiar pratica/cartao pratica/copia
python3 antigo.py raiox pratica/copia --salvar pratica/raiox.md
python3 antigo.py botoes pratica/registro.txt
python3 antigo.py telas pratica/cartao pratica/telas-novas
python3 antigo.py pedido --aparelho "central multimedia del auto, 2011" --quero "mapa del celular en la pantalla" --raiox pratica/raiox.md
```

| Comando | Dónde escribe | Salida 1 cuando |
|---|---|---|
| `copiar <tarjeta> <copia>` | solo en la copia, que debe ser una carpeta nueva | algo impide una copia fiel |
| `conferir <copia> [--cartao <carpeta>]` | en ningún lugar | la copia cambió |
| `raiox <copia> [--salvar x.md]` | solo en el archivo de `--salvar`, fuera de la copia | la carpeta está vacía |
| `botoes <registro.txt>` | en ningún lugar | algún botón quedó sin señal propia |
| `telas <originales> <nuevas>` | en ningún lugar | el formato, el tamaño o los colores no coinciden |
| `devolver <copia> <tarjeta> [--sim]` | en la tarjeta, solo con `--sim` | la copia no está íntegra |

**Formato del registro de botones:** una línea `MARK_NOME` antes de cada pulsación y, debajo, lo que llegó (`WM_KEYDOWN 0x000000D2`). La hora al comienzo de la línea se ignora. Una señal solo vale para un botón si aparece en todas sus pulsaciones y en ninguna otra.

**Qué reconoce la radiografía:** Windows CE, Windows, Linux, Android y QNX por el encabezado de los programas; imágenes BMP, PNG, GIF y JPG. Son pistas, no certezas.

## El proceso, de principio a fin

1. 🧠 **Tú** respondes las cuatro preguntas del [tablero simulado](https://linnoff88-dev.github.io/arckhe-antigo-com-cara-de-novo/bancada/?l=es) y decides si se puede seguir.
2. ⚙️ `antigo.py copiar` y `conferir` guardan el original.
3. ⚙️ `antigo.py raiox` dice qué hay dentro. 🧠 Tú quitas lo que tiene datos tuyos.
4. ⚙️ `antigo.py pedido` escribe el pedido. 🤖 La IA crea la prueba más pequeña.
5. 🧠 Tú pruebas en el aparato y cuentas lo que viste.
6. 🧠 Tú grabas los botones. ⚙️ `antigo.py botoes` encuentra la señal de cada uno. 🤖 La IA conecta las señales.
7. 🤖 La IA rediseña las pantallas. ⚙️ `antigo.py telas` verifica el tamaño.
8. ⚙️ Si algo falla, `antigo.py devolver` pone el original de vuelta.

## Precauciones

Solo pantalla, música, mapa y archivos. Nada de frenos, dirección, airbag, motor, presión, calor o aparatos médicos. Prueba con el auto detenido y la cámara de reversa funcionando. CarPlay es marca de Apple, Windows es marca de Microsoft; este proyecto no tiene relación con ellas ni con fabricantes de autos o adaptadores.

## Más en ARCKHÉ AI

Contenido abierto y gratuito en [arckhe](https://arckhe). Licencia: consulta [LICENSE](LICENSE).
