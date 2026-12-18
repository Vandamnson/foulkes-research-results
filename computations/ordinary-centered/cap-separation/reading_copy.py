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
    c=canvas.Canvas(str(path),pagesize=(456,75),invariant=1)
    c.setStrokeColor(HexColor('#116D63'))
    c.setLineWidth(.45)
    c.line(1,73,455,73)
    c.line(1,1,455,1)
    c.setFont('Helvetica-Bold',8.8)
    c.setFillColor(HexColor('#116D63'))
    c.drawString(2,58,'THE BOUNDARY AT a = 18, b = 19')
    for i,w in enumerate((29,26,26)):
        for j in range(w):
            if i==0 and 25<=j<28:continue
            c.setFillColor(HexColor('#D3E1E5' if i==0 else '#116D63'))
            c.rect(2+j*8.5,42-11*i,7.4,9.3,fill=1,stroke=0)
    c.setFillColor(HexColor('#1B3043'))
    c.setFont('Times-Bold',11)
    c.drawCentredString(227,45,'. . .')
    c.setFont('Helvetica',9.0)
    c.drawString(254,43,'290')
    c.drawString(228,32,'26')
    c.drawString(228,21,'26')
    c.setFont('Times-Bold',13.5)
    c.drawString(295,46,'52 boxes below row one')
    c.setFont('Times-Roman',11)
    c.drawString(295,30,'The first row is shortened here.')
    c.drawString(295,15,'Both lower rows are shown in full.')
    c.showPage()
    c.save()

def start():
    title='Separating high degrees in the ordinary Foulkes comparison'
    return pre.replace('DOCNAME',title).replace('RUNNINGTITLE','ORDINARY FOULKES MULTIPLICITIES')+r'''
{\sffamily\bfseries\fontsize{22}{26}\selectfont Separating high degrees in the\\ordinary Foulkes comparison\par}
\vspace{4pt}
{\itshape We propose a uniform bound on the number of boxes below the first row. A construction on centered vector arguments separates the terms lost to the degree cap from two spaces of polarized forms. Independent review and formal verification are pending.\par}
\vspace{4pt}
\noindent\includegraphics[width=\linewidth]{guide.pdf}\par
'''
def tex():
    out=[start()]
    for part in ('Separation',):
        lines=(root/(part+'.md')).read_text().splitlines()
        item=False
        for line in lines[4:]:
            if line.startswith('## '):
                title=line[3:]
                n=int(title.split('.')[0])
                if n not in (1,8):out.append(r'\clearpage')
                if n in (3,5):out.append(r'\fontsize{11}{14}\selectfont')
                elif n in (1,2,6,7,8,10):out.append(r'\fontsize{10}{12.0}\selectfont')
                else:out.append(r'\fontsize{10.5}{13}\selectfont')
                out.append(r'\pdfbookmark[1]{'+title+'}{sec'+str(n)+'}')
                out.append(r'\section*{'+title+r'}\markboth{'+title+r'}{}')
                continue
            if line.startswith('### '):
                sub=line[4:]
                if sub.startswith(('4.2','4.3','4.4','6.2','6.4','7.2','8.1','8.3','9.2')):out.append(r'\clearpage')
                if sub.startswith(('4.2','4.3','4.4','6.4','8.3')):
                    out.append(r'\fontsize{11}{14.3}\selectfont')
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
        shutil.copyfile(wd/'paper.pdf',dest/'Cap-separation.pdf')
