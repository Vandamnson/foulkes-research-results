"""Build a byline-free reading copy from Scalar.md. Requires ReportLab and TeX Live."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re,subprocess,shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
def guide(path):
    c=canvas.Canvas(str(path),pagesize=(460,83),invariant=1)
    c.setTitle("Two steps in the construction")
    ink=HexColor('#1B3043')
    colors=[HexColor('#116D63'),HexColor('#9D512A')]
    for j,(title,lead,detail) in enumerate([
           ("SECTIONS 5 TO 7","Insert one scalar letter","Project near the sorted weight"),
           ("SECTIONS 8 AND 9","Fill the unused sites","Count copies using interlacing")]):
        x=4+j*235
        c.setLineWidth(1.25)
        c.setStrokeColor(colors[j])
        c.line(x,76,x+216,76)
        c.setFillColor(colors[j])
        c.setFont("Helvetica-Bold",9)
        c.drawString(x,60,title)
        c.setFillColor(ink)
        c.setFont("Times-Bold",14.4)
        c.drawString(x,39,lead)
        c.setFont("Times-Roman",12.6)
        c.drawString(x,21,detail)
        c.setLineWidth(.35)
        c.line(x,7,x+216,7)
    c.showPage()
    c.save()

pre=r"""\documentclass[10pt,letterpaper,twoside]{article}
\usepackage[T1]{fontenc}
\usepackage[letterpaper,left=1.08in,right=1.08in,top=1.02in,bottom=.95in,headheight=23pt,headsep=11pt]{geometry}
\usepackage{amsmath,amssymb,mathtools,newpxtext,newpxmath}
\usepackage{xcolor,microtype,graphicx,fancyhdr,titlesec,enumitem,needspace}
\definecolor{pine}{HTML}{116D63}
\definecolor{ink}{HTML}{1B3043}
\definecolor{rust}{HTML}{9D512A}
\usepackage[colorlinks=true,urlcolor=pine,linkcolor=pine,bookmarksnumbered=true,
 pdftitle={Ordinary Foulkes multiplicities with several intermediate rows},pdfauthor={}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LO,RE]{\footnotesize\sffamily\color{pine} ORDINARY FOULKES MULTIPLICITIES}
\fancyhead[LE,RO]{\footnotesize\itshape\color{ink}\nouppercase{\leftmark}}
\fancyfoot[LO,RE]{\footnotesize\sffamily\color{pine} RESEARCH DRAFT\quad / \quad 17 DECEMBER 2026}
\fancyfoot[LE,RO]{\large\color{ink}\thepage}
\renewcommand{\headrule}{\hbox to\headwidth{\color{pine}\leaders\hrule height .4pt\hfill}}
\titleformat{\section}{\sffamily\Large\bfseries\color{pine}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\large\bfseries\color{ink}}{}{0pt}{}
\titlespacing*{\section}{0pt}{1.4em}{.65em}
\titlespacing*{\subsection}{0pt}{1em}{.45em}
\setlength{\parindent}{0pt}
\setlength{\parskip}{.42em plus .08em minus .04em}
\setlist[itemize]{leftmargin=1.4em,topsep=2pt,itemsep=4pt,label={\color{pine}\textbullet}}
\setlength{\emergencystretch}{1.8em}
\clubpenalty=10000\widowpenalty=10000
\raggedbottom
\begin{document}
\color{ink}
\thispagestyle{empty}\enlargethispage{2.2\baselineskip}
\noindent{\small\sffamily\bfseries\color{pine} REPRESENTATION THEORY\hfill RESEARCH DRAFT\quad / \quad 17 DECEMBER 2026}\par
\vspace{4pt}\hrule height .65pt\vspace{15pt}
{\sffamily\bfseries\fontsize{24}{27}\selectfont
Ordinary Foulkes multiplicities \\with several intermediate rows\par}
\vspace{6pt}
{\itshape When the second row is close to the smaller degree, the comparison allows a growing number of intermediate rows before a drop in width. Independent review and formal verification are pending. The unrestricted conjecture remains open here.\par}
"""
def tex():
    lines=(root/'Scalar.md').read_text().splitlines()
    out=[pre]
    item=False
    for line in lines[4:]:
        if line.startswith("## "):
            title=line[3:]
            label=title.split('.')[0]
            if label!='1':out.append(r'\clearpage')
            mark={'1':'Several intermediate rows','7':'A projection on multiplicity spaces','Appendix A':'A small third row'}.get(label,title)
            out.append(r'\needspace{6\baselineskip}\section*{'+title+r'}\markboth{'+mark+r'}{}')
            continue
        if line.startswith('### '):
            if line.startswith(('### 4.2.', '### 5.2.', '### 7.2.', '### A.2.', '### A.3.', '### A.4.')):out.append(r'\clearpage')
            if line.startswith('### A.3.'):
                out.append(r'\linespread{.976}\selectfont\setlength{\parskip}{.25em}\setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}')
            out.append(r'\needspace{5\baselineskip}\subsection*{'+line[4:]+'}')
            continue
        if line.startswith("* "):
            if not item:out.append(r'\begin{itemize}')
            item=True
            line=r'\item '+line[2:]
        elif item:
            item=False
            out.append(r'\end{itemize}')
        line=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:r'\href{'+m[2]+'}{'+m[1]+'}',line)
        line=re.sub(r'\*\*([^*]+)\*\*',lambda m:r'\textbf{\color{pine}'+m[1]+'}',line)
        line=line.replace('–','--').replace('’',"'")
        if line.startswith('The proof retains'):
            out.append(r'\par\hfill\includegraphics[width=.965\linewidth]{guide.pdf}\hfill\null\par')
        out.append(line)
    out.append(r'\end{document}')
    return '\n'.join(out)

if __name__=='__main__':
    dest=root/'output'/'pdf'
    dest.mkdir(exist_ok=True,parents=True)
    tmp=root/'tmp'/'pdfs'
    tmp.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=tmp) as folder:
        wd=Path(folder)
        guide(wd/'guide.pdf')
        (wd/'comparison.tex').write_text(tex())
        for _ in range(2):
            run=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','comparison.tex'],cwd=wd,stdout=subprocess.PIPE)
            out=run.stdout.decode(errors='replace')
            if run.returncode:
                raise RuntimeError(out[-1900:])
        for line in out.splitlines():
            if 'Overfull' in line or 'Warning' in line or 'Output written' in line:print(line)
        shutil.copyfile(wd/'comparison.pdf',dest/'Scalar-projection.pdf')
