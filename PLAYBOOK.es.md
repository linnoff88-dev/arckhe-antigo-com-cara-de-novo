# Playbook: de la carpeta vacía al kit funcionando

Para quien quiere construir su propio kit con Codex o Claude Code, entendiendo cada parte. Quien solo quiere usarlo puede partir de `antigo.py`.

## El diseño

```mermaid
flowchart LR
  C[Tarjeta del aparato] -->|copiar| K[Copia verificada]
  K -->|radiografía| R[Resumen sin contenido]
  R -->|pedido| I[Tu IA]
  I -->|prueba mínima| A[Aparato]
  A -->|registro de los botones| I
  I -->|pantallas nuevas| T[Verificar tamaño]
  T --> A
  K -->|devolver| C
```

La copia es el centro. Todo sale de ella, y es ella la que permite volver atrás.

## La carpeta

```
antigo-com-cara-de-novo/
  antigo.py        el programa: 8 comandos, sin dependencias
  bancada/         el tablero simulado: index.html, bancada.css, textos.js, bancada.js
  testes/          test_antigo.py
  VISTORIA.md      la ficha para quien atiende a otras personas
```

## Etapa 1: la copia que se demuestra

```
Crea un programa en Python, sin dependencias, con los comandos copiar, conferir y devolver. Copiar guarda los archivos en una carpeta nueva y la huella digital SHA-256 de cada uno. Conferir compara todo. Devolver solo escribe con --sim, se niega si la copia cambió, repone solo lo que cambió y nunca borra archivos nuevos. No sigas enlaces simbólicos ni rutas que salgan de la carpeta.
```

Listo cuando: cambias un archivo de la tarjeta de mentira, lo devuelves, y vuelve a quedar igual.

## Etapa 2: la radiografía

```
Crea el comando raiox. Lee solo el comienzo de cada archivo. En el encabezado de los programas de Windows, el campo "subsystem" igual a 9 quiere decir Windows CE; lee también el procesador. Reconoce programas ELF, señales de Android y QNX, y el tamaño y los colores de BMP, PNG, GIF y JPG. Separa los nombres que pueden tener datos personales y los relacionados con la seguridad. El resumen lleva nombres, nunca contenido.
```

Listo cuando: el resumen del ejemplo dice “Windows CE, processador ARM” (Windows CE, procesador ARM).

## Etapa 3: los botones

```
Crea el comando botoes. El registro tiene una línea MARK_NOME antes de cada pulsación y después las señales que llegaron. Una señal es del botón si aparece en todas sus pulsaciones y en ningún otro botón. Indica cuándo no llegó ninguna señal y cuándo la señal se comparte con otro botón. No adivines.
```

Listo cuando: una señal que aparece en todos los botones, como un reloj, no se le asigna a ninguno.

## Etapa 4: las pantallas

```
Crea el comando telas, que compara las imágenes nuevas con las originales por nombre, formato, ancho, alto y colores, y dice qué es diferente.
```

Listo cuando: encuentra la barra de 90 puntos de alto en lugar de la de 72.

## Etapa 5: el pedido

```
Crea el comando pedido. Reúne el aparato, lo que quiero y la radiografía en un texto para la IA, con reglas: trabajar en la copia, la prueba mínima primero, un cambio a la vez, cómo volver atrás, separar lo probado de lo supuesto y detenerse cerca de cualquier cosa que pueda lastimar a alguien.
```

## Etapa 6: el tablero simulado

```
Crea una página sin dependencias con un panel de auto simulado: pantalla antigua, pantalla nueva, botones del volante, cámara de reversa y un grabador de señales. El botón de siguiente canción falla en la pantalla nueva hasta que yo grabe su señal. La cámara de reversa aparece por encima de todo y la pantalla anterior vuelve sola. Debe funcionar en el celular y con el teclado.
```

## Etapa 7: las pruebas

```bash
python3 -m unittest discover -s testes
python3 antigo.py exemplo pratica
```

## Cuando algo falla

| Lo que sucede | Qué revisar |
|---|---|
| “já tem conteúdo” (ya tiene contenido) | elige una carpeta nueva para la copia |
| “saiu diferente na cópia” (salió diferente en la copia) | la tarjeta puede estar defectuosa; prueba con otro lector |
| La radiografía no encuentra ningún programa | el sistema está dentro del aparato; la tarjeta solo tiene datos |
| “Nenhum sinal chegou” (No llegó ninguna señal) | el botón usa otro cable; detente antes de abrir el volante |
| “só chegaram sinais que outros botões também mandam” (solo llegaron señales que otros botones también envían) | graba de nuevo, un botón a la vez |
| La pantalla nueva no abre en el aparato | verifica el sistema, el procesador, el nombre y el tamaño de las imágenes; devuelve el original |

## Mantener

Guarda la copia del original durante toda la vida útil del aparato. Si vuelves a modificar el aparato, haz antes una copia nueva.
