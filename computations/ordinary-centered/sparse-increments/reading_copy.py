"""Build byline-free reading copies of the four Markdown notes. Requires ReportLab and TeX Live."""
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

def figure(path,short):
    c=canvas.Canvas(str(path),pagesize=(460,87),invariant=1)
    ink=HexColor('#1B3043')
    for j,color in enumerate(('#116D63','#9D512A')):
        hue=HexColor(color)
        x=4+234*j
        c.setStrokeColor(hue)
        c.setFillColor(hue)
        c.setLineWidth(1.2)
        c.line(x,82,x+216,82)
        c.setFont('Helvetica-Bold',9.6)
        if short:
            c.drawString(x,65,['EVEN EXCESS','ODD EXCESS'][j])
            c.setLineWidth(.8)
            for i,w in enumerate([['1','-1'],['1','1','-2']][j]):
                center=x+13+33*i
                c.circle(center,39,11,fill=0,stroke=1)
                c.setFont('Times-Bold',13)
                c.drawCentredString(center,35,w)
            c.setFillColor(ink)
            c.setFont('Times-Italic',12)
            c.drawString(x+84+j*22,35,['One pair','One triple'][j])
            c.setFont('Times-Roman',11.6)
            c.drawString(x,8,['The two powers add to 2.','The three powers have a nonzero sum.'][j])
        else:
            c.drawString(x,65,['SMALL PROFILES','REMAINING PROFILES'][j])
            c.setFillColor(ink)
            c.setFont('Times-Bold',14.5)
            c.drawString(x,44,['Transfer from a long row','Recover a centered polynomial'][j])
            c.setFont('Times-Roman',12)
            c.drawString(x,26,['One double site supplies extra copies.','Use quadratic sites if the horizontal'][j])
            c.drawString(x,11,['Parts II and III give the estimates.','strip cannot fill all remaining sites.'][j])
    c.showPage()
    c.save()

def start(short):
    title='Foulkes multiplicities by pairs and triples' if short else 'Ordinary Foulkes multiplicities at arbitrary height'
    head=('PAIRS AND TRIPLES' if short else 'ORDINARY FOULKES MULTIPLICITIES')
    h=pre.replace('DOCNAME',title).replace('RUNNINGTITLE',head)
    intro=(r'For diagrams with at most $2a+1$ boxes below the first row, where $a$ is the smaller degree, we propose a finite comparison in characteristic zero. The map uses the symmetric multilinear polarization of one long row. A test on centered pairs and triples detects its image.' if short else r'We propose a comparison in characteristic zero for diagrams with a drop in row length. A bounded number of intermediate rows may have any lengths up to a constant times the smaller degree, provided the next row grows sublinearly. The proof uses the preceding separated coordinate paper.')
    display=(r'Foulkes multiplicities by pairs and triples' if short else r'Ordinary Foulkes multiplicities\\at arbitrary height')
    return h+r'{\sffamily\bfseries\fontsize{22}{26}\selectfont '+display+r'''\par}
\vspace{6pt}
{\itshape '''+intro+r''' Independent review and formal verification are pending.\par}
'''

def tex(short):
    out=[start(short)]
    for number,part in enumerate(['Blocks'] if short else ['Comparison','Sparse','Surplus']):
        lines=(root/(part+'.md')).read_text().splitlines()
        item=False
        for line in lines[4:]:
            if line.startswith("## "):
                title=line[3:]
                label=title.split('.')[0]
                loc=part[0]+(label[-1] if label.startswith('Appendix') else label)
                if part=='Surplus':loc='U'+label
                if loc in ('B2','B3','B4','B5','B6','B7','BA','BC','C2','C3','C4','S1','S3','S5','S6','U1','U3','U4','U5'):
                    out.append(r'\clearpage')
                if loc in ('S1','U1'):
                    out.append(r'\pdfbookmark[0]{'+lines[0][2:]+'}{'+part+'}')
                    out.append(r'{\small\sffamily\bfseries\color{rust} PART '+('II' if loc=='S1' else 'III')+r'\quad / \quad '+part.upper()+r'}\par')
                    out.append(r'{\sffamily\bfseries\fontsize{19}{22}\selectfont '+lines[0][2:]+r'\par}')
                if loc in ('B1','C1','C2','C3','C4','C5','BC','BB','B7'):out.append(r'\fontsize{10}{12.2}\selectfont')
                else:out.append(r'\normalsize')
                mark={'Blocks':'Pairs and triples','Comparison':'I. Comparison','Sparse':'II. Sparse','Surplus':'III. Surplus'}[part]
                if short:mark=title
                out.append(r'\pdfbookmark[1]{'+title+'}{sec'+loc+'}')
                out.append(r'\needspace{5\baselineskip}\section*{'+title+r'}\markboth{'+mark+r'}{}')
                if loc=='C1':out.append(r'Part I uses the two notes \textit{Sparse} and \textit{Surplus} in Parts II and III. We refer to the companion \textit{Ordinary Foulkes multiplicities with several rows above the degree cap} as P. Section and equation numbers are local to each part.\par')
                continue
            if line.startswith('### '):
                if not line.startswith('### 5.1.'):out.append(r'\clearpage')
                if part=='Blocks':out.append(r'\normalsize')
                sub=line[4:]
                out.append(r'\pdfbookmark[2]{'+sub+'}{sub'+part+sub.split()[0]+'}')
                out.append(r'\needspace{5\baselineskip}\subsection*{'+sub+'}')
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
            line=re.sub(r'\[([^\]]+)\]\([^)]+\.md\)',lambda m:r'\textit{'+m[1]+'}',line)
            line=line.replace('–','--').replace('’',"'")
            if line.startswith(('Here is the precise elimination','The lifting step uses the argument')):out.append(r'\clearpage')
            if line.startswith('The lifting step uses the argument'):out.append(r'\fontsize{10}{12.1}\selectfont')
            out.append(line)
            if (short and line.startswith('Every summand on the right')) or (not short and line.startswith('In particular, for every fixed integer')):
                out.append(r'\par\vspace{6pt}\hfill\includegraphics[width=.965\linewidth]{guide.pdf}\hfill\null\par')
    out.append(r'\end{document}')
    return '\n'.join(out)

if __name__=='__main__':
    dest=root/'output'/'pdf'
    dest.mkdir(exist_ok=True,parents=True)
    tmp=root/'tmp'/'pdfs'
    tmp.mkdir(parents=True,exist_ok=True)
    for short,name in [(True,'Pairs-and-triples'),(False,'Sparse-increments')]:
        with TemporaryDirectory(dir=tmp) as folder:
            wd=Path(folder)
            figure(wd/'guide.pdf',short)
            (wd/'comparison.tex').write_text(tex(short))
            for _ in range(2):
                run=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','comparison.tex'],cwd=wd,stdout=subprocess.PIPE)
                out=run.stdout.decode(errors='replace')
                if run.returncode:raise RuntimeError(out[-1900:])
            for line in out.splitlines():
                if 'Overfull' in line or 'Warning' in line or 'Output written' in line:print(name,line)
            shutil.copyfile(wd/'comparison.pdf',dest/(name+'.pdf'))
