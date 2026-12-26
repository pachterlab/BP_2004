"""New visual summaries derived from the transcribed journal table and archived counts."""
from html import escape
from collections import Counter
import csv
from reproduce import DATA, OUT, METHODS, journal

ink, muted, line = '#132d3d', '#425f70', '#c8d5da'
teal, rust = '#006963', '#a33f1e'


class Canvas:
    def __init__(self, w, h, title, desc):
        self.out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">',
                    f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>',
                    '<rect width="100%" height="100%" fill="#ffffff"/>',
                    '<g font-family="Helvetica, Arial, sans-serif">']
    def text(self, x,y,s,size=14,color=ink,weight=400,anchor='start'):
        self.out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')
    def rect(self,x,y,w,h,fill,tip=''):
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"><title>{escape(tip)}</title></rect>')
    def save(self,file):
        (OUT/file).write_text('\n'.join(self.out+['</g></svg>','']),encoding='utf-8')


def table():
    order, vals = journal()
    c=Canvas(1030,845,'Exon coverage in the CFTR region',
             'Each row compares coverage for one species as organisms are added. Positive differences favor MAVID. The last two columns give absolute coverage in the full alignment.')
    c.text(23,30,'BRAY AND PACHTER     /     GENOME RESEARCH     /     2004',13,teal,700)
    c.text(1004,30,'TABLE 1     /     NEW VISUALIZATION',13,muted,700,'end')
    c.text(23,73,'Exon coverage in the CFTR region',33,ink,700)
    c.text(23,104,'Each cell gives MAVID minus MLAGAN coverage in percentage points. Human is included in every alignment.',17)
    x0,y0,dx,dy=130,193,36,28
    c.text(x0,150,'Number of sequences in the alignment',15,ink,700)
    c.text(936,150,'All 21 sequences',15,ink,700,'middle')
    c.rect(866,134,1,616,line)
    c.text(23,180,'Species',14,muted,700)
    for j in range(20):
        c.text(x0+j*dx+17,180,j+2,14,muted,700,'middle')
    for x,method,col in [(901,'MAVID',teal),(972,'MLAGAN',rust)]:
        c.text(x,180,method,13,col,700,'middle')
    counts=Counter()
    for i,sp in enumerate(order):
        y=y0+dy*i
        c.text(23,y+18,sp,15)
        for j in range(i,20):
            x=x0+dx*j
            a,b=(vals[m,sp,j+2] for m in METHODS)
            d=a-b
            counts['MAVID' if d>0 else 'MLAGAN' if d<0 else 'tie']+=1
            bg,fg=('#eaf0f2','#587182')
            if d>0:
                bg,fg=(teal,'white') if d>=20 else ('#b7e3db', '#004d48')
            if d<0:
                bg,fg=(rust,'white') if d<=-20 else ('#f8d3bf','#873118')
            c.rect(x,y,34,26,bg,f'{sp}, {j+2} sequences. MAVID {a}%, MLAGAN {b}%.')
            c.text(x+17,y+18,('+' if d>0 else '')+str(d).replace('-','−'),14,fg,700 if d else 400,'middle')
        for x,m in zip((901,972),METHODS):
            c.text(x,y+18,str(vals[m,sp,21])+'%',15,ink,400,'middle')
    c.text(156,562,'Higher coverage in 210 comparisons',16,ink,700)
    for i,(key,lbl,col) in enumerate([('MAVID','MAVID higher',teal),('tie','Equal at published precision','#587182'),('MLAGAN','MLAGAN higher',rust)]):
        y=589+i*34
        c.rect(157,y-10,14,14,col)
        c.text(218,y+3,counts[key],17,col,700,'end')
        c.text(234,y+3,lbl,16)
    c.text(156,714,'Darker cells mark differences of at least 20 points.',14,muted)
    c.rect(23,771,981,1,line)
    c.text(23,801,'Each species enters at the first filled cell in its row. Blank cells precede its inclusion.',16)
    c.text(23,827,'Coverage percentages are rounded as in the paper. Comparisons share species and sequences.',15,muted)
    c.save('Table1/coverage.svg')


def fig3():
    with (DATA/'figure3.csv').open() as f:
        six=list(csv.DictReader(f))
    x,y,z,b,r,m=[int(row['exons']) for row in six]
    total=x+y+z+b+r+m
    c=Canvas(960,475,'Chromosome 20 exon coverage','The six counts are from Figure2.xls and Figure 3 in the published paper. Percentages use all RefSeq exons.')
    c.text(24,30,'BRAY AND PACHTER     /     FIGURE 3     /     RECONSTRUCTION',14,teal,700)
    c.text(24,72,'Human chromosome 20 RefSeq exons',30,ink,700)
    c.text(24,106,f'The four categories below account for all {total:,} exons.',17,muted)
    groups=[('Anchored in mouse or rat',b+r+m,teal),('Aligned without an anchor',z,'#446992'),('In map and uncovered',y,'#9b6624'),('Outside homology map',x,'#8c8582')]
    start=25
    for i,(name,num,col) in enumerate(groups):
        width=round(906*num/total,2)
        c.rect(round(start,2),135,width,50,col,name)
        start+=width
        yy=228+38*i
        c.rect(25,yy-13,15,15,col)
        c.text(54,yy,name,18)
        c.text(360,yy,f'{num:,}',18,ink,700,'end')
        c.text(460,yy,f'{num/total:.1%}',18,ink,700,'end')
    c.rect(497,209,1,144,line)
    c.text(530,228,'Exons covered by anchors',18,teal,700)
    c.text(530,263,f'{b:,} in both species',18)
    c.text(530,294,f'{r} in rat alone and {m} in mouse alone',18)
    c.text(530,332,f'{b+r+m:,} of {total:,} exons  =  {(b+r+m)/total:.1%}',20,teal,700)
    c.rect(25,376,906,1,line)
    c.text(25,413,f'Anchors and additional alignments together cover {b+r+m+z:,} exons.',19,ink,700)
    c.text(25,446,f'This is {(b+r+m+z)/total:.1%} of all exons and {(b+r+m+z)/(total-x):.1%} of the {total-x:,} exons in the homology map.',17,muted)
    c.save('Figure3/coverage.svg')


if __name__=='__main__':
    table()
    fig3()
