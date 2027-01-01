"""Draw the two commuting uses of the retained receiver in LinearFactor.tex."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

c=canvas.Canvas("ReceiverDiagram.pdf",pagesize=(444,75),invariant=1,pageCompression=1)
c.setAuthor("")
c.setTitle("Keeping a common factor")
teal=HexColor("#00655E")
soft=HexColor("#475C68")
ink=HexColor("#192C3C")
def text(x,y,s,font="Helvetica",size=9,color=soft):
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawCentredString(x,y,s)

def array(x,letters,active):
    for i,s in enumerate(letters):
        px=x+(i-(len(letters)-1)/2)*15
        c.setFillColor(teal if i<active else HexColor("#ECF2F3"))
        c.circle(px,37.5,6.55,stroke=0,fill=1)
        text(px,34.6,s,"Helvetica-BoldOblique",8.5,
             HexColor("#FFFFFF") if i<active else ink)

def arrow(a,b):
    direction=1 if b>a else -1
    c.setStrokeColor(teal)
    c.setLineWidth(.9)
    c.line(a,37.5,b,37.5)
    c.line(b,37.5,b-4*direction,40.1)
    c.line(b,37.5,b-4*direction,34.9)

text(65,58,"Four receivers","Helvetica-Bold",10,teal)
text(222,58,"One receiver","Helvetica-Bold",10,teal)
text(379,58,"Extend by z","Helvetica-Bold",10,teal)
array(65,("u","v","w","t"),4)
array(222,("u",),1)
array(379,("u","z"),1)
arrow(203,107)
arrow(241,350)
text(155,43,"Three more factors",size=8)
text(295,43,"Transfer from z",size=8)
text(65,13,"Exclude the exceptional type")
text(222,13,"Leave x, y and z untouched")
text(379,13,"Keep the same slot type")
c.showPage()
c.save()
