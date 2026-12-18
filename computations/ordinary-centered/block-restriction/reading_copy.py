"""Build the byline-free manuscript from the Markdown source. Requires ReportLab and TeX Live."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re,subprocess,shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
pre=r"""\documentclass[11pt,letterpaper,twoside]{article}
\usepackage[T1]{fontenc}
\usepackage[letterpaper,left=1.08in,right=1.08in,top=1.02in,bottom=.95in,headheight=23pt,headsep=11pt]{geometry}
\usepackage{amsmath,amssymb,mathtools,newpxtext,newpxmath}
\usepackage{xcolor,microtype,graphicx,fancyhdr,titlesec,enumitem,needspace}
\definecolor{pine}{HTML}{116D63}
\definecolor{ink}{HTML}{1B3043}
\definecolor{rust}{HTML}{9D512A}
\usepackage[colorlinks=true,urlcolor=pine,linkcolor=pine,bookmarksnumbered=true,
 pdftitle={DOCNAME},pdfauthor={}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LO,RE]{\footnotesize\sffamily\color{pine} RUNNINGTITLE}
\fancyhead[LE,RO]{\footnotesize\itshape\color{ink}\nouppercase{\leftmark}}
\fancyfoot[LO,RE]{\footnotesize\sffamily\color{pine} RESEARCH DRAFT\quad / \quad 18 DECEMBER 2026}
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
\noindent{\small\sffamily\bfseries\color{pine} REPRESENTATION THEORY\hfill RESEARCH DRAFT\quad / \quad 18 DECEMBER 2026}\par
\vspace{4pt}\hrule height .65pt\vspace{15pt}
"""

def figure(path):
    c=canvas.Canvas(str(path),pagesize=(456,108),invariant=1)
    c.setStrokeColor(HexColor('#116D63'))
    c.line(1,105,455,105)
    c.setFont('Helvetica-Bold',9.3)
    c.setFillColor(HexColor('#116D63'))
    c.drawString(2,88,'FIRST ROW AND COLUMN')
    for i,w in enumerate((11,7,4,2,2,2)):
        for j in range(w):
            col='#D5E8E4' if i*j==0 else '#116D63'
            c.setFillColor(HexColor(col))
            c.rect(2+j*12,73-i*12,10.5,10.5,fill=1,stroke=0)
    c.setFillColor(HexColor('#1B3043'))
    c.setFont('Times-Bold',14)
    c.drawString(170,79,'Count the dark boxes.')
    c.setFont('Times-Roman',11.5)
    c.drawString(170,58,'The first bound uses only this number.')
    c.drawString(170,41,'Each extra row can carry one more box before')
    c.drawString(170,25,'it affects the comparison. The diagram has 12')
    c.drawString(170,9,'dark boxes in the remaining five rows.')
    c.showPage()
    c.save()

def start():
    title='One free site in the ordinary Foulkes comparison'
    return pre.replace('DOCNAME',title).replace('RUNNINGTITLE','ORDINARY FOULKES MULTIPLICITIES')+r'''
{\sffamily\bfseries\fontsize{22}{26}\selectfont One free site in the ordinary\\Foulkes comparison\par}
\vspace{6pt}
{\itshape We propose finite bounds for the ordinary conjecture in characteristic zero. The first allows $3a-2$ boxes below the first row at height $a$. Letting one site approach zero reduces the question to an ordered sequence of transfers on the remaining sites. Independent review and formal verification are pending.\par}
\vspace{5pt}
\noindent\includegraphics[width=\linewidth]{guide.pdf}\par
'''
def tex():
    out=[start()]
    for part in ('One-site',):
        lines=(root/(part+'.md')).read_text().splitlines()
        item=False
        for line in lines[4:]:
            if line.startswith('## '):
                title=line[3:]
                n=int(title.split('.')[0])
                if n not in (1,4):out.append(r'\clearpage')
                if n in (1,2,3,4,7,8):out.append(r'\fontsize{10}{12.0}\selectfont')
                else:out.append(r'\fontsize{10.5}{13}\selectfont')
                out.append(r'\pdfbookmark[1]{'+title+'}{sec'+str(n)+'}')
                out.append(r'\section*{'+title+r'}\markboth{'+title+r'}{}')
                continue
            if line.startswith('### '):
                sub=line[4:]
                if sub.startswith(('3.3','7.2','8.2')):out.append(r'\clearpage')
                out.append(r'\pdfbookmark[2]{'+sub+'}{sub'+sub.split()[0]+'}')
                out.append(r'\needspace{5\baselineskip}\subsection*{'+sub+'}')
                continue
            if line.startswith('* '):
                if not item:out.append(r'\begin{itemize}')
                item=True
                line=r'\item '+line[2:]
            elif item:
                item=False
                out.append(r'\end{itemize}')
            line=re.sub(r'\*\*([^*]+)\*\*',lambda m:r'\textbf{\color{pine}'+m[1]+'}',line)
            line=re.sub(r'\[([^\]]+)\]\([^)]+\.md\)',lambda m:r'\textit{'+m[1]+'}',line)
            line=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:r'\href{'+m[2]+'}{'+m[1]+'}',line)
            line=line.replace('–','--').replace('’',"'")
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
        figure(wd/'guide.pdf')
        (wd/'paper.tex').write_text(tex())
        for _ in range(2):
            run=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','paper.tex'],cwd=wd,stdout=subprocess.PIPE)
            out=run.stdout.decode(errors='replace')
            if run.returncode:raise RuntimeError(out[-1900:])
        for line in out.splitlines():
            if 'Overfull' in line or 'Warning' in line or 'Output written' in line:print(line)
        shutil.copyfile(wd/'paper.pdf',dest/'One-free-site.pdf')
