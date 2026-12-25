#!/usr/bin/env python3
"""Antigo com Cara de Novo: ajuda você e a sua IA a modernizar a tela de um aparelho antigo sem perder o original.

  antigo.py exemplo  pratica                    cria um cartão de mentira para treinar
  antigo.py copiar   <cartão> <cópia>           guarda uma cópia conferida, arquivo por arquivo
  antigo.py conferir <cópia> [--cartao <pasta>] a cópia está inteira? o que mudou no cartão?
  antigo.py raiox    <cópia> [--salvar x.md]    que sistema é, o que dá para mudar, o que não mostrar à IA
  antigo.py botoes   <registro.txt>             qual sinal pertence a qual botão
  antigo.py telas    <originais> <novas>        as imagens novas cabem no lugar das antigas?
  antigo.py pedido   --aparelho "…" --quero "…" [--raiox x.md]   escreve o pedido para a IA
  antigo.py devolver <cópia> <cartão> [--sim]   põe o original de volta (sem --sim, só mostra)

Só Python 3.9+, sem instalar mais nada. Funciona sem internet e não envia nada a lugar nenhum.
Ele nunca escreve no aparelho: só o comando devolver escreve, e no cartão que você indicar.
"""
import argparse, hashlib, json, math, os, re, shlex, shutil, struct, sys, zlib
from collections import Counter, defaultdict
from pathlib import Path

MANIFESTO = "copia-conferida.json"
MAQUINAS = {0x14c: "x86", 0x166: "MIPS", 0x1a2: "SH3", 0x1a6: "SH4", 0x1c0: "ARM", 0x1c2: "ARM", 0x1c4: "ARM", 0x8664: "x64", 0xaa64: "ARM64"}
ELF_MAQ = {3: "x86", 8: "MIPS", 40: "ARM", 42: "SH", 62: "x64", 183: "ARM64"}
PESSOAL = re.compile(r"contact|phone|call|histor|favou?rit|address|agenda|contato|telefon|chamad|endere|destin|track|trip|gps.?log|\.nmea$|\.gpx$|user|senha|passw", re.I)
CRITICO = re.compile(r"airbag|\babs\b|brake|freio|steer|direcao|direção|\becu\b|engine|motor|injec|canbus|can_|alarm|valv|pressao|pressure", re.I)


def sai(msg):
    sys.exit("Parei: " + msg)


def pasta(p, nome):
    p = Path(p).expanduser()
    if not p.is_dir():
        sai(f"não achei a pasta {nome}: {p}")
    return p.resolve()


def arquivos(raiz):
    """Arquivos de verdade, em ordem. Atalho não é seguido: aparece na lista de fora."""
    dentro, fora = [], []
    for base, pastas, nomes in os.walk(raiz):
        for d in list(pastas):
            if (Path(base) / d).is_symlink():
                pastas.remove(d); fora.append(Path(base) / d)
        for n in nomes:
            f = Path(base) / n
            (dentro if f.is_file() and not f.is_symlink() else fora).append(f)
    return sorted(dentro), sorted(fora)


def digital(f):
    h = hashlib.sha256()
    with open(f, "rb") as a:
        for b in iter(lambda: a.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tam(n):
    for u in ("B", "KB", "MB"):
        if n < 1024:
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}".replace(".", ",")
        n /= 1024
    return f"{n:.1f} GB".replace(".", ",")


# ---------- cópia ----------
def copiar(a):
    de, para = pasta(a.cartao, "do cartão"), Path(a.copia).expanduser().resolve()
    if para == de or de in para.parents or para in de.parents:
        sai("a cópia precisa ficar em outro lugar, fora do cartão.")
    if para.exists() and (not para.is_dir() or any(para.iterdir())):
        sai(f"{para} já tem conteúdo. Escolha uma pasta nova, para não misturar com outra cópia.")
    dentro, fora = arquivos(de)
    if not dentro:
        sai("o cartão está vazio ou não abriu direito.")
    para.mkdir(parents=True, exist_ok=True)
    lista = {}
    for f in dentro:
        r = f.relative_to(de).as_posix()
        if r == MANIFESTO:
            sai(f"o cartão já tem um arquivo {MANIFESTO}. Ele parece ser uma cópia, não o original.")
        d = para / "arquivos" / r
        d.parent.mkdir(parents=True, exist_ok=True)
        antes = digital(f)
        shutil.copy2(f, d)
        if digital(d) != antes:
            sai(f"{r} saiu diferente na cópia. O cartão pode estar com defeito: não use esta cópia.")
        lista[r] = {"tamanho": f.stat().st_size, "sha256": antes}
    (para / MANIFESTO).write_text(json.dumps({"versao": 1, "arquivos": lista}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Cópia feita e conferida: {len(lista)} arquivos, {tam(sum(x['tamanho'] for x in lista.values()))}.")
    for f in fora:
        print(f"  ficou de fora (atalho ou arquivo especial): {f.relative_to(de)}")
    print("Guarde uma segunda cópia em outro lugar antes de mudar qualquer coisa.")


def manifesto(c):
    try:
        m = json.loads((c / MANIFESTO).read_text(encoding="utf-8"))["arquivos"]
    except (OSError, ValueError, KeyError, TypeError):
        sai(f"{c} não é uma cópia feita por este kit (falta {MANIFESTO} ou ele está estragado).")
    for r in m:
        p = Path(r)
        if p.is_absolute() or ".." in p.parts:
            sai(f"a lista da cópia tem um caminho estranho: {r}")
    return m


def problemas(c, m):
    ruim = []
    for r, x in m.items():
        f = c / "arquivos" / r
        if not f.is_file():
            ruim.append((r, "sumiu"))
        elif digital(f) != x["sha256"]:
            ruim.append((r, "mudou"))
    return ruim


def diferencas(cartao, m):
    atual = {f.relative_to(cartao).as_posix(): f for f in arquivos(cartao)[0]}
    mudou = [r for r in m if r in atual and digital(atual[r]) != m[r]["sha256"]]
    return mudou, [r for r in m if r not in atual], [r for r in atual if r not in m]


def conferir(a):
    c = pasta(a.copia, "da cópia"); m = manifesto(c); ruim = problemas(c, m)
    for r, q in ruim:
        print(f"  {q}: {r}")
    print(f"Cópia com problema em {len(ruim)} de {len(m)} arquivos. Não conte com ela." if ruim else f"Cópia inteira: {len(m)} arquivos iguais ao original.")
    if a.cartao:
        mudou, sumiu, novo = diferencas(pasta(a.cartao, "do cartão"), m)
        for nome, l in (("mudou no cartão", mudou), ("não está mais no cartão", sumiu), ("novo no cartão", novo)):
            for r in l:
                print(f"  {nome}: {r}")
        if not (mudou or sumiu or novo):
            print("O cartão está igual ao original.")
    return 1 if ruim else 0


def devolver(a):
    c, cartao = pasta(a.copia, "da cópia"), pasta(a.cartao, "do cartão")
    if cartao == c or c in cartao.parents or cartao in c.parents:
        sai("o cartão e a cópia precisam ser pastas separadas.")
    m = manifesto(c)
    if problemas(c, m):
        sai("a cópia não está inteira. Não vou pôr arquivo estragado no cartão. Rode conferir para ver quais.")
    mudou, sumiu, novo = diferencas(cartao, m)
    volta = sorted(mudou + sumiu)
    for r in volta:
        print(f"  {'volta' if a.sim else 'voltaria'} ao original: {r}")
    for r in novo:
        print(f"  fica no cartão, não estava na cópia: {r}")
    if not volta:
        print("Nada para devolver: os arquivos originais já estão no cartão."); return
    if not a.sim:
        print(f"Nada foi escrito. Para devolver {len(volta)} arquivo(s), repita com --sim."); return
    for r in volta:
        d = cartao / r
        for p in [d, *d.parents]:
            if p == cartao:
                break
            if p.is_symlink():
                sai(f"{r} passa por um atalho no cartão. Não escrevi por cima.")
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(c / "arquivos" / r, d)
        if digital(d) != m[r]["sha256"]:
            sai(f"{r} não gravou direito no cartão. Troque o cartão antes de ligar o aparelho.")
    print(f"Original de volta: {len(volta)} arquivo(s) gravados e conferidos.")


# ---------- raio-x ----------
def imagem(b):
    """(formato, largura, altura, cores) lidos do começo do arquivo, ou None."""
    try:
        if b[:2] == b"BM" and len(b) >= 30:
            w, h = struct.unpack("<ii", b[18:26]); return "BMP", abs(w), abs(h), f"{struct.unpack('<H', b[28:30])[0]} bits"
        if b[:8] == b"\x89PNG\r\n\x1a\n":
            w, h, bits, tipo = struct.unpack(">IIBB", b[16:26])
            return "PNG", w, h, f"{bits * {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(tipo, 1)} bits{' com transparência' if tipo in (4, 6) else ''}"
        if b[:4] == b"GIF8":
            w, h = struct.unpack("<HH", b[6:10]); return "GIF", w, h, "até 256 cores"
        if b[:3] == b"\xff\xd8\xff":
            i = 2
            while i + 9 < len(b):
                if b[i] != 0xFF:
                    i += 1; continue
                t = b[i + 1]
                if t == 0xFF: i += 1; continue
                if t in (1, *range(0xD0, 0xD9)): i += 2; continue
                if 0xC0 <= t <= 0xCF and t not in (0xC4, 0xC8, 0xCC):
                    h, w = struct.unpack(">HH", b[i + 5:i + 9]); return "JPG", w, h, f"{b[i + 9] * 8} bits"
                i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    except (struct.error, IndexError):
        pass
    return None


def programa(b):
    """(sistema, processador) de um executável, ou None."""
    try:
        if b[:2] == b"MZ" and len(b) >= 64:
            p = struct.unpack("<I", b[60:64])[0]
            if b[p:p + 4] != b"PE\0\0":
                return ("DOS ou Windows muito antigo", "?")
            maq = MAQUINAS.get(struct.unpack("<H", b[p + 4:p + 6])[0], "?")
            sub = struct.unpack("<H", b[p + 92:p + 94])[0]
            return ("Windows CE" if sub == 9 else "Windows", maq)
        if b[:4] == b"\x7fELF":
            fim = "<" if b[5] == 1 else ">"
            return ("QNX" if b"ldqnx" in b[:1 << 16] else "Linux ou Android", ELF_MAQ.get(struct.unpack(fim + "H", b[18:20])[0], "?"))
    except struct.error:
        pass
    return None


def embaralhado(b):
    """Conteúdo sem padrão nenhum: comprimido ou cifrado."""
    if len(b) < 4096:
        return False
    n = len(b)
    return -sum(q / n * math.log2(q / n) for q in Counter(b).values()) > 7.9


def analisa(raiz):
    r = {"sistemas": Counter(), "imagens": [], "ajustes": [], "pessoal": [], "critico": [], "fechado": [], "programas": [], "total": 0, "tamanho": 0}
    for f in arquivos(raiz)[0]:
        nome = f.relative_to(raiz).as_posix()
        if nome == MANIFESTO:
            continue
        r["total"] += 1; r["tamanho"] += f.stat().st_size
        with open(f, "rb") as a:
            b = a.read(1 << 18)
        if PESSOAL.search(nome): r["pessoal"].append(nome)
        if CRITICO.search(nome): r["critico"].append(nome)
        im, pr = imagem(b), programa(b)
        if im: r["imagens"].append((nome, *im))
        elif pr: r["programas"].append((nome, *pr)); r["sistemas"][pr] += 1
        elif f.name == "build.prop" or f.suffix.lower() == ".apk": r["sistemas"][("Android", "?")] += 1; r["programas"].append((nome, "Android", "?"))
        elif f.suffix.lower() in (".ini", ".xml", ".json", ".cfg", ".conf", ".txt", ".lua", ".qml", ".reg", ".properties"): r["ajustes"].append(nome)
        elif embaralhado(b): r["fechado"].append(nome)
    if any(s == "Android" for s, _ in r["sistemas"]):
        r["sistemas"] = Counter({k: v for k, v in r["sistemas"].items() if k[0] != "Linux ou Android"})
    return r


def raiox(a):
    c = pasta(a.copia, "da cópia")
    raiz = c / "arquivos" if (c / MANIFESTO).is_file() else c
    r = analisa(raiz)
    if not r["total"]:
        sai("a pasta está vazia.")
    L = ["# Raio-x do aparelho", "", f"{r['total']} arquivos, {tam(r['tamanho'])}.", "", "## Que sistema é", ""]
    if r["sistemas"]:
        for (s, m), n in r["sistemas"].most_common(3):
            L.append(f"- {s}{f', processador {m}' if m != '?' else ''}: {n} programa(s) mostram isso.")
        if any(s == "Windows CE" for s, _ in r["sistemas"]):
            L.append("- O Windows CE não recebe mais correções da Microsoft desde 10/10/2023. Não ligue este aparelho à internet sem necessidade.")
    else:
        L.append("- Não achei programa conhecido. O cartão pode ter só mapas ou músicas, e o sistema estar dentro do aparelho.")
    def lista(titulo, itens, vazio, teto=12):
        L.extend(["", f"## {titulo}", ""])
        L.extend([f"- {x}" for x in itens[:teto]] or [f"- {vazio}"])
        if len(itens) > teto: L.append(f"- … e mais {len(itens) - teto}.")
    lista("Imagens soltas (boas candidatas para mudar a tela)", [f"{n}: {f} {w}x{h}, {k}" for n, f, w, h, k in r["imagens"]], "Nenhuma. As imagens podem estar dentro dos programas.")
    lista("Arquivos de ajuste em texto", r["ajustes"], "Nenhum.")
    lista("Programas (não troque: teste um novo ao lado)", [f"{n} ({s}{', ' + m if m != '?' else ''})" for n, s, m in r["programas"]], "Nenhum.")
    lista("Comprimidos ou protegidos", r["fechado"], "Nenhum.")
    lista("Pode ter dado seu: olhe antes de mostrar à IA", r["pessoal"], "Nada pelo nome. Confira mesmo assim.")
    lista("Nome ligado a segurança: não mexa", r["critico"], "Nada pelo nome. Isso não garante que não exista.")
    L += ["", "O raio-x lê nomes e o começo de cada arquivo. Ele dá pistas, não certeza."]
    txt = "\n".join(L) + "\n"
    print(txt, end="")
    if a.salvar:
        s = Path(a.salvar).expanduser()
        if raiz in s.resolve().parents: sai("salve o raio-x fora da cópia, para ela continuar igual ao original.")
        s.write_text(txt, encoding="utf-8"); print(f"\nSalvo em {s}. Ele leva os nomes dos arquivos, nunca o conteúdo.")


# ---------- botões ----------
def le_registro(txt):
    """Blocos (botão, [sinais]). MARK_X abre um aperto; o que vem depois é o que chegou."""
    blocos, solto = [], []
    for linha in txt.splitlines():
        t = linha.split("#")[0].split()
        while t and re.fullmatch(r"\[?\d[\d:.,T-]*\]?", t[0]) and not t[0].startswith("0x"):
            t = t[1:]                       # hora no começo da linha
        if not t:
            continue
        m = re.fullmatch(r"MARK_(\w+)", t[0], re.I)
        if m: blocos.append((m[1].upper(), []))
        else: (blocos[-1][1] if blocos else solto).append((t[0].upper(), t[1].upper().replace("0X", "0x") if len(t) > 1 else "-"))
    return blocos, solto


def mapa_botoes(blocos, solto=()):
    por, total = defaultdict(list), Counter()
    for b, sinais in blocos:
        por[b].append(set(sinais)); total[b] += 1
    res = {}
    for b, vezes in por.items():
        outros = set(solto).union(*[s for o, v in por.items() if o != b for s in v])
        sempre = set.intersection(*vezes)
        res[b] = {"vezes": total[b], "certo": sorted(sempre - outros), "as_vezes": sorted(set.union(*vezes) - sempre - outros),
                  "dividido": sorted(sempre & outros), "mudo": not any(vezes)}
    return res


def botoes(a):
    try:
        blocos, solto = le_registro(Path(a.registro).expanduser().read_text(encoding="utf-8", errors="replace"))
    except OSError:
        sai(f"não consegui abrir {a.registro}")
    if not blocos:
        sai("não achei nenhuma linha MARK_. Marque o botão na tela, aperte o botão de verdade e só então salve.")
    res, falta = mapa_botoes(blocos, solto), 0
    for b, x in res.items():
        print(f"\n{b} (apertado {x['vezes']}x)")
        if x["mudo"]:
            print("  Nenhum sinal chegou. O botão pode falar por outro fio, que este programa não ouve."); falta += 1
        elif not x["certo"]:
            print("  Só chegaram sinais que outros botões também mandam. Grave de novo, um botão por vez."); falta += 1
        else:
            for n, k in x["certo"]:
                print(f"  sinal dele: {n} {k}")
            if x["vezes"] < 3: print("  Aperte pelo menos 3 vezes para ter mais segurança.")
        for n, k in x["as_vezes"]: print(f"  apareceu só às vezes (não use): {n} {k}")
    print(f"\n{len(res) - falta} de {len(res)} botões com sinal próprio." + ("" if falta else " Entregue esta lista à sua IA."))
    return 1 if falta else 0


# ---------- telas ----------
def telas(a):
    o, n = pasta(a.originais, "das originais"), pasta(a.novas, "das novas")
    def le(raiz):
        d = {}
        for f in arquivos(raiz)[0]:
            with open(f, "rb") as h: im = imagem(h.read(1 << 18))
            if im: d[f.relative_to(raiz).as_posix()] = (*im, f.stat().st_size)
        return d
    A, B = le(o), le(n)
    if not A: sai("não achei imagens na pasta das originais.")
    if not B: sai("não achei imagens na pasta das novas.")
    erros = 0
    for r, (f, w, h, k, s) in B.items():
        if r not in A:
            print(f"  ERRO  {r}: não existe no original. Confira o nome, inclusive maiúsculas."); erros += 1; continue
        F, W, H, K, S = A[r]; p = []
        if f != F: p.append(f"formato {f}, era {F}")
        if (w, h) != (W, H): p.append(f"tamanho {w}x{h}, era {W}x{H}")
        if k != K: p.append(f"cores {k}, eram {K}")
        if p: print(f"  ERRO  {r}: {'; '.join(p)}"); erros += 1
        else: print(f"  ok    {r}: {W}x{H}, {K}" + (f" (ficou {s / S:.1f}x mais pesada; teste a memória)".replace(".", ",", 1) if s > 2 * S else ""))
    for r in A:
        if r not in B: print(f"  fica a antiga: {r}")
    print(f"{erros} imagem(ns) com problema. Corrija antes de levar ao cartão." if erros else f"As {len(B)} imagens novas cabem no lugar das antigas.")
    return 1 if erros else 0


# ---------- pedido ----------
def pedido(a):
    rx = ""
    if a.raiox:
        try: rx = Path(a.raiox).expanduser().read_text(encoding="utf-8").strip()
        except OSError: sai(f"não consegui abrir {a.raiox}")
    print(f"""Quero modernizar a tela de um aparelho antigo que é meu, sem trocar o aparelho.

Aparelho: {a.aparelho}
O que eu quero: {a.quero}

Regras:
1. Trabalhe só na cópia dos arquivos. O original fica guardado e não é apagado nem trocado.
2. Primeiro me diga que sistema é, como você sabe disso e o que ainda é palpite.
3. Comece pelo menor teste possível: um programa novo, ao lado do original, que só mostra algo na tela e responde ao toque.
4. Uma mudança por vez. Antes de cada uma, diga o que muda, como eu testo no aparelho e como volto atrás.
5. Quando um botão não funcionar, não adivinhe: crie uma tela que grava o sinal. Eu marco o nome do botão, aperto e trago o registro.
6. Se eu precisar comprar uma peça, diga para que tipo de aparelho ela serve e para qual ela não serve, antes da compra.
7. Separe sempre o que você testou, o que só eu posso testar no aparelho e o que você não sabe.
8. Não mexa em nada que controle freio, direção, airbag, motor, pressão, temperatura de processo ou proteção de pessoas. Se o pedido chegar perto disso, pare e me avise.
9. Não quebre senha, licença ou proteção. Se um arquivo estiver protegido, me diga e procure outro caminho.
10. Funções que já existem, como a câmera de ré, têm de continuar aparecendo na hora certa. Coloque isso no teste.""")
    if rx: print("\nRaio-x dos arquivos (só nomes, sem conteúdo):\n\n" + rx)


# ---------- exemplo ----------
def bmp(w, h, cor):
    linha = bytes(cor[::-1]) * w; linha += b"\0" * (-len(linha) % 4)
    return b"BM" + struct.pack("<IHHI", 54 + len(linha) * h, 0, 0, 54) + struct.pack("<IiiHHIIiiII", 40, w, h, 1, 24, 0, len(linha) * h, 2835, 2835, 0, 0) + linha * h


def png(w, h, cor):
    p = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + p(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + p(b"IDAT", zlib.compress((b"\0" + bytes(cor) * w) * h)) + p(b"IEND", b"")


def exe_ce():
    """Só o cabeçalho de um programa de Windows CE: serve para o raio-x reconhecer, não roda em lugar nenhum."""
    b = bytearray(512); b[:2] = b"MZ"; b[60:64] = struct.pack("<I", 128); b[128:132] = b"PE\0\0"
    b[132:134] = struct.pack("<H", 0x1c2); b[128 + 92:128 + 94] = struct.pack("<H", 9)
    return bytes(b)


REGISTRO = """# registro de botões do exemplo (aparelho de mentira)
WM_TIMER 0x00000001
""" + "".join(f"MARK_{n} 0x00000001\nWM_KEYDOWN {k}\nWM_TIMER 0x00000001\nWM_KEYUP {k}\n" for _ in range(3) for n, k in (("PROXIMA", "0x000000D2"), ("ANTERIOR", "0x000000D3"), ("VOLUME", "0x000000AF")))


def exemplo(a):
    p = Path(a.pasta).expanduser()
    if p.exists() and any(p.iterdir()): sai(f"{p} já tem conteúdo. Escolha uma pasta nova.")
    for nome, dado in {"cartao/Navi/navi.exe": exe_ce(), "cartao/Navi/skin/fundo.bmp": bmp(800, 480, (20, 60, 190)), "cartao/Navi/skin/numeros.bmp": bmp(220, 32, (0, 220, 255)),
                       "cartao/Navi/skin/barra.bmp": bmp(800, 72, (40, 44, 52)), "cartao/Navi/navi.ini": b"[tela]\r\nlargura=800\r\naltura=480\r\n", "cartao/Navi/destinos_recentes.dat": b"exemplo\0" * 20,
                       "telas-novas/Navi/skin/fundo.bmp": bmp(800, 480, (16, 18, 24)), "telas-novas/Navi/skin/numeros.bmp": bmp(220, 32, (250, 250, 250)),
                       "telas-novas/Navi/skin/barra.bmp": bmp(800, 90, (24, 28, 36)), "registro.txt": REGISTRO.encode()}.items():
        f = p / nome; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(dado)
    print(f"Aparelho de mentira criado em {p}. Tente, nesta ordem:")
    for c in ("copiar {p}/cartao {p}/copia", "raiox {p}/copia", "botoes {p}/registro.txt", "telas {p}/cartao {p}/telas-novas"):
        print("  python3 antigo.py " + " ".join(shlex.quote(x.format(p=p)) for x in c.split()))
    print("Uma das telas novas tem um defeito de propósito. O último comando acha qual é.")


def main(argv=None):
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = q.add_subparsers(dest="cmd", required=True, metavar="comando")
    def c(nome, f, *args):
        x = s.add_parser(nome); x.set_defaults(f=f)
        for n, k in args: x.add_argument(n, **k)
    c("exemplo", exemplo, ("pasta", {})); c("copiar", copiar, ("cartao", {}), ("copia", {}))
    c("conferir", conferir, ("copia", {}), ("--cartao", {})); c("raiox", raiox, ("copia", {}), ("--salvar", {}))
    c("botoes", botoes, ("registro", {})); c("telas", telas, ("originais", {}), ("novas", {}))
    c("pedido", pedido, ("--aparelho", {"required": True}), ("--quero", {"required": True}), ("--raiox", {}))
    c("devolver", devolver, ("copia", {}), ("cartao", {}), ("--sim", {"action": "store_true"}))
    a = q.parse_args(argv)
    try: return a.f(a) or 0
    except PermissionError as e: sai(f"sem permissão para abrir {e.filename}.")


if __name__ == "__main__":
    sys.exit(main())
