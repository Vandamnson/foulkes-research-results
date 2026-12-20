"""Typeset the Markdown manuscript using the earlier TeX header and TeX Live."""
from pathlib import Path
import os
import re
from runpy import run_path
from shutil import copyfile
from subprocess import run, PIPE
from tempfile import TemporaryDirectory


root = Path(__file__).resolve().parent
base = "https://github.com/Vandamnson/foulkes-research-results/blob/main/computations/ordinary-centered/"
name = "Relations between successive Foulkes transfers"


def tex():
    template = run_path(str(root.parent/"sparse-increments"/"reading_copy.py"))["pre"]
    doc = [template.replace("DOCNAME",name).replace("18 DECEMBER","20 DECEMBER").replace("1.08in",".96in").replace(".42em",".3em").replace("top=1.02in","top=.98in").replace("bottom=.95in","bottom=.86in").replace("RUNNINGTITLE","STRIP RELATIONS")]
    doc.append(r"""{\sffamily\bfseries\fontsize{21}{25}\selectfont Relations between successive\\Foulkes transfers\par}
\vspace{4pt}""")
    listing = display = False
    for line in (root/"Strips.md").read_text().splitlines()[2:]:
        if line.startswith(("**Example.**","**A limit of reordering.")):
            doc.append(r"\needspace{8\baselineskip}")
        if line.startswith("##"):
            kind, title = line.split(" ",1)
            key = title.split(".")[0]
            short = {"4":"4. Coincident relations","5":"5. The output bound","6":"6. Comparing the ranks"}.get(key,title)
            if len(kind) == 2:
                doc.append(r"\pdfbookmark[1]{"+title+"}{sec"+key+"}")
                doc.append(r"\needspace{5\baselineskip}\section*{"+title+r"}\markboth{"+short+r"}{}")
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
        line = re.sub(r"\[([^\]]+)\]\(\.\./([^)]+)\)",
                      lambda m: r"\href{"+base+m[2].replace("#",r"\#")+"}{"+m[1]+"}",line)
        line = re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)",
                      lambda m: r"\href{"+m[2]+"}{"+m[1]+"}",line)
        line = re.sub(r"\*\*([^*]+)\*\*",lambda m: r"\textbf{\color{pine}"+m[1]+"}",line)
        doc.append(line.replace("–","--").replace("’","'"))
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
        (wd/"comparison.tex").write_text(tex())
        for _ in range(2):
            result = run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                          "-halt-on-error","comparison.tex"],cwd=wd,stdout=PIPE,
                         env=dict(os.environ,SOURCE_DATE_EPOCH="1797724800"))
            output = result.stdout.decode(errors="replace")
            if result.returncode:
                raise RuntimeError(output[-1800:])
        for line in output.splitlines():
            if "epstopdf Warning" not in line and any(x in line for x in ("Overfull","Warning","Output written")):
                print(line)
        copyfile(wd/"comparison.pdf",dest/"Strips.pdf")
