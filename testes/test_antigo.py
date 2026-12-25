import contextlib, io, json, struct, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import antigo as A


def roda(*a):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        try: c = A.main([str(x) for x in a])
        except SystemExit as e: return e.code, s.getvalue() + str(e.code)
    return c, s.getvalue()


class T(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.p = Path(t.name) / "pratica"
        roda("exemplo", self.p); self.cartao, self.copia = self.p / "cartao", self.p / "copia"

    def copia_ok(self): self.assertEqual(roda("copiar", self.cartao, self.copia)[0], 0)

    def test_copia_e_conferencia(self):
        self.copia_ok(); c, s = roda("conferir", self.copia, "--cartao", self.cartao)
        self.assertEqual(c, 0); self.assertIn("Cópia inteira: 6", s); self.assertIn("igual ao original", s)

    def test_copia_estragada_e_avisada_e_nao_volta(self):
        self.copia_ok(); (self.copia / "arquivos/Navi/navi.ini").write_text("x")
        self.assertEqual(roda("conferir", self.copia)[0], 1)
        (self.cartao / "Navi/navi.exe").write_bytes(b"novo"); c, s = roda("devolver", self.copia, self.cartao, "--sim")
        self.assertIn("não está inteira", s); self.assertEqual((self.cartao / "Navi/navi.exe").read_bytes(), b"novo")

    def test_nao_copia_por_cima_nem_dentro(self):
        self.copia_ok(); self.assertIn("já tem conteúdo", roda("copiar", self.cartao, self.copia)[1])
        self.assertIn("fora do cartão", roda("copiar", self.cartao, self.cartao / "c")[1])

    def test_devolver_so_com_sim_e_mantem_o_novo(self):
        self.copia_ok(); f = self.cartao / "Navi/navi.ini"; original = f.read_bytes()
        f.write_text("mexido"); (self.cartao / "Navi/navi.exe").unlink(); (self.cartao / "teste.exe").write_bytes(b"1")
        c, s = roda("devolver", self.copia, self.cartao); self.assertIn("Nada foi escrito", s); self.assertEqual(f.read_text(), "mexido")
        c, s = roda("devolver", self.copia, self.cartao, "--sim"); self.assertIn("2 arquivo(s)", s)
        self.assertEqual(f.read_bytes(), original); self.assertTrue((self.cartao / "Navi/navi.exe").exists()); self.assertTrue((self.cartao / "teste.exe").exists())

    def test_devolver_nao_escreve_por_atalho(self):
        self.copia_ok(); fora = self.p / "fora"; fora.mkdir(); (fora / "navi.ini").write_text("meu")
        d = self.cartao / "Navi"; d.rename(self.p / "guardado"); d.symlink_to(fora)
        self.assertIn("atalho", roda("devolver", self.copia, self.cartao, "--sim")[1]); self.assertEqual((fora / "navi.ini").read_text(), "meu")

    def test_lista_com_caminho_para_fora(self):
        self.copia_ok(); m = self.copia / A.MANIFESTO; d = json.loads(m.read_text()); d["arquivos"]["../../x"] = {"tamanho": 1, "sha256": "0"}; m.write_text(json.dumps(d))
        self.assertIn("caminho estranho", roda("devolver", self.copia, self.cartao, "--sim")[1])

    def test_raiox(self):
        self.copia_ok(); s = roda("raiox", self.copia, "--salvar", self.p / "rx.md")[1]
        for t in ("Windows CE, processador ARM", "10/10/2023", "fundo.bmp: BMP 800x480, 24 bits", "destinos_recentes.dat", "navi.ini"): self.assertIn(t, s)
        self.assertIn("fora da cópia", roda("raiox", self.copia, "--salvar", self.copia / "arquivos/rx.md")[1])

    def test_sistemas(self):
        b = bytearray(A.exe_ce()); b[128 + 92:128 + 94] = struct.pack("<H", 2); self.assertEqual(A.programa(bytes(b)), ("Windows", "ARM"))
        elf = bytearray(64); elf[:6] = b"\x7fELF\x01\x01"; elf[18:20] = struct.pack("<H", 40); self.assertEqual(A.programa(bytes(elf)), ("Linux ou Android", "ARM"))
        self.assertEqual(A.programa(bytes(elf) + b"/usr/lib/ldqnx.so.2"), ("QNX", "ARM")); self.assertIsNone(A.programa(b"texto comum"))
        self.assertIsNone(A.imagem(b"BM")); self.assertIsNone(A.imagem(b"\xff\xd8\xff"))

    def test_botoes(self):
        c, s = roda("botoes", self.p / "registro.txt"); self.assertEqual(c, 0); self.assertIn("WM_KEYDOWN 0x000000D2", s); self.assertNotIn("WM_TIMER", s)
        self.assertIn("3 de 3 botões", s)

    def test_botao_mudo_e_repetido(self):
        r = self.p / "r.txt"; r.write_text("12:01:02 MARK_A\nMARK_B\n12:01:03 KEY 0x10\nMARK_C\nKEY 0x10\n")
        c, s = roda("botoes", r); self.assertEqual(c, 1); self.assertIn("Nenhum sinal chegou", s); self.assertIn("outros botões também", s); self.assertIn("0 de 3", s)
        r.write_text("KEY 0x10\n"); self.assertIn("MARK_", roda("botoes", r)[1])

    def test_telas(self):
        c, s = roda("telas", self.cartao, self.p / "telas-novas"); self.assertEqual(c, 1); self.assertIn("tamanho 800x90, era 800x72", s); self.assertIn("1 imagem(ns)", s)
        n = self.p / "telas-novas/Navi/skin"; (n / "barra.bmp").write_bytes(A.bmp(800, 72, (1, 2, 3))); self.assertEqual(roda("telas", self.cartao, self.p / "telas-novas")[0], 0)
        (n / "fundo.bmp").write_bytes(A.png(800, 480, (1, 2, 3))); self.assertIn("formato PNG, era BMP", roda("telas", self.cartao, self.p / "telas-novas")[1])

    def test_pedido_leva_travas_e_raiox(self):
        self.copia_ok(); roda("raiox", self.copia, "--salvar", self.p / "rx.md")
        s = roda("pedido", "--aparelho", "central de carro 2011", "--quero", "mapa na tela", "--raiox", self.p / "rx.md")[1]
        for t in ("central de carro 2011", "airbag", "volto atrás", "câmera de ré", "Windows CE"): self.assertIn(t, s)


if __name__ == "__main__": unittest.main()
