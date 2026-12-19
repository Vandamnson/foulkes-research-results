"""Typeset the Markdown manuscript using ReportLab, the earlier TeX header and TeX Live."""
from pathlib import Path
import os
import re
from runpy import run_path
from shutil import copyfile
from subprocess import run, PIPE
from tempfile import TemporaryDirectory

from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

root = Path(__file__).resolve().parent
base = "https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/"
name = "Moving equal degrees together in the ordinary Foulkes comparison"


def example(path):
    c=canvas.Canvas(str(path),pagesize=(454,110),invariant=1)
    ink,green,rust,light=map(HexColor,("#1B3043","#116D63","#9D512A","#C5D5D7"))
    def label(x,y,t,col=ink,sz=10,face="Helvetica"):
        c.setFont(face,sz)
        c.setFillColor(col)
        c.drawCentredString(x,y,t)
    def arrow(x1,y1,x2,y2,col):
        from math import hypot
        c.setStrokeColor(col)
        c.setLineWidth(1.1)
        c.line(x1,y1,x2,y2)
        v=hypot(x2-x1,y2-y1)
        dx,dy=(x2-x1)/v,(y2-y1)/v
        for sign in (-1,1):
            c.line(x2,y2,x2-5*dx+sign*2*dy,y2-5*dy-sign*2*dx)
    def box(x,y,t,col):
        c.setStrokeColor(col)
        c.setLineWidth(1.15)
        c.roundRect(x-20,y-10,40,20,3,stroke=1,fill=0)
        label(x,y-3.7,t,col,11,"Helvetica-Bold")
    for x,t in [(52,"SPLIT"),(162,"RECEIVE"),(338,"SHIFT TOGETHER")]:
        label(x,98,t,ink,9,"Helvetica-Bold")
    box(52,78,"121",ink)
    box(27,16,"60",ink)
    box(162,78,"61",green)
    box(162,16,"73",green)
    arrow(43,66,29,28,ink)
    arrow(74,78,140,78,green)
    arrow(162,66,162,28,green)
    label(139,43,"+12",green,10,"Helvetica-Bold")
    for x,n in [(260,123),(338,124),(416,124)]:
        box(x,78,str(n),rust)
        box(x,16,str(n-4),rust)
        arrow(x,66,x,28,rust)
        label(x+15,44,"-4",rust,10,"Helvetica-Bold")
    c.setStrokeColor(light)
    c.setLineWidth(.75)
    c.line(213,5,213,90)
    c.showPage()
    c.save()


def tex():
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    doc = [template.replace("DOCNAME",name).replace("18 DECEMBER","19 DECEMBER").replace("1.08in","1in").replace(".42em",".39em").replace("RUNNINGTITLE","ORDINARY FOULKES MULTIPLICITIES")]
    doc.append(r"""{\sffamily\bfseries\fontsize{21}{25}\selectfont Moving equal degrees together in the\\ordinary Foulkes comparison\par}
\vspace{4pt}""")
    listing = display = False
    for line in (root/"Comparison.md").read_text().splitlines()[2:]:
        if line.startswith("##"):
            kind, title = line.split(" ",1)
            key = title.split(".")[0]
            if len(kind) == 2:
                doc.append(r"\pdfbookmark[1]{"+title+"}{sec"+key+"}")
                doc.append(r"\needspace{5\baselineskip}\section*{"+title+r"}\markboth{"+title+r"}{}")
            else:
                doc.append(r"\needspace{5\baselineskip}\subsection*{"+title+r"}")
            continue
        if line.startswith("* "):
            if not listing:
                doc.append(r"\begin{itemize}")
            listing = True
            line = r"\item "+line[2:]
        elif listing:
            listing = False
            doc.append(r"\end{itemize}")
        if line == "$$":
            doc.append(r"\end{equation*}" if display else r"\begin{equation*}")
            display = not display
            continue
        draw = line.startswith('For example let $a=j=120$')
        if draw:
            doc.append(r"\needspace{12\baselineskip}")
        line = re.sub(r"\[([^\]]+)\]\(\.\./([^)]+)\)",
                      lambda m: r"\href{"+base+m[2]+"}{"+m[1]+"}",line)
        line = re.sub(r"\*\*([^*]+)\*\*",lambda m: r"\textbf{\color{pine}"+m[1]+"}",line)
        doc.append(line.replace("–","--").replace("’","'"))
        if draw:
            doc.append(r"\par\smallskip\hfill\includegraphics[width=.92\linewidth]{example.pdf}\hfill\null\par")
    assert not listing and not display
    doc.append(r"\end{document}")
    return "\n".join(doc)


if __name__ == "__main__":
    dest = root/"output"/"pdf"
    tmp = root/"tmp"/"pdfs"
    dest.mkdir(exist_ok=True,parents=True)
    tmp.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=tmp) as folder:
        wd = Path(folder)
        example(wd/"example.pdf")
        (wd/"comparison.tex").write_text(tex())
        for _ in range(2):
            result = run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                          "-halt-on-error","comparison.tex"],cwd=wd,stdout=PIPE,
                         env=dict(os.environ,SOURCE_DATE_EPOCH="1797656400"))
            output = result.stdout.decode(errors="replace")
            if result.returncode:
                raise RuntimeError(output[-1800:])
        for line in output.splitlines():
            if "epstopdf Warning" not in line and any(x in line for x in ("Overfull","Warning","Output written")):
                print(line)
        copyfile(wd/"comparison.pdf",dest/"Degree-shift.pdf")
