from email.parser import BytesParser
from email.policy import default
from pathlib import Path
import sys
out=Path(sys.argv[1])
for k, hdr in {
    'ascii': 'filename="a;b.pdf"',
    'utf8': "filename*=utf-8''Perizia-citt%C3%A0.pdf",
    'dos': "filename*=cp850''Perizia-citt%84.pdf",
    'ew': 'filename="=?UTF-8?Q?citt=C3=A0.pdf?="',
    'both': "filename=choice.pdf; filename*=utf-8''second.pdf",
    'cross': 'filename=choice.pdf',
    'continued': "filename*0*=utf-8''a; filename*1*=b.pdf",
    'badhex': "filename*=utf-8''name%Y2.pdf",
    'invalid-utf8': "filename*=utf-8''name%FF.pdf",
    'duplicate': 'filename=choice.pdf; filename=second.pdf',
}.items():
    ct='application/pdf' if k!='cross' else 'application/pdf; name=second.pdf'
    raw=(
        'MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=example\r\n\r\n'
        '--example\r\nContent-Type: text/plain\r\nContent-Disposition: attachment; filename=prima.txt\r\n\r\nPrima\r\n'
        f'--example\r\nContent-Type: {ct}\r\nContent-Disposition: attachment; {hdr}\r\n'
        'Content-Transfer-Encoding: base64\r\n\r\nQUJD\r\n--example--\r\n'
    ).encode('ascii')
    (out/f'extra-{k}.eml').write_bytes(raw)
    if k in ('ascii','utf8','dos'):
        msg=BytesParser(policy=default).parsebytes(raw)
        parts=list(msg.iter_attachments())
        assert len(parts)==2 and not msg.defects
        assert parts[1].get_filename()=={'ascii':'a;b.pdf','utf8':'Perizia-città.pdf','dos':'Perizia-cittä.pdf'}[k]
        assert parts[1].get_payload(decode=True)==b'ABC'
        (out/f'extra-{k}.oracle.tsv').write_text(''.join(f'{n}\t{p.get_filename().encode().hex()}\t{p.get_payload(decode=True).hex()}\n' for n,p in enumerate(parts,1)))
