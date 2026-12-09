# Weihnachtsrätsel (verdeckte Probeklausur Zuordnungen, Mathe 7 G-Kurs) und Lösung.
# Erzeugt weihnachtsraetsel.tex und weihnachtsraetsel-loesung.tex. Jede Datei hat ihre eigene Präambel.
# Tabellen und Pfeile wie im Blatt Zweisatz und Dreisatz (gen_dreisatz.py).

PRE = r"""% !TeX program = xelatex
\documentclass{article}
\usepackage[a4paper,top=11mm,bottom=10mm,left=12.7mm,right=12.7mm]{geometry}
\usepackage{fontspec}
\usepackage{xcolor}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,bending}
\usepackage{ragged2e}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\hyphenpenalty=10000
\exhyphenpenalty=10000
\emergencystretch=3em
\setmainfont{SourceSans3}[Path=fonts/, Extension=.otf, UprightFont=*-Regular, BoldFont=*-Bold]
\newfontfamily\comic{ComicRelief}[Path=fonts/, Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold]
\renewcommand\normalsize{\fontsize{13}{19}\selectfont}
\newcommand\klein{\fontsize{11}{14}\selectfont}
\definecolor{ink}{HTML}{1F1D1A}
\definecolor{kopf}{HTML}{E6E6E6}
\definecolor{feld}{HTML}{C8C8C8}
\definecolor{gitter}{HTML}{B4B4B4}
\definecolor{grau}{HTML}{8A8A8A}
\newcommand\titel[1]{{\bfseries\fontsize{28}{30}\selectfont #1\par}\vspace{2.5mm}\hrule height 1.2pt\vspace{4mm}}
\newcommand\aufgabe[2]{\par\noindent\begin{tikzpicture}[baseline=(n.base)]
  \node[circle,fill=ink,text=white,minimum size=7mm,inner sep=0,font=\bfseries\fontsize{12}{12}\selectfont] (n) {#1};
  \end{tikzpicture}\hspace{2.5mm}\textbf{#2}\par\vspace{2.5mm}}
% Codekreis: Das Ergebnis daneben steht in der Codetabelle.
\newcommand\code[1]{\tikz[baseline=(c.base)]\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{10}{10}\selectfont] (c) {#1};}
\newcommand\kasten{\tikz[baseline=-0.5mm]\draw[line width=0.8pt,draw=ink] (0,-0.5mm) rectangle (3.8mm,3.3mm);}
\newcommand\linie[1]{\tikz[baseline=0pt]\draw[line width=0.8pt,draw=ink] (0,-0.9mm) -- (#1,-0.9mm);}
\newcommand\rest{\leaders\hrule height -0.62mm depth 0.9mm\hfill\null}
\newcommand\entspricht{$\mathrel{\widehat{=}}$}
\AtBeginDocument{\normalsize\RaggedRight\color{ink}}
\begin{document}
"""

ARR = "-{Stealth[length=2.6mm,width=2.4mm,bend]}"
GROSS = dict(cw=22, hh=13, rh=13, rx=5.5, bw=10, bh=8, gap=7.6, font=r"\klein", sarr=ARR)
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
            s.append(rf"\node[text width={cw-2}mm,align=center,font=\bfseries{m['font']}] at ({x0+(j+.5)*cw},{y0-hh/2}) {{{t}}};")
    for i, (l, r) in enumerate(rows):
        y = y0 - hh - (i + .5) * rh
        for j, v in enumerate((l, r)):
            if v:
                v = rf"\textbf{{{v}}}" if (i, j) in bold else v
                s.append(rf"\node[font={vfont}{m['font'] if m is KLEIN else ''}] at ({x0+(j+.5)*cw},{y}) {{{v}}};")
    for i, j, k in slots:
        yt = y0 - hh - i * rh
        s.append(rf"\node[circle,draw=ink,fill=white,line width=0.8pt,inner sep=0,minimum size=5mm,font=\bfseries\fontsize{{9}}{{9}}\selectfont] at ({x0+(j+1)*cw-3.1},{yt-3.1}) {{{k}}};")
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


def qtab(x0, y0, kw, zw, rh, kopf, zeilen, slots=(), bold=(), font=""):
    """Waagerechte Tabelle: Kopfspalte kw breit, Zellen zw breit, Zeilen rh hoch.
    kopf: (oben, unten), zeilen: [(oben, unten)]."""
    n = len(zeilen); W = kw + n * zw
    s = [rf"\fill[kopf] ({x0},{y0}) rectangle ({x0+kw},{y0-2*rh});",
         rf"\draw ({x0},{y0}) rectangle ({x0+W},{y0-2*rh});",
         rf"\draw[line width=0.7pt] ({x0},{y0-rh}) -- ({x0+W},{y0-rh});"]
    for k in range(n):
        s.append(rf"\draw ({x0+kw+k*zw},{y0}) -- ({x0+kw+k*zw},{y0-2*rh});")
    for r, t in enumerate(kopf):
        s.append(rf"\node[anchor=west,text width={kw-3}mm,align=left,font=\bfseries{font}] at ({x0+1.5},{y0-(r+.5)*rh}) {{{t}}};")
    for k, (o, u) in enumerate(zeilen):
        for r, v in enumerate((o, u)):
            if v:
                v = rf"\textbf{{{v}}}" if (k, r) in bold else v
                s.append(rf"\node[font={font}] at ({x0+kw+(k+.5)*zw},{y0-(r+.5)*rh}) {{{v}}};")
    for k, r, nr in slots:
        s.append(rf"\node[circle,draw=ink,fill=white,line width=0.8pt,inner sep=0,minimum size=5mm,font=\bfseries\fontsize{{9}}{{9}}\selectfont] at ({x0+kw+(k+1)*zw-3.1},{y0-r*rh-3.1}) {{{nr}}};")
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


TA, TB, LB = 24.25, 118.35, 94.1
A2 = [(0, 1, -1, None), (0, 1, 1, None)]
A3 = [(0, 1, -1, None), (1, 2, -1, None), (0, 1, 1, None), (1, 2, 1, None)]
G = r"\vspace{5mm}"


def schild(x, oben, unten):
    return [rf"\draw[line width=1pt,rounded corners=2mm] ({x},0) -- ({x+42},0) -- ({x+42},-19) -- ({x},-19) -- cycle;",
            rf"\draw[line width=0.8pt] ({x+5},-9.5) circle (1.6);",
            rf"\node[align=center,font=\bfseries\klein] at ({x+25},-6) {{{oben}}};",
            rf"\node[align=center,font=\bfseries\fontsize{{16}}{{18}}\selectfont] at ({x+25},-13.5) {{{unten}}};"]


def graph(x0, buchst, art):
    """Kleiner Graph ohne Einteilung, 50 x 34 mm, Ursprung unten links."""
    ox, oy = x0 + 4, -40
    s = [rf"\node[font=\bfseries\fontsize{{15}}{{15}}\selectfont] at ({x0+27},-1) {{Graph {buchst}}};",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({ox},{oy}) -- ({ox+48},{oy});",
         rf"\draw[-{{Stealth[length=2mm]}},line width=0.9pt] ({ox},{oy}) -- ({ox},{oy+33});"]
    if art == "prop":
        s.append(rf"\draw[line width=1.4pt] ({ox},{oy}) -- ({ox+42},{oy+28});")
    elif art == "anti":
        pts = " -- ".join(f"({ox+x:.2f},{oy+120/x:.2f})" for x in [4 + 0.5 * k for k in range(77)])
        s.append(rf"\draw[line width=1.4pt] {pts};")
    else:
        s.append(rf"\draw[line width=1.4pt] ({ox},{oy+9}) -- ({ox+42},{oy+30});")
    return s


def gitter(b, h, achsen=True):
    s = [rf"\draw[gitter,line width=0.4pt,step=5] (0,0) grid ({b},{-h});",
         rf"\draw[gitter,line width=0.4pt] (0,0) rectangle ({b},{-h});"]
    if achsen:
        s += [rf"\draw[-{{Stealth[length=2.2mm]}},line width=0.9pt] (10,{-h+10}) -- ({b-5},{-h+10});",
              rf"\draw[-{{Stealth[length=2.2mm]}},line width=0.9pt] (10,{-h+10}) -- (10,-5);"]
    return s


# ---------------------------------------------------------------- Rätsel
r = [r"\titel{Weihnachtsrätsel}",
     r"Zu jedem Ergebnis mit Kreis wie \code{1} steht in der Codetabelle auf Seite 4 ein Buchstabe. Zusammen ergeben sie das Lösungswort.\par\vspace{4mm}"]

# 1 Einkauf
r.append(r"\aufgabe{1}{Rechne jeden Einkauf mit einer Tabelle. Beschrifte die Tabelle und die Pfeile.}")
s = []
s += schild(0, "2 Crêpes", "5 €") + schild(45, "4 Lebkuchen", "12 €") + schild(90, "3 Tüten Mandeln", "12 €")
s += [r"\draw[line width=1pt] (137,1) rectangle (184.6,-25);",
      r"\node[anchor=north west,font=\bfseries] at (139.5,-0.3) {Einkaufszettel};",
      r"\node[anchor=north west,align=left,font=\klein] at (139.5,-7.3) {a) 6 Crêpes\\b) 3 Lebkuchen\\c) 5 Tüten Mandeln};"]
r.append(bild(25, s, top=1, opts="line width=1pt,draw=ink") + r"\vspace{4mm}")
s = [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (0,-4.4) {a)};",
     rf"\node[anchor=north west,inner sep=0,font=\bfseries] at ({LB},-4.4) {{b)}};"]
t, _ = ztab(TA, 0, None, [("", ""), ("", "")], A2, slots=[(1, 1, 1)]); s += t
t, h = ztab(TB, 0, None, [("", ""), ("", ""), ("", "")], A3, slots=[(2, 1, 2)]); s += t
r.append(bild(h, s) + r"\vspace{4mm}")
s = [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (0,-4.4) {c)};",
     rf"\node[anchor=north west,inner sep=0,font=\bfseries] at ({LB},-4.4) {{d)}};",
     rf"\node[anchor=north west,inner sep=0] at ({LB+6},-4.4) {{Was kostet alles zusammen?}};",
     rf"\node[anchor=base west,inner sep=0] at ({LB+6},-38) {{Zusammen: \linie{{38mm}}~€\hspace{{3mm}}\code{{4}}}};"]
t, h = ztab(TA, 0, None, [("", ""), ("", ""), ("", "")], A3, slots=[(2, 1, 3)]); s += t
r.append(bild(h, s) + G)

# 2 Plätzchen
r.append(r"\aufgabe{2}{Schreibe die Zuordnung auf. Rechne mit der Tabelle.}")
r.append(r"Oma verteilt ihre Plätzchen gerecht. Kommen 4 Kinder, bekommt jedes 12 Plätzchen.\\\textbf{a)} Wie viele Plätzchen bekommt jedes Kind, wenn 6 Kinder kommen?\par\vspace{3mm}")
r.append(zuo() + r"\vspace{3mm}")
s = [r"\node[anchor=north west,inner sep=0,font=\bfseries] at (0,-4.4) {a)};", rf"\node[anchor=north west,inner sep=0] at ({LB},-4.4) {{\textbf{{b)}} Ergänze die Tabelle.}};"]
t, h = ztab(TA, 0, ("Anzahl der Kinder", "Plätzchen je Kind"), [("4", "12"), ("1", ""), ("6", "")], A3,
            slots=[(1, 1, 5), (2, 1, 6)]); s += t
s += qtab(LB, -13, 37.5, 13, 13, ("Anzahl der Kinder", "Plätzchen je Kind"),
          [("2", ""), ("3", ""), ("8", ""), ("12", "")], slots=[(1, 1, 7)], font=r"\klein")
r.append(bild(h, s))
r.append(r"\newpage")

# 3 Wahr oder falsch
r.append(r"\aufgabe{3}{Wahr oder falsch? Kreuze an und begründe.}")
aussagen = [("a", "1 Becher Punsch kostet 3 €. Dann kosten 5 Becher 15 €.", 8),
            ("b", "2 Elfen schmücken einen Baum in 30 Minuten. Dann brauchen 4 Elfen 60 Minuten.", 9),
            ("c", r"Eine Kerze ist nach 1 Stunde 18 cm lang und nach 2 Stunden 16 cm lang. Die Zuordnung Brenndauer $\rightarrow$ Länge der Kerze ist antiproportional.", 10),
            ("d", "Der Graph einer proportionalen Zuordnung ist eine Gerade durch den Ursprung.", 11)]
for b, txt, k in aussagen:
    r.append(r"\noindent\begin{tabular}{@{}p{6mm}@{}p{178.6mm}@{}}\textbf{" + b + r")} & " + txt + r"\end{tabular}\par\vspace{0.5mm}")
    r.append(r"\noindent\hspace*{6mm}\kasten~wahr\hspace{5mm}\kasten~falsch\hspace{4mm}\code{" + str(k) + r"}\hspace{6mm}Begründung:~\rest\par\vspace{4mm}")
    r.append(r"\noindent\hspace*{6mm}\rest\par\vspace{4mm}")

# 4 Emil
r.append(r"\aufgabe{4}{Kreise den Fehler von Elfe Emil ein. Rechne in der leeren Tabelle richtig.}")
r.append(r"\textbf{a)} 5 Tüten Plätzchen kosten 20 €. Wie viel kosten 3 Tüten?\par\vspace{2mm}")
H = ("Anzahl der Tüten", "Preis in €")
s = [rf"\node[anchor=south,font=\bfseries] at ({TA+22},1.5) {{Emils Rechnung}};",
     rf"\node[anchor=south,font=\bfseries] at ({TB+22},1.5) {{Deine Rechnung}};"]
t, h = ztab(TA, 0, H, [("5", "20"), ("1", "5"), ("3", "15")],
            [(0, 1, -1, ":5"), (1, 2, -1, r"$\cdot$3"), (0, 1, 1, ":5"), (1, 2, 1, r"$\cdot$3")], vfont=r"\comic", lab="frei"); s += t
t, _ = ztab(TB, 0, H, [("5", "20"), ("1", ""), ("3", "")], A3, slots=[(2, 1, 12)]); s += t
r.append(bild(h, s, top=8) + G)
r.append(r"\textbf{b)} 6 Rentiere ziehen den Schlitten in 4 Stunden um die Welt. Wie lange brauchen 3 Rentiere?\par\vspace{2mm}")
H = ("Anzahl der Rentiere", "Zeit in h")
s = [rf"\node[anchor=south,font=\bfseries] at ({TA+22},1.5) {{Emils Rechnung}};",
     rf"\node[anchor=south,font=\bfseries] at ({TB+22},1.5) {{Deine Rechnung}};"]
t, h = ztab(TA, 0, H, [("6", "4"), ("3", "2")], [(0, 1, -1, ":2"), (0, 1, 1, ":2")], vfont=r"\comic", lab="frei"); s += t
t, _ = ztab(TB, 0, H, [("6", "4"), ("3", "")], A2, slots=[(1, 1, 13)]); s += t
r.append(bild(h, s, top=8))
r.append(r"\newpage")

# 5 Graphen zuordnen
r.append(r"\aufgabe{5}{Welcher Graph passt? Schreibe den Buchstaben des Graphen dazu.}")
s = graph(0, "A", "anti") + graph(66, "B", "start") + graph(132, "C", "prop")
r.append(bild(41, s, top=4, opts="draw=ink") + r"\vspace{4mm}")
saetze = [("a", "Äpfel kaufen: 1 kg kostet 2 €.", 14),
          ("b", "Teig kneten: Doppelt so viele Kinder brauchen halb so lange.", 15),
          ("c", "Parkhaus: 2 € Grundgebühr und 1 € für jede Stunde.", 16)]
for b, txt, k in saetze:
    r.append(r"\noindent\makebox[6mm][l]{\textbf{" + b + r")}}\makebox[136mm][l]{" + txt + r"}Graph \linie{12mm}\hspace{3mm}\code{" + str(k) + r"}\par\vspace{2.5mm}")
r.append(r"\vspace{2mm}")

# 6 Schnee
r.append(r"\aufgabe{6}{Es schneit gleichmäßig. In 2 Stunden fallen 3 cm Schnee.}")
r.append(r"\textbf{a)} Ergänze die Tabelle.\par\vspace{2mm}")
r.append(bild(20, qtab(6, 0, 44, 20, 10, ("Zeit in h", "Schneehöhe in cm"), [("2", "3"), ("4", ""), ("6", "")], font=r"\klein")) + r"\vspace{4mm}")
r.append(r"\textbf{b)} Zeichne den Graphen. Beschrifte dazu die Achsen und trage die Einteilung ein.\\\hspace*{5mm}x-Achse: 1 cm \entspricht{} 1 h\hspace{8mm}y-Achse: 1 cm \entspricht{} 2 cm\par\vspace{3mm}")
r.append(r"\noindent\hspace*{6mm}\begin{tikzpicture}[x=1mm,y=1mm,draw=ink]" + "\n".join(gitter(125, 85)) + r"\end{tikzpicture}\par\vspace{4mm}")
r.append(r"\textbf{c)} Lies am Graphen ab.\par\vspace{2mm}")
r.append(r"\noindent\hspace*{6mm}Nach 5 Stunden liegt der Schnee \linie{22mm} cm hoch.\hspace{3mm}\code{17}\par\vspace{4mm}")
r.append(r"\noindent\hspace*{6mm}12 cm Schnee liegen nach \linie{22mm} Stunden.\hspace{3mm}\code{18}\par")
r.append(r"\newpage")

# 7 Elfen, Kästchen, Codetabelle
r.append(r"\aufgabe{7}{Arbeite in den Kästchen: Zuordnung, Tabelle mit Pfeilen und Antwortsatz.}")
r.append(r"3 Elfen packen in 4 Stunden 120 Geschenke ein.\par\vspace{1mm}")
r.append(r"\noindent\textbf{a)} Wie viele Geschenke packen die 3 Elfen in 6 Stunden?\hspace{3mm}\code{19}\par\vspace{1mm}")
r.append(r"\noindent\textbf{b)} Wie lange brauchen 6 Elfen für die 120 Geschenke?\hspace{3mm}\code{20}\par\vspace{3mm}")
r.append(r"\noindent\begin{tikzpicture}[x=1mm,y=1mm]" + "\n".join(gitter(184.6 - 4.6, 125, achsen=False)) + r"\end{tikzpicture}\par\vspace{5mm}")

# Codetabelle: je Codekreis die möglichen Ergebnisse, darunter die Buchstaben. Richtig ergibt FROHES WEIHNACHTSFEST.
CODES = [
    (1, [("30", "M"), ("15", "F"), ("9", "U")]),
    (2, [("3", "L"), ("36", "P"), ("9", "R")]),
    (3, [("20", "O"), ("4", "G"), ("60", "Z")]),
    (4, [("59", "B"), ("71", "D"), ("44", "H")]),
    (5, [("3", "T"), ("48", "E")]),
    (6, [("18", "N"), ("8", "S"), ("72", "R")]),
    (7, [("36", "K"), ("9", "A"), ("16", "W")]),
    (8, [("wahr", "E"), ("falsch", "U")]),
    (9, [("wahr", "O"), ("falsch", "I")]),
    (10, [("wahr", "L"), ("falsch", "H")]),
    (11, [("wahr", "N"), ("falsch", "M")]),
    (12, [("15", "U"), ("4", "K"), ("12", "A")]),
    (13, [("8", "C"), ("2", "E"), ("1", "Z")]),
    (14, [("A", "R"), ("B", "L"), ("C", "H")]),
    (15, [("A", "T"), ("B", "K"), ("C", "P")]),
    (16, [("A", "D"), ("B", "S"), ("C", "G")]),
    (17, [("15", "B"), ("7,5", "F"), ("3,75", "Z")]),
    (18, [("4", "U"), ("16", "O"), ("8", "E")]),
    (19, [("80", "R"), ("180", "S"), ("30", "N")]),
    (20, [("12", "V"), ("8", "L"), ("2", "T")]),
]
WORT = "FROHES WEIHNACHTSFEST"
r.append(r"{\bfseries\fontsize{15}{18}\selectfont Codetabelle}\par\vspace{2mm}")
s = []
for idx, (k, opts) in enumerate(CODES):
    col, row = idx % 4, idx // 4
    x, y = col * 46.6, -row * 13
    s.append(rf"\node[circle,draw=ink,line width=0.9pt,inner sep=0,minimum size=5.6mm,font=\bfseries\fontsize{{10}}{{10}}\selectfont] at ({x+3},{y-5}) {{{k}}};")
    ow = 11.5 if any(len(o) > 3 for o, _ in opts) else 9.5
    for j, (o, b) in enumerate(opts):
        xx = x + 8 + (j + .5) * ow
        s.append(rf"\node[font=\fontsize{{10}}{{12}}\selectfont] at ({xx},{y-2.6}) {{{o}}};")
        s.append(rf"\node[font=\bfseries\fontsize{{11}}{{12}}\selectfont] at ({xx},{y-7.6}) {{{b}}};")
    s.append(rf"\draw[gitter,line width=0.5pt] ({x+7},{y-5}) -- ({x+8+len(opts)*ow},{y-5});")
r.append(bild(64, s, top=1, opts="draw=ink") + r"\vspace{2mm}")
r.append(r"{\bfseries\fontsize{15}{18}\selectfont Lösungswort}\par\vspace{2mm}")
s, x, k = [], 0, 0
for ch in WORT:
    if ch == " ":
        x += 6; continue
    k += 1
    s += [rf"\draw[line width=1pt] ({x},0) rectangle ({x+8},-10);",
          rf"\node[font=\fontsize{{8}}{{8}}\selectfont] at ({x+4},-12.5) {{{k}}};"]
    x += 8.6
r.append(bild(14, s, opts="draw=ink"))
open("weihnachtsraetsel.tex", "w").write(PRE + "\n".join(r) + "\n\\end{document}\n")


# ---------------------------------------------------------------- Lösung im Layout des Erwartungshorizonts
LP = PRE.replace(r"\renewcommand\normalsize{\fontsize{13}{19}\selectfont}", r"\renewcommand\normalsize{\fontsize{11}{15}\selectfont}")
L = [r"\noindent\renewcommand\arraystretch{1.5}\begin{tabular}{|p{60mm}|>{\centering\arraybackslash}p{48mm}|>{\raggedleft\arraybackslash}p{61mm}|}\hline",
     r"Lösung Weihnachtsrätsel & \textbf{\fontsize{13}{15}\selectfont Zuordnungen} & Mathe, Jg. 7\\\hline\end{tabular}\par\vspace{6mm}",
     r"\noindent\begin{tabular}{|p{8mm}|p{166mm}|}\hline\textbf{Nr} & \textbf{Lösung}\\\hline\end{tabular}\par\vspace{-0.4pt}"]


def zeile(nr, inhalt):
    return (r"\noindent\begin{tabular}{|p{8mm}|p{166mm}|}\hline" + "\n" + rf"\rule{{0pt}}{{5mm}}{nr} & \rule{{0pt}}{{5mm}}" + inhalt + r"\\[1.5mm]\hline\end{tabular}\par\vspace{-0.4pt}")


def lb(h, inhalt):
    return "\n".join([r"\begin{tikzpicture}[line width=0.8pt,draw=ink,x=1mm,y=1mm,baseline=(current bounding box.north)]",
                      rf"\useasboundingbox (0,0) rectangle (166,{-h});"] + inhalt + [r"\end{tikzpicture}"])


def tx(x, y, t, w=None):
    ww = rf",text width={w}mm,align=left" if w else ""
    return rf"\node[anchor=north west,inner sep=0{ww}] at ({x},{y}) {{{t}}};"


K = KLEIN
D = r"$\cdot$"
X1, X2, X3 = 10.5, 65.5, 120.5
# 1
s = [tx(0, -1, r"\textbf{a)}"), tx(X2 - 10.5, -1, r"\textbf{b)}"), tx(X3 - 10.5, -1, r"\textbf{c)}")]
s += ztab(X1, 0, ("Anzahl der Crêpes", "Preis in €"), [("2", "5"), ("6", "15")],
          [(0, 1, -1, D + "3"), (0, 1, 1, D + "3")], bold={(1, 1)}, m=K)[0]
s += ztab(X2, 0, ("Anzahl der Lebkuchen", "Preis in €"), [("4", "12"), ("1", "3"), ("3", "9")],
          [(0, 1, -1, ":4"), (1, 2, -1, D + "3"), (0, 1, 1, ":4"), (1, 2, 1, D + "3")], bold={(1, 1), (2, 1)}, m=K)[0]
s += ztab(X3, 0, ("Anzahl der Tüten", "Preis in €"), [("3", "12"), ("1", "4"), ("5", "20")],
          [(0, 1, -1, ":3"), (1, 2, -1, D + "5"), (0, 1, 1, ":3"), (1, 2, 1, D + "5")], bold={(1, 1), (2, 1)}, m=K)[0]
s.append(tx(0, -36, r"\textbf{d)} 15 € + 9 € + 20 € = 44 €\hspace{8mm}Alles zusammen kostet 44 €."))
L.append(zeile("1", lb(41, s)))
# 2
s = [tx(0, -1, r"\textbf{a)} Anzahl der Kinder $\rightarrow$ Plätzchen je Kind"), tx(66, -8, r"\textbf{b)}")]
s += ztab(X1, -7, ("Anzahl der Kinder", "Plätzchen je Kind"), [("4", "12"), ("1", "48"), ("6", "8")],
          [(0, 1, -1, ":4"), (1, 2, -1, D + "6"), (0, 1, 1, D + "4"), (1, 2, 1, ":6")], bold={(1, 1), (2, 1)}, m=K)[0]
s += qtab(74, -7, 30, 15, 7, ("Anzahl der Kinder", "Plätzchen je Kind"), [("2", "24"), ("3", "16"), ("8", "6"), ("12", "4")],
          bold={(0, 1), (1, 1), (2, 1), (3, 1)}, font=r"\fontsize{8.5}{10}\selectfont")
s.append(tx(74, -26, r"Doppelt so viele Kinder, halb so viele Plätzchen je Kind. Das Produkt bleibt gleich, 4 $\cdot$ 12 = 48.", 90))
s.append(tx(0, -42, r"6 Kinder bekommen je 8 Plätzchen."))
L.append(zeile("2", lb(47, s)))
# 3
L.append(zeile("3", r"\textbf{a)} wahr. 5-mal so viele Becher kosten 5-mal so viel, 5 $\cdot$ 3 € = 15 €.\par"
               r"\textbf{b)} falsch. Doppelt so viele Elfen brauchen nur halb so lange, also 15 Minuten.\par"
               r"\textbf{c)} falsch. Nach der doppelten Zeit ist die Kerze nicht halb so lang (16 cm statt 9 cm). Das Produkt bleibt nicht gleich, 1 $\cdot$ 18 = 18 und 2 $\cdot$ 16 = 32.\par"
               r"\textbf{d)} wahr. Zur doppelten Menge gehört der doppelte Wert, deshalb ist der Graph eine Gerade durch den Ursprung."))
# 4
s = [tx(0, -1, r"\textbf{a)}"), tx(85, -1, r"\textbf{b)}")]
s += ztab(X1, 0, ("Anzahl der Tüten", "Preis in €"), [("5", "20"), ("1", "4"), ("3", "12")],
          [(0, 1, -1, ":5"), (1, 2, -1, D + "3"), (0, 1, 1, ":5"), (1, 2, 1, D + "3")], bold={(1, 1), (2, 1)}, m=K)[0]
s += ztab(95.5, 0, ("Anzahl der Rentiere", "Zeit in h"), [("6", "4"), ("3", "8")],
          [(0, 1, -1, ":2"), (0, 1, 1, D + "2")], bold={(1, 1)}, m=K)[0]
s.append(tx(0, -34, r"Emils Fehler ist der Wert bei 1. Richtig ist \mbox{20 € : 5 = 4 €.}", 82))
s.append(tx(0, -45, r"3 Tüten kosten 12 €."))
s.append(tx(85, -27, r"Emils Fehler ist der rechte Pfeil. Halb so viele Rentiere brauchen doppelt so lange, also $\cdot$2.", 80))
s.append(tx(85, -45, r"3 Rentiere brauchen 8 Stunden."))
L.append(zeile("4", lb(50, s)))
# 5
L.append(zeile("5", r"\textbf{a)} Graph C, eine Gerade durch den Ursprung (proportional).\par"
               r"\textbf{b)} Graph A, eine Kurve (antiproportional).\par"
               r"\textbf{c)} Graph B, eine Gerade, die nicht durch den Ursprung geht (2 € Grundgebühr)."))
L.append(r"\newpage")
# 6
s = [tx(0, -1, r"\textbf{a)}")]
s += qtab(6, -1, 30, 12, 7.5, ("Zeit in h", "Schneehöhe in cm"), [("2", "3"), ("4", "6"), ("6", "9")],
          bold={(1, 1), (2, 1)}, font=r"\fontsize{8.5}{10}\selectfont")
gx, gy, sx, sy = 86, -72, 6, 4.5          # Ursprung, 1 h und 1 cm Schnee in mm
s += [rf"\draw[gitter,line width=0.3pt,xstep={sx},ystep={2*sy}] ({gx},{gy}) grid ({gx+10*sx},{gy+14*sy});",
      rf"\draw[-{{Stealth[length=1.8mm]}}] ({gx},{gy}) -- ({gx+10.8*sx},{gy});",
      rf"\draw[-{{Stealth[length=1.8mm]}}] ({gx},{gy}) -- ({gx},{gy+15.5*sy});",
      rf"\node[anchor=west,font=\fontsize{{9}}{{10}}\selectfont] at ({gx+10.8*sx+1},{gy}) {{Zeit in h}};",
      rf"\node[anchor=south west,font=\fontsize{{9}}{{10}}\selectfont] at ({gx-1},{gy+15.5*sy+0.5}) {{Schneehöhe in cm}};",
      rf"\node[anchor=north east,font=\fontsize{{8}}{{9}}\selectfont] at ({gx-0.5},{gy-0.5}) {{0}};"]
for i in range(1, 11):
    s.append(rf"\draw ({gx+i*sx},{gy+0.8}) -- ({gx+i*sx},{gy-0.8}) node[below,font=\fontsize{{8}}{{9}}\selectfont] {{{i}}};")
for j in range(2, 15, 2):
    s.append(rf"\draw ({gx+0.8},{gy+j*sy}) -- ({gx-0.8},{gy+j*sy}) node[left,font=\fontsize{{8}}{{9}}\selectfont] {{{j}}};")
s.append(rf"\draw[line width=1.1pt] ({gx},{gy}) -- ({gx+10*sx},{gy+15*sy});")
for p_ in (2, 4, 6):
    s.append(rf"\node[font=\fontsize{{11}}{{11}}\selectfont] at ({gx+p_*sx},{gy+1.5*p_*sy}) {{$\times$}};")
s += [rf"\draw[dashed,-{{Stealth[length=1.6mm]}}] ({gx+5*sx},{gy}) -- ({gx+5*sx},{gy+7.5*sy}) -- ({gx},{gy+7.5*sy});",
      rf"\node[anchor=east,font=\bfseries\fontsize{{8}}{{9}}\selectfont] at ({gx-5.5},{gy+7.5*sy}) {{7,5}};",
      rf"\draw[dashed,-{{Stealth[length=1.6mm]}}] ({gx},{gy+12*sy}) -- ({gx+8*sx},{gy+12*sy}) -- ({gx+8*sx},{gy});",
      tx(0, -22, r"\textbf{b)} Achsen beschriften, Einteilung mit \mbox{1 cm \entspricht{} 1 h} und \mbox{1 cm \entspricht{} 2 cm}, Punkte eintragen, Gerade durch 0 zeichnen.", 76),
      tx(0, -44, r"\textbf{c)} Nach 5 Stunden liegt der Schnee 7,5 cm hoch.\\12 cm Schnee liegen nach 8 Stunden.", 76)]
L.append(zeile("6", lb(78, s)))
# 7
s = [tx(0, -1, r"\textbf{a)} Zeit in h $\rightarrow$ Anzahl der Geschenke", 82), tx(85, -1, r"\textbf{b)} Anzahl der Elfen $\rightarrow$ Zeit in h", 80)]
s += ztab(X1, -7, ("Zeit in h", "Anzahl der Geschenke"), [("4", "120"), ("1", "30"), ("6", "180")],
          [(0, 1, -1, ":4"), (1, 2, -1, D + "6"), (0, 1, 1, ":4"), (1, 2, 1, D + "6")], bold={(1, 1), (2, 1)}, m=K)[0]
s += ztab(95.5, -7, ("Anzahl der Elfen", "Zeit in h"), [("3", "4"), ("1", "12"), ("6", "2")],
          [(0, 1, -1, ":3"), (1, 2, -1, D + "6"), (0, 1, 1, D + "3"), (1, 2, 1, ":6")], bold={(1, 1), (2, 1)}, m=K)[0]
s.append(tx(0, -42, r"Die Zuordnung ist proportional. Die 3 Elfen packen in 6 Stunden 180 Geschenke ein.", 80))
s.append(tx(85, -42, r"Die Zuordnung ist antiproportional. 6 Elfen brauchen 2 Stunden.", 80))
L.append(zeile("7", lb(52, s)))
L.append(zeile("", r"Lösungswort: \textbf{FROHES WEIHNACHTSFEST}"))
open("weihnachtsraetsel-loesung.tex", "w").write(LP + "\n".join(L) + "\n\\end{document}\n")
