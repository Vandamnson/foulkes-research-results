"""ReportLab diagram for the tail statistic. Regeneration is optional."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
c=canvas.Canvas("tail.pdf",pagesize=(425,148),invariant=True)
c.setTitle("Selecting six columns of a tail of height at most six")
navy="#202E40"
pine="#08685F"
blue="#DAE8E7"
orange="#AB4825"
def label(x,y,s,size=10,color=navy,bold=False):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.drawString(x,y,s)
def grid(x,y,col):
    c.setFillColor(HexColor(col))
    c.roundRect(x,y,13.8,13.8,1.3,fill=1,stroke=0)
heights=(6,5,5,4,3,3,2,1,1)
scores=[min(h,6-h) for h in heights]
chosen={1,2,3,4,5,6}
label(5,135,"Tail with six available rows",10,navy,True)
for i,h in enumerate(heights):
    x=5+16*i
    for j in range(6):
        y=113-16*j
        if j<h:
            grid(x,y,blue)
        else:
            c.setStrokeColor(HexColor("#D5DEDF"))
            c.setLineWidth(.45)
            c.roundRect(x,y,13.8,13.8,1.3,fill=0,stroke=1)
    col=pine if i in chosen else "#74828A"
    label(x+4,17,str(scores[i]),10,col,True)
    if i in chosen:
        c.setFillColor(HexColor(pine))
        c.roundRect(x,10,13.8,2.7,1,stroke=0,fill=1)
label(180,119,"Each column contributes the smaller",11,navy,True)
label(180,105,"of its height and its unused space.",11,navy,True)
label(180,82,"A full column contributes zero.",10,navy)
label(180,67,"A column of height three contributes three.",10,navy)
label(180,45,"Choose the six largest contributions.",10,pine,True)
label(180,23,"1 + 1 + 2 + 3 + 3 + 2 = 12",12,pine,True)
c.save()
