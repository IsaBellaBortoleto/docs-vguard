"""Gera esquematico_simplificado.svg: cada módulo do V-GUARD com as suas portas e as ligações.

    python gen_esquematico.py

As ligações seguem os diagramas 05, 06 e 07 (mermaid/versao2). Só a biblioteca padrão.
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "esquematico_simplificado.svg")

W, H = 2080, 930

STYLE = """
.bg{fill:#fff}
.block{fill:#fff;stroke:#264653;stroke-width:1.6}
.pinsq{fill:#fff;stroke:#264653;stroke-width:1.4}
.wire{fill:none;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.cable{stroke-width:4.5}
.comp{fill:#fff;stroke:#1f1f1f;stroke-width:1.6}
.compline{stroke:#1f1f1f;stroke-width:1.6;fill:none}
.c12{stroke:#9B2226}.c5v{stroke:#E63946}.c33{stroke:#F77F00}.cgnd{stroke:#333}
.cusb{stroke:#6A4C93}.ci2c{stroke:#2A9D8F}.cspi{stroke:#1D4ED8}.cuart{stroke:#B5179E}
.ccan{stroke:#8D6E63}.ccsi{stroke:#6B7280}.cant{stroke:#1f1f1f}
.d12{fill:#9B2226}.d5v{fill:#E63946}.d33{fill:#F77F00}.dgnd{fill:#333}
text{font-family:"Segoe UI",Arial,sans-serif;fill:#1f1f1f}
.t{font-size:13px}.tb{font-size:15px;font-weight:700}.ts{font-size:12px;fill:#555}
.tt{font-size:24px;font-weight:700}.tst{font-size:14px;fill:#555}
"""


def e(s):
    return html.escape(str(s), quote=True)


def t(x, y, s, cls="t", anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}">{e(s)}</text>'


def wire(pts, cls, cable=False):
    p = " ".join(f"{x:g},{y:g}" for x, y in pts)
    return f'<polyline class="wire {cls}{" cable" if cable else ""}" points="{p}"/>'


def dot(x, y, cls):
    return f'<circle class="{cls}" cx="{x:g}" cy="{y:g}" r="4"/>'


def block(x, y, w, h, name, subs=(), nx=None, ny=None, anchor="start"):
    """Caixa do módulo. O nome vai em (nx, ny); sem eles, no canto de cima à esquerda."""
    nx = x + 14 if nx is None else nx
    ny = y + 24 if ny is None else ny
    s = [f'<rect class="block" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="6"/>', t(nx, ny, name, "tb", anchor)]
    s += [t(nx, ny + 18 * (i + 1), sub, "ts", anchor) for i, sub in enumerate(subs)]
    return "".join(s)


def pin(x, y, side, label):
    """Porta na borda da caixa: side é a borda (l, r, t, b) e o nome fica do lado de dentro."""
    s = f'<rect class="pinsq" x="{x-4:g}" y="{y-4:g}" width="8" height="8"/>'
    if side == "r":
        return s + t(x - 10, y + 4, label, "t", "end")
    if side == "l":
        return s + t(x + 10, y + 4, label)
    if side == "t":
        return s + t(x, y + 20, label, "t", "middle")
    return s + t(x, y - 11, label, "t", "middle")


def gnd(x, y):
    """Símbolo de terra pendurado em (x, y)."""
    return (f'<line class="compline" x1="{x}" y1="{y}" x2="{x}" y2="{y+8}"/>'
            f'<line class="compline" x1="{x-10}" y1="{y+8}" x2="{x+10}" y2="{y+8}"/>'
            f'<line class="compline" x1="{x-6}" y1="{y+12}" x2="{x+6}" y2="{y+12}"/>'
            f'<line class="compline" x1="{x-2}" y1="{y+16}" x2="{x+2}" y2="{y+16}"/>')


def gnd_stub(x, y, dx):
    """Fio curto saindo da porta GND (dx para o lado) até um símbolo de terra."""
    return wire([(x, y), (x + dx, y)], "cgnd") + gnd(x + dx, y)


def fuse(x, y):
    return (f'<rect class="comp" x="{x-18}" y="{y-7}" width="36" height="14" rx="2"/>'
            f'<line class="compline" x1="{x-18}" y1="{y}" x2="{x+18}" y2="{y}"/>')


def cap(x, y):
    """Capacitor vertical com as placas em y-4 e y+4."""
    return (f'<line class="compline" x1="{x-12}" y1="{y-4}" x2="{x+12}" y2="{y-4}"/>'
            f'<line class="compline" x1="{x-12}" y1="{y+4}" x2="{x+12}" y2="{y+4}"/>')


def antenna(x, y, label, left=False):
    """Antena sobre (x, y): haste até y-34 e triângulo no topo. O nome fica à direita, ou à esquerda."""
    lx, anchor = (x - 18, "end") if left else (x + 18, "start")
    return (wire([(x, y), (x, y - 34)], "cant")
            + f'<polygon class="comp" points="{x-11},{y-52} {x+11},{y-52} {x},{y-34}"/>'
            + t(lx, y - 40, label, "t", anchor) + t(lx, y - 24, "fora do gabinete", "ts", anchor))


def legend(x, y):
    items = [("c12", "12 V"), ("c5v", "5 V"), ("c33", "3,3 V"), ("cgnd", "GND"), ("cusb", "USB"),
             ("ci2c", "I²C"), ("cspi", "SPI"), ("cuart", "PWRKEY"), ("ccan", "CAN"), ("ccsi", "CSI")]
    s = [t(x, y, "LEGENDA", "tb")]
    for i, (cls, label) in enumerate(items):
        cx, cy = x + (i % 5) * 130, y + 28 + (i // 5) * 28
        s.append(wire([(cx, cy), (cx + 34, cy)], cls))
        s.append(t(cx + 42, cy + 4, label))
    s.append(f'<rect class="pinsq" x="{x-4}" y="{y+80}" width="8" height="8"/>')
    s.append(t(x + 14, y + 89, "porta do módulo"))
    s.append(f'<line class="wire c5v cable" x1="{x+170}" y1="{y+84}" x2="{x+204}" y2="{y+84}"/>')
    s.append(t(x + 212, y + 89, "traço grosso: cabo"))
    s.append(gnd(x + 380, y + 76))
    s.append(t(x + 396, y + 89, "GND comum"))
    return "".join(s)


def build():
    b = [f'<rect class="bg" width="{W}" height="{H}"/>',
         t(40, 44, "Esquemático simplificado do V-GUARD", "tt"),
         t(40, 68, "As portas de cada módulo e as ligações entre eles. Pinos conforme os diagramas 05, 06 e 07.", "tst")]

    # ---------- alimentação ----------
    b.append(block(40, 100, 190, 130, "12 V DO CARRO", ["acendedor (desliga", "junto com a chave)"]))
    b.append(pin(230, 185, "r", "+12 V"))
    b.append(pin(230, 212, "r", "GND"))
    b.append(gnd_stub(230, 212, 26))
    b.append(wire([(230, 185), (272, 185)], "c12"))
    b.append(fuse(290, 185))
    b.append(t(290, 168, "fusível", "ts", "middle"))
    b.append(wire([(308, 185), (380, 185)], "c12"))
    b.append(dot(340, 185, "d12"))
    b.append(wire([(340, 185), (340, 385), (380, 385)], "c12"))

    b.append(block(380, 100, 200, 130, "CARREGADOR USB", ["veicular 54 W, 12 V → 5 V"]))
    b.append(pin(380, 185, "l", "IN · 12 V"))
    b.append(pin(380, 212, "l", "GND"))
    b.append(gnd_stub(380, 212, -20))
    b.append(pin(580, 185, "r", "USB-C · 5 V"))
    b.append(wire([(580, 185), (720, 185)], "c5v", cable=True))
    b.append(t(650, 175, "cabo USB-C", "ts", "middle"))

    b.append(block(380, 300, 200, 130, "CONVERSOR LM2596", ["12 V → 5 V, ramo só do 4G"]))
    b.append(pin(380, 385, "l", "IN+ · 12 V"))
    b.append(pin(380, 412, "l", "IN−"))
    b.append(gnd_stub(380, 412, -20))
    b.append(pin(580, 385, "r", "OUT+ · 5 V"))
    b.append(pin(580, 412, "r", "OUT−"))
    b.append(gnd_stub(580, 412, 20))
    b.append(wire([(580, 385), (680, 385), (680, 600), (580, 600)], "c5v"))
    b.append(dot(640, 385, "d5v"))
    b.append(wire([(640, 385), (640, 426)], "c5v"))
    b.append(cap(640, 430))
    b.append(wire([(640, 434), (640, 446)], "cgnd"))
    b.append(gnd(640, 446))
    b.append(t(612, 470, "capacitor", "ts", "middle"))
    b.append(t(612, 484, "reservatório", "ts", "middle"))

    # ---------- 4G ----------
    b.append(block(380, 560, 200, 180, "MÓDULO 4G E GPS", ["A7670SA, com chip", "de dados"]))
    b.append(pin(580, 600, "r", "VIN · 5 V"))
    b.append(pin(580, 630, "r", "GND"))
    b.append(gnd_stub(580, 630, 20))
    b.append(pin(580, 670, "r", "USB"))
    b.append(wire([(580, 670), (720, 670)], "cusb", cable=True))
    b.append(t(650, 660, "cabo USB", "ts", "middle"))
    # A Pi liga o modem: GPIO → transistor → PWRKEY
    b.append(pin(580, 710, "r", "PWRKEY"))
    b.append(wire([(580, 710), (720, 710)], "cuart"))
    b.append(f'<rect class="comp" x="630" y="700" width="40" height="20" rx="3"/>')
    b.append(t(650, 736, "transistor", "ts", "middle"))
    b.append(pin(380, 660, "l", "ANT GNSS"))
    b.append(wire([(380, 660), (320, 660)], "cant"))
    b.append(antenna(320, 660, "antena GNSS", left=True))
    b.append(pin(380, 710, "l", "ANT 4G"))
    b.append(wire([(380, 710), (270, 710)], "cant"))
    b.append(antenna(270, 710, "antena 4G", left=True))

    # ---------- Raspberry Pi ----------
    b.append(block(720, 100, 280, 640, "RASPBERRY PI 4",
                   ["visão, eventos e envio", "Wi-Fi integrado", "microSD 128 GB no slot interno"],
                   nx=860, ny=380, anchor="middle"))
    b.append(pin(720, 185, "l", "USB-C · 5 V"))
    b.append(pin(720, 670, "l", "USB 2.0 · porta 1"))
    b.append(pin(720, 710, "l", "GPIO · liga o modem"))
    b.append(pin(1000, 185, "r", "USB 2.0 · porta 0"))
    b.append(pin(860, 740, "b", "CSI"))

    # ---------- câmera ----------
    b.append(wire([(860, 740), (860, 800)], "ccsi", cable=True))
    b.append(t(872, 774, "cabo flat CSI", "ts"))
    b.append(block(760, 800, 200, 90, "CÂMERA OV5647", ["LEDs IR · fora do gabinete"], nx=860, ny=850, anchor="middle"))
    b.append(pin(860, 800, "t", "CSI"))

    # ---------- ESP32 ----------
    b.append(wire([(1000, 185), (1160, 185)], "cusb", cable=True))
    b.append(t(1080, 168, "cabo USB:", "ts", "middle"))
    b.append(t(1080, 210, "dados, 5 V e GND", "ts", "middle"))
    b.append(block(1160, 100, 260, 600, "ESP32", ["aquisição dos", "dados do carro"], nx=1176, ny=260))
    b.append(pin(1160, 185, "l", "USB · CP2102"))
    esp_imu = [(125, "3V3", "VCC", "c33"), (165, "GPIO21 · SDA", "SDA", "ci2c"),
               (200, "GPIO22 · SCL", "SCL", "ci2c"), (235, "GND", "GND", "cgnd")]
    for y, esp_label, imu_label, cls in esp_imu:
        b.append(pin(1420, y, "r", esp_label))
        b.append(pin(1560, y, "l", imu_label))
        b.append(wire([(1420, y), (1560, y)], cls))
    b.append(t(1490, 155, "I²C", "ts", "middle"))
    # CS no 3V3 (modo I²C) e SDO no GND (endereço 0x53)
    b.append(dot(1525, 125, "d33"))
    b.append(wire([(1525, 125), (1525, 145), (1560, 145)], "c33"))
    b.append(pin(1560, 145, "l", "CS"))
    b.append(dot(1525, 235, "dgnd"))
    b.append(wire([(1525, 235), (1525, 255), (1560, 255)], "cgnd"))
    b.append(pin(1560, 255, "l", "SDO"))

    esp_can = [(310, "GPIO25 · CS", "CS", "cspi"), (340, "GPIO23 · MOSI", "SI", "cspi"),
               (370, "GPIO19 · MISO", "SO", "cspi"), (400, "GPIO18 · SCK", "SCK", "cspi"),
               (430, "VIN · 5 V", "VCC", "c5v"), (460, "GND", "GND", "cgnd")]
    for y, esp_label, can_label, cls in esp_can:
        b.append(pin(1420, y, "r", esp_label))
        b.append(pin(1560, y, "l", can_label))
        b.append(wire([(1420, y), (1560, y)], cls))
    # Sem conversor de nível (confirmado pela equipe em 13/12): o SPI do módulo CAN vai direto ao ESP32.
    # # conversor de nível por cima dos fios do SPI: 3,3 V do lado do ESP32, 5 V do lado do módulo CAN
    # b.append(t(1490, 290, "conversor de nível", "ts", "middle"))
    # b.append('<rect class="comp" x="1450" y="298" width="80" height="114" rx="4"/>')
    # b.append(t(1490, 340, "3,3 V", "t", "middle"))
    # b.append(t(1490, 358, "↔", "t", "middle"))
    # b.append(t(1490, 376, "5 V", "t", "middle"))

    # ---------- cartão microSD do ESP32 ----------
    esp_sd = [(530, "GPIO26 · CS", "CS", "cspi"), (560, "GPIO33 · MOSI", "MOSI", "cspi"),
              (590, "GPIO32 · MISO", "MISO", "cspi"), (620, "GPIO27 · SCK", "SCK", "cspi"),
              (650, "3V3", "VCC", "c33"), (680, "GND", "GND", "cgnd")]
    for y, esp_label, sd_label, cls in esp_sd:
        b.append(pin(1420, y, "r", esp_label))
        b.append(pin(1560, y, "l", sd_label))
        b.append(wire([(1420, y), (1560, y)], cls))
    b.append(t(1490, 520, "SPI do cartão", "ts", "middle"))
    b.append(block(1560, 505, 240, 195, "MÓDULO MICROSD", ["cartão do ESP32", "grava os dados do carro"],
                   nx=1640, ny=560))

    # ---------- IMU ----------
    b.append(block(1560, 100, 240, 175, "ADXL345", ["acelerômetro de 3 eixos", "I²C · CS no 3V3",
                                                     "SDO no GND: endereço 0x53"], nx=1625, ny=165))

    # ---------- módulo CAN ----------
    b.append(block(1560, 285, 240, 200, "MÓDULO CAN", ["MCP2515 + TJA1050", "SPI · 5 V"],
                   nx=1625, ny=315))
    b.append(pin(1800, 360, "r", "CAN-H"))
    b.append(pin(1800, 400, "r", "CAN-L"))

    # ---------- tomada OBD-II ----------
    b.append(wire([(1800, 360), (1900, 360)], "ccan"))
    b.append(wire([(1800, 400), (1900, 400)], "ccan"))
    b.append(t(1850, 424, "500 kbit/s", "ts", "middle"))
    b.append(block(1900, 300, 160, 170, "TOMADA OBD-II", nx=1980, ny=325, anchor="middle"))
    b.append(t(1980, 436, "no carro", "ts", "middle"))
    b.append(t(1980, 454, "pino 16: +12 V", "ts", "middle"))
    b.append(pin(1900, 360, "l", "6 · CAN-H"))
    b.append(pin(1900, 400, "l", "14 · CAN-L"))

    # ---------- legenda e notas ----------
    b.append(legend(40, 790))
    notes = ["Todos os GND são o mesmo ponto (GND comum).",
             "O cabo USB entre a Pi e o ESP32 leva os dados, o 5 V e o GND: sem fios de UART nem fusível nessa linha.",
             "O GPS é o do próprio módulo 4G: a antena GNSS liga direto nele. A Pi liga o modem pelo PWRKEY.",
             # "O conversor de nível protege o ESP32 (3,3 V) dos 5 V do módulo CAN.",
             "O microSD de 128 GB da Pi fica no slot interno e não aparece como ligação."]
    b.append(t(1160, 800, "NOTAS", "tb"))
    b += [t(1160, 826 + 22 * i, n) for i, n in enumerate(notes)]

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Esquemático simplificado do V-GUARD">'
            f"<style>{STYLE}</style>{''.join(b)}</svg>\n")


if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(build())
    print(OUT)
