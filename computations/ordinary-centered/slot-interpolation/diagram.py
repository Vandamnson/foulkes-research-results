"""Build the area and row-support figures using ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
ink, green, copper, mist, rule, inner, white = [HexColor(c) for c in
    ['#202E40','#08685F','#A34D20','#E2F2EF','#A4BCBA','#4E928C','#FFFFFF']]
def start(name,w,h):
    c=Canvas(name+'.pdf',pagesize=(w,h),invariant=True)
    c.setAuthor('')
    c.setTitle(name.capitalize())
    return c
def txt(c,x,y,s,col=ink,sz=10,bold=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',sz)
    c.setFillColor(col)
    c.drawCentredString(x,y,s)
def segment(c,x,y,u,v,col=ink,width=.7):
    c.setLineWidth(width)
    c.setStrokeColor(col)
    c.line(x,y,u,v)
def box(c,x,y,w,h,col,stroke=rule):
    c.setFillColor(col)
    c.setStrokeColor(stroke)
    c.setLineWidth(.45)
    c.rect(x,y,w,h,fill=1,stroke=1)
c=start('area',440,147)
x=62
top=120
unit=11
for i,n in enumerate([32,26,21,15,14,11,9,7,5]):
    for j in range(n):
        color=green if j<14 else mist if j<21 else white
        box(c,x+j*unit,top-(i+1)*unit,unit,unit,color,inner if color==green else rule)
segment(c,x+231,15,x+231,126,copper,1.3)
segment(c,x,130,x+231,130)
for startpos in [x,x+231]:
    segment(c,startpos,127,startpos,133)
txt(c,x+115.5,136,'first b columns',ink,10,True)
txt(c,x+289,65,'outside N',copper,10)
txt(c,x+76,6,'columns reaching row h',green,10,True)
txt(c,29,top-53,'row h',green,10,True)
segment(c,48,top-49.5,x-2,top-49.5,green,1.2)
c.save()

c=start('supports',440,119)
sets=[{1,4},{0,2,5},{2,4,6},set(range(7))]
for offset,selected,representatives in [(29,[0,1,2,6],[1,0,2,6]),(254,[0,2,3,6],[])]:
    for j in range(7):
        x=offset+j*23
        if j in selected:
            box(c,x,27,19,87,mist,mist)
        txt(c,x+9.5,102,str(j+1),green if j in selected else ink,9,j in selected)
        for i,allowed in enumerate(sets):
            if j not in allowed:
                continue
            strong=representatives and representatives[i]==j
            c.setFillColor(green if strong else rule)
            c.circle(x+9.5,88-i*18,4 if strong else 3.4,fill=1,stroke=0)
    if not representatives:
        c.setStrokeColor(copper)
        c.setLineWidth(.85)
        c.roundRect(offset-3,80,162,16,3,stroke=1,fill=0)
    txt(c,offset+78,8,'Nonzero minor' if representatives else 'Zero minor',green if representatives else copper,10,True)
segment(c,218,12,218,113,rule)
c.save()
