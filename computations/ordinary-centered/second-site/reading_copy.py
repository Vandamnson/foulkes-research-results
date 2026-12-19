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
name = "A second large site in the ordinary Foulkes comparison"


def example(path):
    c = canvas.Canvas(str(path), pagesize=(458,103), invariant=1)
    ink, green, rust = map(HexColor, ("#1B3043","#116D63","#9D512A"))
    mu=(10,5,2,2,2,2)
    for x, label, mid, end in (
        (0,"INPUT",(7,2,2,2,2,0),(2,2,2,2,0,0)),
        (235,"OUTPUT",(7,5,2,2,2,0),(5,2,2,2,0,0))):
        c.setFillColor(ink)
        c.setFont("Helvetica-Bold",10)
        c.drawString(x+1,90,label)
        for a,n in enumerate(mu):
            for b in range(n):
                hue= rust if b>=mid[a] else (green if b>=end[a] else HexColor("#D2DEE3"))
                c.setFillColor(hue)
                c.rect(x+1+13*b,72-13*a,12,12,fill=1,stroke=0)
        c.setFont("Helvetica",10)
        for k,(hue,caption,n) in enumerate(((rust,"First strip",sum(mu)-sum(mid)),(green,"Second strip",sum(mid)-sum(end)),(ink,"Remaining",sum(end)))):
            c.setFillColor(hue)
            c.drawString(x+90,51-15*k,caption)
            c.drawRightString(x+176,51-15*k,str(n))
    c.showPage()
    c.save()


def tex():
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    doc = [template.replace("DOCNAME",name).replace("18 DECEMBER","19 DECEMBER").replace("1.08in","1in").replace(".42em",".39em").replace("RUNNINGTITLE","ORDINARY FOULKES MULTIPLICITIES")]
    doc.append(r"""{\sffamily\bfseries\fontsize{18}{22}\selectfont A second large site in the ordinary Foulkes comparison\par}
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
        draw = line.startswith('Here $x=z=u=0$')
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
        copyfile(wd/"comparison.pdf",dest/"Second-site.pdf")
