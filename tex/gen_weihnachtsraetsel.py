# Weihnachtsrätsel, kurze Fassung (verdeckte Probeklausur Zuordnungen, Mathe 7 G-Kurs) und Lösung.
# Erzeugt weihnachtsraetsel.tex und weihnachtsraetsel-loesung.tex. Jede Datei hat ihre eigene Präambel.
# Tabellen und Pfeile wie im Blatt Zweisatz und Dreisatz (gen_dreisatz.py).

PRE = r"""% !TeX program = xelatex
\documentclass{article}
\usepackage[a4paper,top=11mm,bottom=10mm,left=12.7mm,right=12.7mm]{geometry}
\usepackage{fontspec}
\usepackage{xcolor}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,bending,shapes.geometric}
\usepackage{ragged2e}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\hyphenpenalty=10000
\exhyphenpenalty=10000
\emergencystretch=3em
\setmainfont{SourceSans3}[Path=fonts/, Extension=.otf, UprightFont=*-Regular, BoldFont=*-Bold]
\renewcommand\normalsize{\fontsize{13}{19}\selectfont}
\newcommand\klein{\fontsize{11}{14}\selectfont}
\definecolor{ink}{HTML}{1F1D1A}
\definecolor{kopf}{HTML}{E6E6E6}
\definecolor{feld}{HTML}{DDDDDD}
\definecolor{gitter}{HTML}{B4B4B4}
\definecolor{grau}{HTML}{8A8A8A}
\newcommand\titel[1]{{\bfseries\fontsize{28}{30}\selectfont #1\par}\vspace{2.5mm}\hrule height 1.2pt\vspace{4mm}}
\newcommand\aufgabe[2]{\par\noindent\begin{tikzpicture}[baseline=(n.base)]
  \node[circle,fill=ink,text=white,minimum size=7mm,inner sep=0,font=\bfseries\fontsize{12}{12}\selectfont] (n) {#1};
  \end{tikzpicture}\hspace{2.5mm}\textbf{#2}\par\vspace{2.5mm}}
% Codekreis: Das Ergebnis daneben steht in der Codetabelle.
\newcommand\code[1]{\tikz[baseline=(c.base)]\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{10}{10}\selectfont] (c) {#1};}
\newcommand\stern{\tikz[baseline=-0.6ex]{\node[circle,fill=ink,inner sep=0pt,minimum size=7mm]{};\node[star,star points=5,star point ratio=2.3,fill=white,inner sep=0pt,minimum size=4.4mm]{};}}
\newcommand\kasten{\tikz[baseline=-0.5mm]\draw[line width=0.8pt,draw=ink] (0,-0.5mm) rectangle (3.8mm,3.3mm);}
\newcommand\linie[1]{\tikz[baseline=0pt]\draw[line width=0.8pt,draw=ink] (0,-0.9mm) -- (#1,-0.9mm);}
\newcommand\rest{\leaders\hrule height -0.62mm depth 0.9mm\hfill\null}
\newcommand\entspricht{$\mathrel{\widehat{=}}$}
\AtBeginDocument{\normalsize\RaggedRight\color{ink}}
\begin{document}
"""

ARR = "-{Stealth[length=2.6mm,width=2.4mm,bend]}"
GROSS = dict(cw=21, hh=12, rh=12, rx=5, bw=9, bh=7, gap=7, font=r"\klein", sarr=ARR)
KLEIN = dict(cw=16, hh=12, rh=6.5, rx=3.2, bw=6, bh=5, gap=4.5, font=r"\fontsize{8.5}{10}\selectfont",
             sarr="-{Stealth[length=1.7mm,width=1.6mm,bend]}")


def ztab(x0, y0, heads, rows, arrows, slots=(), bold=(), vfont="", lab="feld", m=GROSS):
    """Senkrechte Zuordnungstabelle, obere linke Ecke (x0, y0) in mm.
    rows: [(links, rechts)]. arrows: [(von, nach, seite -1 links / 1 rechts, text oder None)].
    slots: [(zeile, spalte, nummer)] setzt einen Codekreis in die Ecke der Zelle.
    lab: "feld" graues Feld mit Text (leer zum Ausfüllen), "frei" nur Text ohne Feld (Emils Rechnung)."""
    cw, hh, rh = m["cw"], m["hh"], m["rh"]
    n = len(rows); W = 2 * cw; B = y0 - hh - n * rh
    s = [rf"\fill[kopf] ({x0},{y0}) rectangle ({x0+W},{y0-hh});",
         rf"\draw ({x0},{y0}) rectangle ({x0+W},{B});",
         rf"\draw ({x0+cw},{y0}) -- ({x0+cw},{B});",
         rf"\draw ({x0},{y0-hh}) -- ({x0+W},{y0-hh});"]
    for i in range(1, n):
        s.append(rf"\draw[line width=0.7pt] ({x0},{y0-hh-i*rh}) -- ({x0+W},{y0-hh-i*rh});")
    if heads:
        for j, t in enumerate(heads):
            s.append(rf"\node[text width={cw-1}mm,align=center,font=\bfseries{m['font']}] at ({x0+(j+.5)*cw},{y0-hh/2}) {{{t}}};")
    for i, (l, r) in enumerate(rows):
        y = y0 - hh - (i + .5) * rh
        for j, v in enumerate((l, r)):
            if v:
                v = rf"\textbf{{{v}}}" if (i, j) in bold else v
                s.append(rf"\node[font={vfont}{m['font'] if m is KLEIN else ''}] at ({x0+(j+.5)*cw},{y}) {{{v}}};")
    for i, j, k in slots:
        yt = y0 - hh - i * rh
        s.append(rf"\node[circle,draw=ink,fill=white,line width=0.8pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x0+(j+1)*cw-3.4},{yt-3.4}) {{{k}}};")
    c = lambda i: y0 - hh - (i + .5) * rh
    d = 1.0 * rh / 13
    for a, b, side, t in arrows:
        ya = c(a) + (0.5 * d if a == 0 else -1.0 * d)
        yb = c(b) - (0.5 * d if b == n - 1 else -1.0 * d)
        yr = (ya - yb) / 2; ym = (ya + yb) / 2
        if side < 0:
            s.append(rf"\draw[{m['sarr']}] ({x0-1.5},{ya:.2f}) arc[start angle=90,end angle=270,x radius={m['rx']},y radius={yr:.2f}];")
            xa = x0 - m["gap"] - m["bw"]
        else:
            s.append(rf"\draw[{m['sarr']}] ({x0+W+1.5},{ya:.2f}) arc[start angle=90,end angle=-90,x radius={m['rx']},y radius={yr:.2f}];")
            xa = x0 + W + m["gap"]
        if lab == "feld":
            s.append(rf"\fill[feld,rounded corners=1.2mm] ({xa},{ym-m['bh']/2:.2f}) rectangle ({xa+m['bw']},{ym+m['bh']/2:.2f});")
        if t:
            s.append(rf"\node[font={vfont}{m['font'] if m is KLEIN else ''}] at ({xa+m['bw']/2},{ym:.2f}) {{{t}}};")
    return s, y0 - B


def qtab(x0, y0, kw, zw, rh, kopf, zeilen, slots=(), bold=(), font="", wfont=None):
    """Waagerechte Tabelle: Kopfspalte kw breit, Zellen zw breit, Zeilen rh hoch.
    kopf: (oben, unten), zeilen: [(oben, unten)]."""
    n = len(zeilen); W = kw + n * zw
    s = [rf"\fill[kopf] ({x0},{y0}) rectangle ({x0+kw},{y0-2*rh});",
         rf"\draw ({x0},{y0}) rectangle ({x0+W},{y0-2*rh});",
         rf"\draw ({x0},{y0-rh}) -- ({x0+W},{y0-rh});",
         rf"\draw ({x0+kw},{y0}) -- ({x0+kw},{y0-2*rh});"]
    for k in range(1, n):
        s.append(rf"\draw[line width=0.7pt] ({x0+kw+k*zw},{y0}) -- ({x0+kw+k*zw},{y0-2*rh});")
    for r, t in enumerate(kopf):
        s.append(rf"\node[anchor=west,text width={kw-3}mm,align=left,font=\bfseries{font}] at ({x0+1.5},{y0-(r+.5)*rh}) {{{t}}};")
    for k, (o, u) in enumerate(zeilen):
        for r, v in enumerate((o, u)):
            if v:
                v = rf"\textbf{{{v}}}" if (k, r) in bold else v
                s.append(rf"\node[font={font if wfont is None else wfont}] at ({x0+kw+(k+.5)*zw},{y0-(r+.5)*rh}) {{{v}}};")
    for k, r, nr in slots:
        s.append(rf"\node[circle,draw=ink,fill=white,line width=0.8pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x0+kw+(k+1)*zw-3.4},{y0-r*rh-3.4}) {{{nr}}};")
    return s


def bild(h, inhalt, top=0, opts="line width=1.1pt,draw=ink"):
    return "\n".join([rf"\noindent\begin{{tikzpicture}}[{opts},x=1mm,y=1mm]",
                      rf"\useasboundingbox (0,{top}) rectangle (184.6,{-h});"] + inhalt + [r"\end{tikzpicture}\par"])


def zuo(t1="", t2=""):
    return "\n".join([r"\noindent\begin{tikzpicture}[x=1mm,y=1mm,baseline=0pt]",
        r"\useasboundingbox (0,-1.5) rectangle (184.6,4);",
        r"\node[anchor=base west,inner sep=0] at (0,0) {Zuordnung:};",
        r"\draw[line width=0.8pt,draw=ink] (27.7,-0.9) -- (97.7,-0.9);",
        r"\draw[line width=0.8pt,draw=ink] (114.6,-0.9) -- (184.6,-0.9);",
        rf"\node[anchor=base,inner sep=0] at (62.7,0) {{{t1}}};",
        rf"\node[anchor=base,inner sep=0] at (149.6,0) {{{t2}}};",
        r"\node[anchor=base west,inner sep=0] at (103.1,0) {\fontsize{17.2}{17}\selectfont$\rightarrow$};",
        r"\end{tikzpicture}\par"])


# Tabellen mittig in der linken und rechten Hälfte der Zeile (184,6 mm), b) beginnt bei LB
LB = 94.1
TA, TB = 184.6 / 4 - GROSS["cw"], 3 * 184.6 / 4 - GROSS["cw"]
A2 = [(0, 1, -1, None), (0, 1, 1, None)]
A3 = [(0, 1, -1, None), (1, 2, -1, None), (0, 1, 1, None), (1, 2, 1, None)]
G = r"\vspace{5mm}"


def schild(x, oben, unten):
    """Preisanhänger 52 x 19 mm: Spitze links mit Loch und Schnur, gestrichelter Innenrand, Stern unten rechts."""
    return [rf"\draw[line width=1pt,rounded corners=1.5mm] ({x+9},0) -- ({x+52},0) -- ({x+52},-19) -- ({x+9},-19) -- ({x+2.5},-9.5) -- cycle;",
            rf"\draw[line width=0.5pt,dash pattern=on 1.2pt off 1.2pt,rounded corners=1mm] ({x+12.5},-1.8) rectangle ({x+50.2},-17.2);",
            rf"\filldraw[fill=white,line width=0.8pt] ({x+8},-9.5) circle (1.5);",
            rf"\draw[line width=0.7pt] ({x+8},-8) .. controls ({x+6},-3) and ({x+2},-4.5) .. ({x+0.5},-0.5);",
            rf"\node[star,star points=5,star point ratio=2.3,draw=ink,line width=0.6pt,inner sep=0,minimum size=3.4mm] at ({x+46.5},-13.6) {{}};",
            rf"\node[align=center,font=\bfseries] at ({x+31.3},-6.3) {{{oben}}};",
            rf"\node[align=center,font=\bfseries\fontsize{{17}}{{19}}\selectfont] at ({x+31.3},-13.2) {{{unten}}};"]


def graph(x0, buchst, art, f=1.0):
    """Kleiner Graph ohne Einteilung, Achsen 48 x 33 mm mal f, Ursprung unten links."""
    ox, oy = x0 + 2, -8 - 34 * f
    s = [rf"\node[font=\bfseries] at ({ox+24*f},-1) {{Graph {buchst}}};",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({ox},{oy}) -- ({ox+48*f},{oy});",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({ox},{oy}) -- ({ox},{oy+33*f});"]
    if art == "prop":
        s.append(rf"\draw[line width=1.4pt] ({ox},{oy}) -- ({ox+42*f},{oy+28*f});")
    elif art == "anti":
        pts = " -- ".join(f"({ox+f*x:.2f},{oy+f*120/x:.2f})" for x in [4 + 0.5 * k for k in range(77)])
        s.append(rf"\draw[line width=1.4pt] {pts};")
    else:
        s.append(rf"\draw[line width=1.4pt] ({ox},{oy+9*f}) -- ({ox+42*f},{oy+30*f});")
    return s


def gitter(b, h, achsen=True):
    s = [rf"\draw[gitter,line width=0.4pt,step=5] (0,0) grid ({b},{-h});",
         rf"\draw[gitter,line width=0.4pt] (0,0) rectangle ({b},{-h});"]
    if achsen:
        s += [rf"\draw[-{{Stealth[length=2.2mm]}},line width=0.9pt] (10,{-h+10}) -- ({b-5},{-h+10});",
              rf"\draw[-{{Stealth[length=2.2mm]}},line width=0.9pt] (10,{-h+10}) -- (10,-5);"]
    return s


# ---------------------------------------------------------------- Rätsel
# Reihenfolge: Fehler finden (Prinzip wiederholen), Zwei- und Dreisatz proportional, Dreisatz antiproportional,
# Graphen erkennen (Bedingungen), wahr oder falsch (argumentieren). Codes in dieser Reihenfolge 1 bis 13. Zwei Seiten.
r = [r"\titel{Weihnachtsrätsel}",
     r"Zu jedem Ergebnis mit Kreis wie \code{1} steht in der Codetabelle auf Seite 2 ein Buchstabe. Zusammen ergeben sie das Lösungswort.\par\vspace{3mm}"]

# 1 Emil
r.append(r"\aufgabe{1}{Kreise den Fehler von Elfe Emil ein. Rechne in der leeren Tabelle richtig.}")
r.append(r"6 Rentiere ziehen den Schlitten in 4 Stunden um die Welt. Wie lange brauchen 3 Rentiere?\par\vspace{2mm}")
H = ("Anzahl der Rentiere", "Zeit in h")
s = [rf"\node[anchor=south,font=\bfseries] at ({TA+GROSS["cw"]},1.5) {{Emils Rechnung}};",
     rf"\node[anchor=south,font=\bfseries] at ({TB+GROSS["cw"]},1.5) {{Deine Rechnung}};"]
t, h = ztab(TA, 0, H, [("6", "4"), ("3", "2")], [(0, 1, -1, ":2"), (0, 1, 1, ":2")], lab="frei"); s += t
t, _ = ztab(TB, 0, H, [("6", "4"), ("3", "")], A2, slots=[(1, 1, 1)]); s += t
r.append(bild(h, s, top=7) + r"\vspace{3mm}")

# 2 Einkauf
r.append(r"\aufgabe{2}{Rechne mit einer Tabelle. Beschrifte die Tabelle und die Pfeile.}")
s = schild(0, "2 Crêpes", "5 €") + schild(LB, "3 Tüten Mandeln", "12 €")
s += [r"\node[anchor=west,align=left] at (56,-9.5) {Was kosten\\6 Crêpes?};",
      rf"\node[anchor=west,align=left] at ({LB+56},-9.5) {{Was kosten\\5 Tüten?}};"]
r.append(bild(19, s, top=1, opts="line width=1pt,draw=ink") + r"\vspace{7mm}")
s = [rf"\node[anchor=north east,inner sep=0,font=\bfseries] at ({TA-3},0) {{a)}};",
     rf"\node[anchor=north east,inner sep=0,font=\bfseries] at ({TB-3},0) {{b)}};"]
t, _ = ztab(TA, 0, None, [("", ""), ("", "")], A2, slots=[(1, 1, 2)]); s += t
t, h = ztab(TB, 0, None, [("", ""), ("", ""), ("", "")], A3, slots=[(2, 1, 3)]); s += t
r.append(bild(h, s) + r"\vspace{3mm}")

# 3 Plätzchen
r.append(r"\aufgabe{3}{Schreibe die Zuordnung auf. Rechne mit der Tabelle.}")
r.append(r"Oma verteilt ihre Plätzchen gerecht. Kommen 4 Kinder, bekommt jedes 12 Plätzchen.\\\textbf{a)} Wie viele Plätzchen bekommt jedes Kind, wenn 6 Kinder kommen?\par\vspace{2mm}")
r.append(zuo() + r"\vspace{6mm}")
QX = 3 * 184.6 / 4 - (38 + 4 * 12) / 2          # linke Kante der waagerechten Tabelle
s = [rf"\node[anchor=north east,inner sep=0,font=\bfseries] at ({TA-3},0) {{a)}};", rf"\node[anchor=north west,inner sep=0] at ({QX},0) {{\textbf{{b)}} Ergänze die Tabelle.}};"]
t, h = ztab(TA, 0, ("Anzahl der Kinder", "Plätzchen je Kind"), [("4", "12"), ("1", ""), ("6", "")], A3,
            slots=[(1, 1, 4), (2, 1, 5)]); s += t
s += qtab(QX, -12, 38, 12, 12, ("Anzahl der Kinder", "Plätzchen je Kind"),
          [("2", ""), ("3", ""), ("8", ""), ("12", "")], slots=[(1, 1, 6)], font=r"\klein", wfont="")
r.append(bild(h, s))
r.append(r"\newpage")

# 4 Graphen zuordnen
r.append(r"\aufgabe{4}{Welcher Graph passt? Schreibe den Buchstaben des Graphen dazu.}")
F = 1.0
s = graph(0, "A", "anti", F) + graph(66, "B", "start", F) + graph(132, "C", "prop", F)
r.append(bild(8 + 34 * F + 1, s, top=2.5, opts="draw=ink") + r"\vspace{3.5mm}")
saetze = [("a", "Äpfel kaufen: 1 kg kostet 2 €.", 7),
          ("b", "Teig kneten: Doppelt so viele Kinder brauchen halb so lange.", 8),
          ("c", "Parkhaus: 2 € Grundgebühr und 1 € für jede Stunde.", 9)]
for b, txt, k in saetze:
    r.append(r"\noindent\makebox[6mm][l]{\textbf{" + b + r")}}\makebox[136mm][l]{" + txt + r"}Graph \linie{12mm}\hspace{3mm}\code{" + str(k) + r"}\par\vspace{2.5mm}")
r.append(r"\vspace{2.5mm}")

# 5 Wahr oder falsch
r.append(r"\aufgabe{5}{Wahr oder falsch? Kreuze an und begründe.}")
aussagen = [("a", "1 Becher Punsch kostet 3 €. Dann kosten 5 Becher 15 €.", 10),
            ("b", "2 Elfen schmücken einen Baum in 30 Minuten. Dann brauchen 4 Elfen 60 Minuten.", 11),
            ("c", r"Eine Kerze ist nach 1 Stunde 18 cm lang und nach 2 Stunden 16 cm lang. Die Zuordnung Brenndauer $\rightarrow$ Länge der Kerze ist antiproportional.", 12),
            ("d", "Der Graph einer proportionalen Zuordnung ist eine Gerade durch den Ursprung.", 13)]
for b, txt, k in aussagen:
    r.append(r"\noindent\begin{tabular}{@{}p{6mm}@{}p{178.6mm}@{}}\textbf{" + b + r")} & " + txt + r"\end{tabular}\par\vspace{0.5mm}")
    r.append(r"\noindent\hspace*{6mm}\kasten~wahr\hspace{5mm}\kasten~falsch\hspace{4mm}\code{" + str(k) + r"}\hspace{6mm}Begründung:~\rest\par\vspace{3.5mm}")

# Codetabelle: je Codekreis die möglichen Ergebnisse, darunter die Buchstaben. Richtig ergibt SCHNEEFLOCKEN.
CODES = [
    (1, [("2", "R"), ("8", "S"), ("1", "Z")]),
    (2, [("30", "M"), ("15", "C"), ("9", "U")]),
    (3, [("4", "G"), ("20", "H"), ("60", "T")]),
    (4, [("3", "A"), ("48", "N")]),
    (5, [("18", "R"), ("72", "P"), ("8", "E")]),
    (6, [("36", "K"), ("16", "E"), ("9", "U")]),
    (7, [("A", "R"), ("B", "D"), ("C", "F")]),
    (8, [("A", "L"), ("B", "T"), ("C", "P")]),
    (9, [("A", "G"), ("B", "O"), ("C", "I")]),
    (10, [("wahr", "C"), ("falsch", "M")]),
    (11, [("wahr", "A"), ("falsch", "K")]),
    (12, [("wahr", "I"), ("falsch", "E")]),
    (13, [("wahr", "N"), ("falsch", "U")]),
]
WORT = "SCHNEEFLOCKEN"
r.append(r"\noindent\textbf{Codetabelle}\par\vspace{2mm}")
s = []
for idx, (k, opts) in enumerate(CODES):
    col, row = idx % 5, idx // 5
    x, y = col * 37.1, -row * 11
    s.append(rf"\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x+3},{y-5}) {{{k}}};")
    ow = 11.5 if any(len(o) > 3 for o, _ in opts) else 8.5
    for j, (o, b) in enumerate(opts):
        xx = x + 8 + (j + .5) * ow
        s.append(rf"\node[font=\klein] at ({xx},{y-2.6}) {{{o}}};")
        s.append(rf"\node[font=\bfseries\klein] at ({xx},{y-7.6}) {{{b}}};")
    s.append(rf"\draw[gitter,line width=0.5pt] ({x+7},{y-5}) -- ({x+8+len(opts)*ow},{y-5});")
r.append(bild(32, s, top=1, opts="draw=ink") + r"\vspace{2mm}")
s, x, k = [r"\node[anchor=west,font=\bfseries] at (0,-5) {Lösungswort};"], 37, 0
for ch in WORT:
    k += 1
    s += [rf"\draw[line width=1pt] ({x},0) rectangle ({x+8},-10);",
          rf"\node[font=\fontsize{{8}}{{8}}\selectfont] at ({x+4},-12.5) {{{k}}};"]
    x += 8.6
r.append(bild(14, s, opts="draw=ink") + r"\vspace{4mm}")

# Für Schnelle: Werte einzeichnen, im Heft
r.append(r"\par\noindent\stern\hspace{2.5mm}\textbf{Für Schnelle \underline{im Heft}: Zeichne ein Koordinatensystem und trage die Werte ein.}\par\vspace{2mm}")
s = qtab(184.6 / 4 - (38 + 4 * 12) / 2, 0, 38, 12, 7.5, ("Anzahl der Kerzen", "Preis in €"), [("1", "2"), ("2", "4"), ("4", "8"), ("6", "12")], font=r"\klein", wfont="")
s.append(r"\node[anchor=north west,align=left,text width=88mm,inner sep=0] at (96,0) {x-Achse: 1 cm \entspricht{} 1 Kerze\\y-Achse: 1 cm \entspricht{} 2 €};")
r.append(bild(15, s) + r"\vspace{2mm}")
r.append(r"\noindent Woran erkennst du am Graphen, dass die Zuordnung proportional ist?\par")
open("weihnachtsraetsel.tex", "w").write(PRE + "\n".join(r) + "\n\\end{document}\n")


# ---------------------------------------------------------------- Lösung im Layout des Erwartungshorizonts
LP = PRE.replace(r"\renewcommand\normalsize{\fontsize{13}{19}\selectfont}", r"\renewcommand\normalsize{\fontsize{11}{15}\selectfont}")
L = [r"\noindent\renewcommand\arraystretch{1.5}\begin{tabular}{|p{60mm}|>{\centering\arraybackslash}p{48mm}|>{\raggedleft\arraybackslash}p{61mm}|}\hline",
     r"Lösung Weihnachtsrätsel & \textbf{\fontsize{13}{15}\selectfont Zuordnungen} & Mathe, Jg. 7\\\hline\end{tabular}\par\vspace{6mm}",
     ]


def zeile(nr, inhalt):
    """Eine Zeile der Lösungstabelle. Alle Zeilen landen in einer einzigen Tabelle, so gibt es jede Linie nur einmal."""
    return rf"\rule{{0pt}}{{5mm}}{nr} & \rule{{0pt}}{{5mm}}" + inhalt + r"\\[1.5mm]\hline"


def lb(h, inhalt):
    return "\n".join([r"\begin{tikzpicture}[line width=0.8pt,draw=ink,x=1mm,y=1mm,baseline=(current bounding box.north)]",
                      rf"\useasboundingbox (0,0) rectangle (166,{-h});"] + inhalt + [r"\end{tikzpicture}"])


def tx(x, y, t, w=None):
    ww = rf",text width={w}mm,align=left" if w else ""
    return rf"\node[anchor=north west,inner sep=0{ww}] at ({x},{y}) {{{t}}};"


# Lösungstabellen: Werte in Textgröße (11 pt), Köpfe 9 pt fett. Die grauen Felder stehen 1,5 mm neben dem Pfeilbogen.
# Rechts neben jeder Ergebniszeile steht der Codekreis mit dem Buchstaben für das Lösungswort.
K = dict(cw=17, hh=10, rh=8, rx=4, bw=8, bh=6, gap=7, font=r"\fontsize{9}{10.5}\selectfont",
         sarr="-{Stealth[length=2mm,width=1.9mm,bend]}")
D = r"$\cdot$"
HL, HR = 166 / 4, 3 * 166 / 4                  # Mitte der linken und rechten Hälfte
SEITE = K["gap"] + K["bw"]                     # Pfeil und Feld neben der Tabelle
GRUPPE = 2 * SEITE + 2 * K["cw"] + 1.5 + 10    # Feld, Tabelle, Feld, Codekreis mit Buchstabe
XL, XR = HL - GRUPPE / 2 + SEITE, HR - GRUPPE / 2 + SEITE
KF = r"\fontsize{9}{10.5}\selectfont"


def kreis(x, y, nr, b, anchor="west"):
    """Codekreis mit Buchstabe, linke Mitte (oder Mitte oben) bei (x, y)."""
    if anchor == "north":
        x, y = x - 5, y - 2.8
    return [rf"\node[circle,draw=ink,line width=0.8pt,inner sep=0,minimum size=5mm,font=\bfseries\fontsize{{9}}{{9}}\selectfont] at ({x+2.5},{y}) {{{nr}}};",
            rf"\node[anchor=west,inner sep=0,font=\bfseries] at ({x+6},{y}) {{{b}}};"]


def codes(x0, y0, zeilen):
    """Codekreise rechts neben den Ergebniszeilen einer Lösungstabelle: [(zeile, nummer, buchstabe)]."""
    s = []
    for z, nr, b in zeilen:
        s += kreis(x0 + 2 * K["cw"] + SEITE + 1.5, y0 - K["hh"] - (z + .5) * K["rh"], nr, b)
    return s


def mitte(x, y, t):
    return rf"\node[anchor=north,inner sep=0] at ({x},{y}) {{{t}}};"


def ab_lab(x, y, t):
    return rf"\node[anchor=north east,inner sep=0,font=\bfseries] at ({x-2},{y}) {{{t}}};"


def code_text(nr, b):
    """Codekreis mit Buchstabe im Text, so groß wie an den Tabellen und ohne die Zeile zu strecken."""
    return (r"\hspace{2mm}\smash{\tikz[baseline=(c.base)]\node[circle,draw=ink,line width=0.8pt,inner sep=0,minimum size=5mm,"
            r"font=\bfseries\fontsize{9}{9}\selectfont] (c) {" + str(nr) + r"};}\,\textbf{" + b + "}")


# 1 Emil
s = ztab(XL, 0, ("Anzahl der Rentiere", "Zeit in h"), [("6", "4"), ("3", "8")],
         [(0, 1, -1, ":2"), (0, 1, 1, D + "2")], bold={(1, 1)}, m=K)[0]
s += codes(XL, 0, [(1, 1, "S")])
s.append(tx(87, -1, r"Emils Fehler ist der rechte Pfeil. Halb so viele Rentiere brauchen doppelt so lange, also $\cdot$2.\\[2mm]3 Rentiere brauchen 8 Stunden.", 79))
L.append(zeile("1", lb(27, s)))
# 2 Einkauf
s = [ab_lab(XL, 0, "a)"), ab_lab(XR, 0, "b)")]
s += ztab(XL, 0, ("Anzahl der Crêpes", "Preis in €"), [("2", "5"), ("6", "15")],
          [(0, 1, -1, D + "3"), (0, 1, 1, D + "3")], bold={(1, 1)}, m=K)[0]
s += codes(XL, 0, [(1, 2, "C")])
s += ztab(XR, 0, ("Anzahl der Tüten", "Preis in €"), [("3", "12"), ("1", "4"), ("5", "20")],
          [(0, 1, -1, ":3"), (1, 2, -1, D + "5"), (0, 1, 1, ":3"), (1, 2, 1, D + "5")], bold={(1, 1), (2, 1)}, m=K)[0]
s += codes(XR, 0, [(2, 3, "H")])
s += [mitte(XL + K["cw"], -37, "6 Crêpes kosten 15 €."), mitte(XR + K["cw"], -37, "5 Tüten Mandeln kosten 20 €.")]
L.append(zeile("2", lb(41, s)))
# 3 Plätzchen
QW = 32 + 4 * 11
QX = HR - QW / 2
s = [tx(0, -1, r"\textbf{a)} Anzahl der Kinder $\rightarrow$ Plätzchen je Kind"), tx(QX, -1, r"\textbf{b)}")]
s += ztab(XL, -8, ("Anzahl der Kinder", "Plätzchen je Kind"), [("4", "12"), ("1", "48"), ("6", "8")],
          [(0, 1, -1, ":4"), (1, 2, -1, D + "6"), (0, 1, 1, D + "4"), (1, 2, 1, ":6")], bold={(1, 1), (2, 1)}, m=K)[0]
s += codes(XL, -8, [(1, 4, "N"), (2, 5, "E")])
s += qtab(QX, -8, 32, 11, 8, ("Anzahl der Kinder", "Plätzchen je Kind"), [("2", "24"), ("3", "16"), ("8", "6"), ("12", "4")],
          bold={(0, 1), (1, 1), (2, 1), (3, 1)}, font=KF, wfont="")
s += kreis(QX + 32 + 1.5 * 11, -26, 6, "E", anchor="north")
s.append(tx(QX, -33, r"Doppelt so viele Kinder, halb so viele Plätzchen je Kind. Das Produkt bleibt gleich, 4 $\cdot$ 12 = 48.", QW))
s.append(mitte(XL + K["cw"], -45, "6 Kinder bekommen je 8 Plätzchen."))
L.append(zeile("3", lb(50, s)))
# 4 Graphen
L.append(zeile("4", r"\textbf{a)} Graph C, eine Gerade durch den Ursprung (proportional)." + code_text(7, "F") + r"\par"
               r"\textbf{b)} Graph A, eine Kurve (antiproportional)." + code_text(8, "L") + r"\par"
               r"\textbf{c)} Graph B, eine Gerade, die nicht durch den Ursprung geht (2 € Grundgebühr)." + code_text(9, "O")))
# 5 Wahr oder falsch
L.append(zeile("5", r"\textbf{a)} wahr" + code_text(10, "C") + r"\hspace{2mm} 5-mal so viele Becher kosten 5-mal so viel, 5 $\cdot$ 3 € = 15 €.\par"
               r"\textbf{b)} falsch" + code_text(11, "K") + r"\hspace{2mm} Doppelt so viele Elfen brauchen nur halb so lange, also 15 Minuten.\par"
               r"\textbf{c)} falsch" + code_text(12, "E") + r"\hspace{2mm} Nach der doppelten Zeit ist die Kerze nicht halb so lang (16 cm statt 9 cm). Das Produkt bleibt nicht gleich, 1 $\cdot$ 18 = 18 und 2 $\cdot$ 16 = 32.\par"
               r"\textbf{d)} wahr" + code_text(13, "N") + r"\hspace{2mm} Zur doppelten Menge gehört der doppelte Wert, deshalb ist der Graph eine Gerade durch den Ursprung."))
L.append(zeile("", r"Lösungswort: \textbf{SCHNEEFLOCKEN}"))
# Für Schnelle: Tabelle und Text links, Graph rechts, jeweils mittig in ihrer Hälfte
QW = 32 + 4 * 11
s = qtab(HL - QW / 2, -3, 32, 11, 8, ("Anzahl der Kerzen", "Preis in €"), [("1", "2"), ("2", "4"), ("4", "8"), ("6", "12")],
         font=KF, wfont="")
s.append(tx(HL - QW / 2, -24, r"Die Punkte liegen auf einer Geraden durch den Ursprung. Zur doppelten Anzahl gehört der doppelte Preis.", QW))
sx, sy = 7, 2.8                           # 1 Kerze und 1 € in mm (1 cm entspricht 1 Kerze und 2 €, verkleinert)
gx, gy = HR - 4 * sx, -40
s += [rf"\draw[gitter,line width=0.3pt,xstep={sx},ystep={2*sy}] ({gx},{gy}) grid ({gx+7*sx},{gy+12*sy});",
      rf"\draw[-{{Stealth[length=1.8mm]}}] ({gx},{gy}) -- ({gx+8*sx},{gy});",
      rf"\draw[-{{Stealth[length=1.8mm]}}] ({gx},{gy}) -- ({gx},{gy+13.3*sy});",
      rf"\node[anchor=north east,font={KF}] at ({gx+8*sx+1},{gy-4.5}) {{Anzahl der Kerzen}};",
      rf"\node[anchor=west,font={KF}] at ({gx+1.5},{gy+13.3*sy-0.5}) {{Preis in €}};",
      rf"\node[anchor=north east,font={KF}] at ({gx-0.5},{gy-0.5}) {{0}};"]
for i in range(1, 8):
    s.append(rf"\draw ({gx+i*sx},{gy+0.8}) -- ({gx+i*sx},{gy-0.8}) node[below,font={KF}] {{{i}}};")
for j in range(2, 13, 2):
    s.append(rf"\draw ({gx+0.8},{gy+j*sy}) -- ({gx-0.8},{gy+j*sy}) node[left,font={KF}] {{{j}}};")
for p_ in (1, 2, 4, 6):
    s.append(rf"\node[font=\fontsize{{11}}{{11}}\selectfont] at ({gx+p_*sx},{gy+2*p_*sy}) {{$\times$}};")
s.append(rf"\draw[line width=1pt] ({gx},{gy}) -- ({gx+6.5*sx},{gy+13*sy});")
L.append(zeile(r"\stern", lb(49, s)))
KOPF = [r"\noindent\renewcommand\arraystretch{1}\begin{tabular}{|p{8mm}|p{166mm}|}\hline", r"\rule{0pt}{5mm}\textbf{Nr} & \textbf{Lösung}\\[1.5mm]\hline"]
open("weihnachtsraetsel-loesung.tex", "w").write(LP + "\n".join(L[:2] + KOPF + L[2:]) + "\n\\end{tabular}\n\\end{document}\n")
