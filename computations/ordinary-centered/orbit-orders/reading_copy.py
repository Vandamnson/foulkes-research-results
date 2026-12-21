"""Build the byline-free paper using the existing header and pdfLaTeX."""
from pathlib import Path
import os
import re
from runpy import run_path
from shutil import copyfile
from subprocess import run, PIPE
from tempfile import TemporaryDirectory


root = Path(__file__).resolve().parent
base = "https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/"


def histogram(path):
    from collections import Counter
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor
    import reportlab
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    fonts=Path(reportlab.__file__).parent/"fonts"
    pdfmetrics.registerFont(TTFont("Vera",str(fonts/"Vera.ttf")))
    pdfmetrics.registerFont(TTFont("VeraBold",str(fonts/"VeraBd.ttf")))
    counts=Counter(run_path(str(root/"orbit.py"))["evaluate"]()[1])
    c=canvas.Canvas(str(path),pagesize=(460,103),invariant=1,initialFontName='Vera')
    x=lambda i: 29+2.43*(i-386)
    ink=HexColor('#1B3043')
    rust=HexColor('#9D512A')
    green=HexColor('#116D63')
    c.setFillColor(ink)
    c.setFont('VeraBold',9)
    c.drawString(0,92,'Order of the product across all 5,040 permutations')
    c.setFont('Vera',8)
    c.setFillColor(ink)
    for v in (0,50,100):
        h=18+.65*v
        c.drawRightString(21,h-2.5,str(v))
        c.setLineWidth(.4)
        c.setStrokeColor(HexColor('#BCD2CD'))
        c.line(26,h,374,h)
    for i in (386,410,430,450,470,490,510,526):
        c.drawCentredString(x(i),6,str(i))
    for i,n in counts.items():
        c.setFillColor(green if i!=386 else rust)
        c.rect(x(i)-.92,18,1.84,.65*n,stroke=0,fill=1)
    c.setFillColor(rust)
    c.setFont('VeraBold',8)
    c.drawCentredString(422,79,'Lowest orders')
    c.setFillColor(ink)
    c.setFont('Vera',8)
    for j,i in enumerate(range(386,390)):
        c.setFillColor(rust if j==0 else ink)
        c.drawString(393,63-13*j,str(i))
        c.drawRightString(443,63-13*j,str(counts[i]))
    c.setStrokeColor(rust)
    c.line(393,74,443,74)
    c.setFillColor(rust)
    c.circle(x(386),18.65,1.7,fill=1,stroke=0)
    c.showPage()
    c.save()


def tex(file):
    raw = (root/(file+".md")).read_text().splitlines()
    name = raw[0][2:]
    short = "ORDERS OF MINORS"
    title = name.replace("ordinary Foulkes multiplicities",r"\\ordinary Foulkes multiplicities")
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    header = template.replace("DOCNAME",name).replace("RUNNINGTITLE",short)
    header = header.replace("18 DECEMBER","20 DECEMBER").replace("1.08in","1.02in")
    header = header.replace(".42em",".36em")
    doc = [header,r"{\sffamily\bfseries\fontsize{21}{25}\selectfont "+title+r"\par}\vspace{4pt}"]
    listing = display = False
    for line in raw[2:]:
        if line.startswith("## "):
            title = line[3:]
            key = title.split(".")[0]
            doc.append(r"\pdfbookmark[1]{"+title+"}{sec"+key+"}")
            doc.append(r"\needspace{6\baselineskip}\section*{"+title+r"}\markboth{"+title+r"}{}")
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
        if line.startswith("**"):
            doc.append(r"\needspace{4\baselineskip}")
        def link(m):
            target = m[2]
            if target.startswith("../"):
                target = base+target[3:]
            elif not target.startswith("https://"):
                target = base+"orbit-orders/"+target
            return r"\href{"+target.replace("#",r"\#")+"}{"+m[1]+"}"
        line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",link,line)
        line = re.sub(r"\*\*([^*]+)\*\*",lambda m: r"\textbf{\color{pine}"+m[1]+"}",line)
        line = re.sub(r"\*([^*]+)\*",lambda m: r"\emph{"+m[1]+"}",line)
        doc.append(line.replace("–","--").replace("’","'"))
        if "signed determinant calculation" in line:
            doc.append(r"\par\smallskip\noindent\includegraphics[width=\linewidth]{histogram.pdf}\par")
    assert not listing and not display
    doc.append(r"\end{document}")
    return "\n".join(doc)


def build(file):
    dest = root/"output"/"pdf"
    tmp = root/"tmp"/"pdfs"
    dest.mkdir(exist_ok=True,parents=True)
    tmp.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=tmp) as folder:
        wd = Path(folder)
        histogram(wd/"histogram.pdf")
        (wd/(file+".tex")).write_text(tex(file))
        for _ in range(2):
            result = run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                          "-halt-on-error",file+".tex"],cwd=wd,stdout=PIPE,
                         env=dict(os.environ,SOURCE_DATE_EPOCH="1797724800"))
            output = result.stdout.decode(errors="replace")
            if result.returncode:
                raise RuntimeError(output[-1800:])
        for line in output.splitlines():
            if "epstopdf Warning" not in line and any(x in line for x in ("Overfull","Warning","Output written")):
                print(line)
        copyfile(wd/(file+".pdf"),dest/(file+".pdf"))


if __name__ == "__main__":
    build("Orders")
