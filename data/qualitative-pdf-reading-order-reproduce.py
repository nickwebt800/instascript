"""Create two authored PDFs and compare pypdf extraction. No input files/network.

Requires reportlab 4.4.9 and pypdf 6.21.4 for the recorded run.
Run: python this_file.py --output practice-output
The output directory receives two fixed-name fictional PDFs and JSON on stdout.
"""
from pathlib import Path
from io import BytesIO
from collections import Counter
import argparse, json, re, hashlib
import reportlab, pypdf
from reportlab.pdfgen import canvas
from pypdf import PdfReader

TURNS = [
    ('T01', 'I: Where did you wait?'),
    ('T02', 'P: By the west door.'),
    ('T03', 'I: What happened next?'),
    ('T04', 'P: We moved to the courtyard.'),
]
def make(order):
    out=BytesIO(); c=canvas.Canvas(out,pagesize=(612,792),invariant=1,pageCompression=0)
    c.setTitle('ORDER-R45 - fictional reading order practice')
    c.setAuthor('InstaScript'); c.setSubject('Authored text, no recording or participant')
    c.setFillColorRGB(.09,.13,.20); c.setFont('Helvetica-Bold',21)
    c.drawString(48,728,'One visible order, two stored orders')
    c.setFont('Helvetica',11);c.drawString(48,696,'ORDER-R45 | Fictional practice only | Read numbered turns top to bottom')
    for i in order:
        y=625-i*95; c.setFillColorRGB(.96,.97,.98);c.rect(48,y-27,516,65,fill=1,stroke=0)
        c.setFillColorRGB(.09,.13,.20); c.setFont('Helvetica-Bold',14);c.drawString(66,y+10,TURNS[i][0])
        c.setFont('Helvetica',14);c.drawString(120,y+10,TURNS[i][1])
    c.setFont('Helvetica',11);c.drawString(48,155,'No interview, audio, identity verification or listening review was used.')
    c.drawString(48,135,'The two files deliberately place text in different content-stream sequences.')
    c.drawString(48,115,'This untagged fixture is not an accessible-document certification or repair tool.')
    c.save();return out.getvalue()
def ids(text):return re.findall(r'\bT0[1-4]\b',text)
def run(output):
    output.mkdir(parents=True,exist_ok=True)
    normal=make([0,1,2,3]);permuted=make([2,0,3,1]);expected=[x[0] for x in TURNS]
    readers=[PdfReader(BytesIO(x)) for x in [normal,permuted]]
    plain=[p.pages[0].extract_text() for p in readers]
    layout=[p.pages[0].extract_text(extraction_mode='layout') for p in readers]
    checks=[normal!=permuted,len(readers[0].pages)==1,len(readers[1].pages)==1,
        ids(plain[0])==expected,ids(plain[1])==['T03','T01','T04','T02'],
        ids(plain[1])!=expected,ids(layout[0])==expected,ids(layout[1])==expected,
        Counter(ids(plain[0]))==Counter(ids(plain[1])),
        all(t in plain[0] and t in plain[1] for _,t in TURNS),
        all(plain[1].count(k)==1 for k in expected),
        readers[0].pages[0].mediabox==readers[1].pages[0].mediabox,
        '/StructTreeRoot' not in readers[0].trailer['/Root'],
        '/StructTreeRoot' not in readers[1].trailer['/Root'],
        '/Annots' not in readers[0].pages[0],'/Annots' not in readers[1].pages[0],
        make([0,1,2,3])==normal,make([2,0,3,1])==permuted,
        plain[0]!=plain[1],layout[0]==layout[1]]
    assert len(checks)==20 and all(checks),checks
    names=['qualitative-pdf-reading-order-control.pdf','qualitative-pdf-reading-order-permuted.pdf']
    for name,data in zip(names,[normal,permuted]):(output/name).write_bytes(data)
    return dict(exercise='ORDER-R45',assertions=20,dependencies=dict(reportlab=reportlab.Version,pypdf=pypdf.__version__),
        intendedTopToBottom=expected,plainOrders=[ids(x) for x in plain],layoutOrders=[ids(x) for x in layout],
        turnCounts=[len(ids(x)) for x in plain],plainTexts=plain,layoutTexts=layout,
        files=[dict(path=n,sha256=hashlib.sha256(d).hexdigest(),bytes=len(d)) for n,d in zip(names,[normal,permuted])],
        limits='Untagged authored one-page PDFs; actual parser modes only. No clipboard, screen reader, OCR, QDA import, speech or accessibility certification.')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path('order-r45-output'))
    print(json.dumps(run(parser.parse_args().output),indent=2))
