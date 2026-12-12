from pathlib import Path
import sys
job=Path(sys.argv[1])
objects=[
 b'<< /Type /Catalog /Pages 2 0 R >>',
 b'<< /Type /Pages /Count 2 /Kids [3 0 R 4 0 R] >>',
 b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 360 200] /Contents 5 0 R /Resources << /Font << /F1 7 0 R >> >> >>',
 b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 360 200] /Contents 6 0 R /Resources << /Font << /F1 7 0 R >> >> >>',
]
def stream(body):
 return b'<< /Length %d >>\nstream\n'%len(body)+body+b'endstream'
for index,name in enumerate((b'pagina prima',b'pagina seconda')):
 objects.append(stream(b'BT /F1 12 Tf 25 145 Td (Termine fittizio: quindici giorni) Tj 0 -18 Td ('+name+b') Tj'+(b' 0 -18 Td (quindici giorni) Tj' if index==0 and len(sys.argv)>2 and sys.argv[2]=='repeat' else b'')+b' ET\n'))
objects.append(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>')
raw=bytearray(b'%PDF-1.4\n')
offsets=[]
for i,obj in enumerate(objects,1):
 offsets.append(len(raw))
 raw+=b'%d 0 obj\n'%i+obj+b'\nendobj\n'
xref=len(raw)
raw+=b'xref\n0 8\n0000000000 65535 f \n'+b''.join(b'%010d 00000 n \n'%n for n in offsets)
raw+=b'trailer\n<< /Size 8 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n'%xref
job.write_bytes(raw)
