"""Typeset the extension. Requires ReportLab and TeX Live as in the companion paper."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re,runpy,shutil,subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
pre=runpy.run_path(str(root.parent/'cap-separation'/'reading_copy.py'))['pre']
chapters=[
    ('Comparison','The ordinary comparison'),
    ('Powers','Relations among powers at two sites'),
    ('Derivative','The first derivative'),
    ('Detection','Bounding the undetected classes'),
    ('Separation','Separation at the new cutoff'),
    ('Reserve','Replacing the missing copies')]
parts={name:chr(65+i) for i,(name,_) in enumerate(chapters)}
repo='https://github.com/Vandamnson/foulkes-research-results/blob/'
earlier=repo+'19f17888f6024aed2c5af0980c0670943d3bbfe4/computations/ordinary-centered/'

def figure(path):
    c=canvas.Canvas(str(path),pagesize=(456,81),invariant=1)
    pine,ink,orange,bg=map(HexColor,('#116D63','#1B3043','#A54722','#BADCD4'))
    c.setStrokeColor(pine)
    c.setLineWidth(.55)
    for y in (1,80):c.line(1,y,455,y)
    c.setFont('Helvetica-Bold',8.4)
    c.setFillColor(pine)
    c.drawString(1,66,'ONE INCREMENT')
    c.setFont('Helvetica',9)
    c.setFillColor(ink)
    c.drawString(107,66,'a = 9,  b = 10')
    c.drawRightString(455,66,'Shape (63, 11, 8, 8)')
    for i,(txt,d) in enumerate((('Inner degree',208),('Outer degree',4850))):
        y=46-17*i
        c.setFont('Times-Roman',10.3)
        c.setFillColor(ink)
        c.drawString(1,y,txt)
        c.setFillColor(bg)
        c.rect(82,y-1,7519*.022,9,fill=1,stroke=0)
        c.setFillColor(orange)
        c.rect(82+7519*.022,y-1,d*.022,9,fill=1,stroke=0)
        c.setFillColor(ink)
        c.setFont('Helvetica-Bold',9.4)
        c.drawRightString(454,y,f'+{d:,}  =  {d+7519:,}')
    c.setFont('Helvetica',8.6)
    c.setFillColor(ink)
    c.drawString(1,9,'Both start at 7,519. The orange segments show the two increases for the same tail.')
    c.showPage()
    c.save()

def start():
    title='Ordinary Foulkes comparison through 3a boxes below the first row'
    return pre.replace('DOCNAME',title).replace('RUNNINGTITLE','ORDINARY FOULKES MULTIPLICITIES')+r'''
{\sffamily\bfseries\fontsize{21}{25}\selectfont Ordinary Foulkes comparison through\\$3a$ boxes below the first row\par}
\vspace{4pt}
{\itshape At the next degree, two high powers can overlap. We describe all such relations in the required range and construct enough replacements for the classes missed by partial polarization.\par}
\vspace{3pt}
\noindent\includegraphics[width=\linewidth]{guide.pdf}\par
\fontsize{10.7}{13.5}\selectfont
'''

def link(m):
    text,target=m.groups()
    if target.startswith('../'):return r'\href{'+earlier+target[3:]+'}{'+text+'}'
    if target.split('.')[0] in parts:
        ch=parts[target.split('.')[0]]
        return r'\hyperlink{part'+ch+'}{'+text+' (Part '+ch+')}'
    return r'\href{'+repo+'main/computations/ordinary-centered/triple-degree/'+target+'}{'+text+'}'

def tex():
    out=[start()]
    for name,title in chapters:
        part=parts[name]
        if part!='A':out.extend([r'\clearpage',r'\fontsize{10.7}{13.5}\selectfont'])
        out.append(r'\hypertarget{part'+part+r'}{}\pdfbookmark[0]{'+part+'  '+title+'}{block'+part+'}')
        out.append(r'\markboth{'+part+r'\enspace '+title+'}{}')
        if part!='A':out.append(r'\section*{'+part+r'\enspace '+title+'}')
        lines=(root/(name+'.md')).read_text().splitlines()
        block=None
        i=2
        while i<len(lines):
            line=lines[i]
            i+=1
            kind='itemize' if line.startswith('* ') else 'enumerate' if re.match(r'^\d+\. ',line) else None
            if block!=kind:
                if block:out.append(r'\end{'+block+'}')
                if kind:out.append(r'\begin{'+kind+'}')
                block=kind
            if kind:line=r'\item '+line.split(' ',1)[1]
            if line.startswith('|'):
                table=[line]
                while i<len(lines) and lines[i].startswith('|'):
                    table.append(lines[i])
                    i+=1
                out.append(r'\begin{center}\begin{tabular}{r r r r r}\hline')
                for j,row in enumerate(table):
                    if j!=1:
                        out.append(' & '.join(v.strip() for v in row.strip('|').split('|'))+r'\\')
                    else:out.append(r'\hline')
                out.append(r'\hline\end{tabular}\end{center}')
                continue
            if line.startswith('##'):
                level,heading=line.split(' ',1)
                idx=heading.split('.')[0]
                key=part+idx
                if level=='##':
                    if key in ('A2',):
                        out.extend([r'\clearpage',r'\fontsize{10.8}{13.6}\selectfont'])
                    out.append(r'\pdfbookmark[1]{'+heading.replace('$','')+'}{'+part+str(i)+'}')
                    out.append(r'\needspace{6\baselineskip}\subsection*{'+heading+'}')
                else:out.append(r'\needspace{5\baselineskip}{\sffamily\bfseries\color{pine} '+heading+r'}\par')
                continue
            line=re.sub(r'\*\*([^*]+)\*\*',lambda m:r'\textbf{'+m[1]+'}',line)
            line=re.sub(r'\[([^\]]+)\]\(([^)]+\.(?:md|py|txt)(?:#[^)]*)?)\)',link,line)
            out.append(line.replace('–','--').replace('’',"'"))
        if block:out.append(r'\end{'+block+'}')
    return '\n'.join(out+[r'\end{document}'])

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
        shutil.copyfile(wd/'paper.pdf',dest/'Three-a.pdf')
