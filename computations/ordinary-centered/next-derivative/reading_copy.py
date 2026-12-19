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
    ('Next','The derivative at the next degree'),
    ('Four','Separation with four free sites'),
    ('Obstruction','A class missed by partial detection'),
    ('Detection','The exact loss and its replacement')]
parts={name:chr(65+i) for i,(name,_) in enumerate(chapters)}
repo='https://github.com/Vandamnson/foulkes-research-results/blob/'
separation=repo+'7ddfd31fcb3681da7e0dc5c098880c240e734a4c/computations/ordinary-centered/cap-separation/Separation.md'

def figure(path):
    c=canvas.Canvas(str(path),pagesize=(456,85),invariant=1)
    pine,ink,orange=map(HexColor,('#116D63','#1B3043','#B15A25'))
    c.setStrokeColor(pine)
    c.setLineWidth(.5)
    for y in (1,84):c.line(1,y,455,y)
    for off,base,b in [(2,(8,7,0),11),(233,(9,7,0),10)]:
        c.setFont('Helvetica-Bold',8.5)
        c.setFillColor(pine)
        c.drawString(off,69,'ORIGINAL STRIP' if off==2 else 'REPLACEMENT STRIP')
        for i,w in enumerate((11,8,7)):
            for j in range(w):
                c.setFillColor(orange if j>=base[i] else pine)
                c.rect(off+j*9,48-i*11,8.0,9.6,fill=1,stroke=0)
        c.setFillColor(ink)
        c.setFont('Times-Bold',11)
        c.drawString(off+109,48,'(%d, 7)'%base[0])
        c.setFont('Times-Roman',10.2)
        c.drawString(off+109,33,'Add %d boxes'%b)
        c.drawString(off+109,19,'to get (11, 8, 7).')
    c.setFillColor(ink)
    c.setFont('Helvetica',8.0)
    c.drawString(2,8,'For a = 9, the added boxes are orange. Each column receives at most one.')
    c.showPage()
    c.save()

def start():
    title='Ordinary Foulkes comparison through 3a-1 boxes below the first row'
    return pre.replace('DOCNAME',title).replace('RUNNINGTITLE','ORDINARY FOULKES MULTIPLICITIES')+r'''
{\sffamily\bfseries\fontsize{21}{25}\selectfont Ordinary Foulkes comparison through\\$3a-1$ boxes below the first row\par}
\vspace{4pt}
{\itshape The partial polarization test misses a single irreducible summand. We propose a replacement using equal high degrees and prove a separation lemma with four free sites. Independent review and formal verification are pending.\par}
\vspace{3pt}
\noindent\includegraphics[width=\linewidth]{guide.pdf}\par
\fontsize{10.7}{13.5}\selectfont
'''

def link(m):
    text,target=m.groups()
    if target.endswith('Separation.md'):return r'\href{'+separation+'}{'+text+'}'
    if target.split('.')[0] in parts:
        ch=parts[target.split('.')[0]]
        return r'\hyperlink{part'+ch+'}{'+text+' (Part '+ch+')}'
    return r'\href{'+repo+'main/computations/ordinary-centered/next-derivative/'+target+'}{'+text+'}'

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
            if line.startswith(('Fix four distinct indices','This proves the claim, including smaller')):
                out.append(r'\clearpage')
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
                    if key in ('A2','A5','E6') or heading=='Membership in every smaller ideal':
                        out.extend([r'\clearpage',r'\fontsize{10.8}{13.6}\selectfont'])
                    out.append(r'\pdfbookmark[1]{'+heading+'}{'+part+str(i)+'}')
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
        shutil.copyfile(wd/'paper.pdf',dest/'One-more-box.pdf')
