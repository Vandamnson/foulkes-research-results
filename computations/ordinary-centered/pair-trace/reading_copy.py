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
name = "A trace bound for the ordinary Foulkes comparison"


def example(path):
    c=canvas.Canvas(str(path),pagesize=(462,109),invariant=1)
    ink,green,rust,light=map(HexColor,("#1B3043","#116D63","#9D512A","#C5D5D7"))
    def label(x,y,t,col=ink,sz=10,face="Helvetica"):
        c.setFont(face,sz)
        c.setFillColor(col)
        c.drawCentredString(x,y,t)
    def arrow(x1,x2,y):
        c.setLineWidth(1)
        c.setStrokeColor(green)
        c.line(x1,y,x2,y)
        c.line(x2-4,y+2.5,x2,y)
        c.line(x2-4,y-2.5,x2,y)
    def box(x,y,t,col):
        c.setStrokeColor(col)
        c.setLineWidth(1.1)
        c.roundRect(x-16,y-9,32,18,3,stroke=1,fill=0)
        label(x,y-3.4,t,col,10,"Helvetica-Bold")
    for x,t in [(54,"INITIAL STATE"),(209,"INTERNAL STEP"),(380,"FINAL STEP")]:
        label(x,98,t,ink,9,"Helvetica-Bold")
    c.setStrokeColor(light)
    c.line(1,91,461,91)
    for x,t in [(54,"510 low sites"),(209,"510 low sites"),(380,"764 low sites")]:
        label(x,9,t,ink,10)
    for x in (54,209):
        box(x,72,"768",rust)
        label(x+41,69,"reserved",rust,8.5)
    box(54,41,"768",ink)
    arrow(87,151,41)
    label(119,49,"split",green,9)
    box(189,41,"129",green)
    box(229,41,"639",green)
    arrow(257,297,41)
    for x,n,col in [(320,"129",ink),(360,"130",green),(400,"385",green),(440,"638",ink)]:
        box(x,41,n,col)
    label(380,70,"254 new linear sites",rust,10)
    c.showPage()
    c.save()


def tex():
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    doc = [template.replace("DOCNAME",name).replace("18 DECEMBER","19 DECEMBER").replace("1.08in","1in").replace(".42em",".39em").replace("RUNNINGTITLE","ORDINARY FOULKES")]
    doc.append(r"""{\sffamily\bfseries\fontsize{19}{23}\selectfont A trace bound for the ordinary Foulkes comparison\par}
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
        draw = line.startswith('For $n=1$ the following')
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
        copyfile(wd/"comparison.pdf",dest/"Pair-trace.pdf")
