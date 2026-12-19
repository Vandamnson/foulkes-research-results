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
name = "Adding sites in the ordinary Foulkes comparison"


def example(path):
    c = canvas.Canvas(str(path), pagesize=(450,96), invariant=1)
    ink, green, rust = map(HexColor, ("#1B3043","#116D63","#9D512A"))
    c.setFont("Helvetica-Bold",10)
    for x,t in ((0, "DONOR"), (91, "SITE DEGREES")):
        c.setFillColor(ink)
        c.drawString(x,84,t)
    for y,donor,slots in ((61,7,(3,2,1,1)),(28,5,(3,2,1,1,1,1))):
        for k,val in enumerate((donor,)+slots):
            x = (92+38*(k-1)) if k else 0
            new = k>=5
            c.setFillColor(HexColor("#F8EADF" if (new or not k) else "#E0F1EE"))
            c.roundRect(x,y-11,31 if k else 54,22,3,stroke=0,fill=1)
            c.setFont("Helvetica-Bold",12)
            c.setFillColor(rust if (new or not k) else green)
            c.drawCentredString(x+(15.5 if k else 27),y-4,str(val))
    c.setFillColor(ink)
    c.setFont("Helvetica",10)
    c.drawString(334,57,"Four sites at the start")
    c.drawString(334,24,"Six sites after transfer")
    c.setFont("Helvetica-Oblique",9)
    c.drawString(0,2,"Two donor letters become singletons. All four linear brackets in the result are symmetric together.")
    c.showPage()
    c.save()


def tex():
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    doc = [template.replace("DOCNAME",name).replace("1.08in","1in").replace(".42em",".39em").replace("RUNNINGTITLE","ORDINARY FOULKES MULTIPLICITIES")]
    doc.append(r"""{\sffamily\bfseries\fontsize{18}{22}\selectfont Adding sites in the ordinary Foulkes comparison\par}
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
        draw = line.startswith('Use separate donor')
        if draw:
            doc.append(r"\needspace{10\baselineskip}")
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
                         env=dict(os.environ,SOURCE_DATE_EPOCH="1797638400"))
            output = result.stdout.decode(errors="replace")
            if result.returncode:
                raise RuntimeError(output[-1800:])
        for line in output.splitlines():
            if "epstopdf Warning" not in line and any(x in line for x in ("Overfull","Warning","Output written")):
                print(line)
        copyfile(wd/"comparison.pdf",dest/"Adding-sites.pdf")
