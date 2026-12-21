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


def tex(file):
    raw = (root/(file+".md")).read_text().splitlines()
    name = raw[0][2:]
    short = "A HEIGHT BOUND" if file=="Cycles" else "A DEGREE BOUND"
    title = name.replace("in ordinary Foulkes multiplicities",r"\\in ordinary Foulkes multiplicities")
    title = title.replace("for ordinary Foulkes multiplicities",r"\\for ordinary Foulkes multiplicities")
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    header = template.replace("DOCNAME",name).replace("RUNNINGTITLE",short)
    header = header.replace("18 DECEMBER","21 DECEMBER").replace("1.08in","1.02in")
    header = header.replace(".42em",".36em")
    doc = [header,r"{\sffamily\bfseries\fontsize{21}{25}\selectfont "+title+r"\par}\vspace{4pt}"]
    listing = display = False
    for line in raw[2:]:
        if line.startswith("## "):
            title = line[3:]
            key = title.split(".")[0]
            if file=="Degrees" and key=="2":
                doc.append(r"\clearpage")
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
                target = base+"cycle-sums/"+target
            return r"\href{"+target.replace("#",r"\#")+"}{"+m[1]+"}"
        line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",link,line)
        line = re.sub(r"\*\*([^*]+)\*\*",lambda m: r"\textbf{\color{pine}"+m[1]+"}",line)
        line = re.sub(r"\*([^*]+)\*",lambda m: r"\emph{"+m[1]+"}",line)
        doc.append(line.replace("–","--").replace("’","'"))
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
        (wd/(file+".tex")).write_text(tex(file))
        for _ in range(2):
            result = run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                          "-halt-on-error",file+".tex"],cwd=wd,stdout=PIPE,
                         env=dict(os.environ,SOURCE_DATE_EPOCH="1797829200"))
            output = result.stdout.decode(errors="replace")
            if result.returncode:
                raise RuntimeError(output[-1800:])
        for line in output.splitlines():
            if "epstopdf Warning" not in line and any(x in line for x in ("Overfull","Warning","Output written")):
                print(line)
        copyfile(wd/(file+".pdf"),dest/(file+".pdf"))


if __name__ == "__main__":
    build("Cycles")
    build("Degrees")
