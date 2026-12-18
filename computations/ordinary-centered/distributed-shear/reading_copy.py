"""Build a byline-free reading copy from Comparison.md. Requires ReportLab and TeX Live."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re,subprocess,shutil
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
def guide(path):
    c=canvas.Canvas(str(path),pagesize=(460,83),invariant=1)
    c.setTitle("Two roles for pure scalar sites")
    ink=HexColor('#1B3043')
    colors=[HexColor('#116D63'),HexColor('#9D512A')]
    for j,(title,lead,detail) in enumerate([
           ("RESTRICTION","Enforce vanishing","Give each site positive degree"),
           ("HIGHEST WEIGHT","Distribute the shear","Use the pure sites in the correction")]):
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
 pdftitle={Ordinary Foulkes multiplicities with a third row approaching the outer degree},pdfauthor={}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LO,RE]{\footnotesize\sffamily\color{pine} ORDINARY FOULKES MULTIPLICITIES}
\fancyhead[LE,RO]{\footnotesize\itshape\color{ink}\nouppercase{\leftmark}}
\fancyfoot[LO,RE]{\footnotesize\sffamily\color{pine} RESEARCH DRAFT\quad / \quad 16 DECEMBER 2026}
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
\noindent{\small\sffamily\bfseries\color{pine} REPRESENTATION THEORY\hfill RESEARCH DRAFT\quad / \quad 16 DECEMBER 2026}\par
\vspace{4pt}\hrule height .65pt\vspace{15pt}
{\sffamily\bfseries\fontsize{24}{27}\selectfont
Ordinary Foulkes multiplicities with a\\third row approaching the outer degree\par}
\vspace{6pt}
{\itshape This research draft gives an explicit sufficient condition for the ordinary comparison, with no extra bound on the number of rows. Independent review is pending.\par}
"""
def tex():
    lines=(root/'Comparison.md').read_text().splitlines()
    out=[pre]
    item=False
    for line in lines[4:]:
        if line.startswith("## "):
            title=line[3:]
            label=title.split('.')[0]
            if label in ['4','5','6','8','Appendix A','Appendix B','Appendix C']:
                out.append(r'\clearpage')
            if label=='4':
                out.append(r'\linespread{.976}\selectfont\setlength{\parskip}{.24em}\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}\enlargethispage{.6\baselineskip}')
            if label=='Appendix A':
                out.append(r'\linespread{.99}\selectfont\setlength{\parskip}{.28em}\setlength{\abovedisplayskip}{6pt}\setlength{\belowdisplayskip}{6pt}\enlargethispage{1.15\baselineskip}')
            if label=='Appendix B':
                out.append(r'\linespread{0.995}\selectfont\setlength{\parskip}{.46em}\setlength{\abovedisplayskip}{10pt}\setlength{\belowdisplayskip}{10pt}')
            mark={'Appendix A':'Centered configurations','Appendix B':'Lifting in the pure-power quotient','Appendix C':'Partition estimates and the inverse'}.get(label,title)
            out.append(r'\needspace{6\baselineskip}\section*{'+title+r'}\markboth{'+mark+r'}{}')
            continue
        if line.startswith('### '):
            if line.startswith(('### 3.1.', '### 3.3.', '### 4.2.')):out.append(r'\clearpage')
            if line.startswith('### 4.2.'):
                out.append(r'\linespread{1.0}\selectfont\setlength{\parskip}{.42em}\setlength{\abovedisplayskip}{8pt}\setlength{\belowdisplayskip}{8pt}')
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
        if line.startswith(('Thus $G_r$ represents','Standardize each semistandard')) or 'Restriction.}' in line or 'One nonlinear site.}' in line:
            out.append(r'\clearpage')
        if line.startswith('The diagonal is immediate'):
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
        shutil.copyfile(wd/'comparison.pdf',dest/'Distributed-shear.pdf')

