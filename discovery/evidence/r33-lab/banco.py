"""Contratti R33 Lab. Python 3, input sintetici, nessuna dipendenza esterna."""
import hashlib, json, sqlite3, tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def select(rows, case, matter):
    return [dict(id=r['id'],rev=r['rev'],pos=r['pos'],sha=digest(r['text']))
            for r in rows if r['case']==case and matter in r['issues']]

def resolve(rows, case, ref):
    found=[r for r in rows if r['case']==case and r['id']==ref['id']]
    if len(found)!=1:
        return dict(error='AMBIGUOUS_OR_MISSING',next='inventory')
    r=found[0]
    if (r['rev'],r['pos'],digest(r['text']))!=(ref['rev'],ref['pos'],ref['sha']):
        return dict(error='STALE',next='refresh')
    return dict(passage=r['text'],issues=r['issues'])

def view(db,role):
    sealed=db.execute("select count(distinct role) from work where role in ('validator','devil')").fetchone()[0]<2
    return db.execute('select role,body from work where role=? or ? order by role',(role,not sealed)).fetchall()

def signal(db,event,role,body):
    with db:
        db.execute('insert into work values(?,?,?) on conflict(event) do nothing',(event,role,body))
        if db.execute('select role,body from work where event=?',(event,)).fetchone()!=(role,body):
            raise ValueError('conflicting event')

def run(path):
    db=sqlite3.connect(path)
    db.executescript("""create table work(event text primary key, role text unique, body text);
    create table draft(rev integer,approved text,active text);
    insert into draft values(0,'Intatto','bozza');""")
    signal(db,'1','writer','tesi')
    signal(db,'1','writer','tesi')
    try:
        signal(db,'1','writer','diverso')
    except ValueError:
        pass
    else:
        raise AssertionError('collision')
    assert view(db,'validator')==[]
    signal(db,'2','validator','fonte A')
    assert view(db,'devil')==[]
    signal(db,'3','devil','fonte B contraria')
    assert len(view(db,'writer'))==3
    rows=[dict(case='P',id='A',rev=1,pos='p2',issues=['ricezione','termine'],text='La parte non ha ricevuto la nota.'),
          dict(case='P',id='B',rev=1,pos='p8',issues=['ricezione'],text='La parte ha ricevuto la nota.'),
          dict(case='Q',id='C',rev=1,pos='p3',issues=['ricezione'],text='estraneo')]
    refs=select(rows,'P','ricezione')
    assert [r['id'] for r in refs]==['A','B']
    assert resolve(rows,'Q',refs[0])['error']=='AMBIGUOUS_OR_MISSING'
    assert resolve(rows,'P',refs[0])['issues']==['ricezione','termine']
    assert resolve(rows,'P',refs[0])['passage']!='La parte ha ricevuto la nota.'
    assert resolve(rows,'P',dict(refs[0],pos='p1'))['error']=='STALE'
    rows[0].update(rev=2,text='La parte non ha ricevuto la seconda nota.')
    assert resolve(rows,'P',refs[0])['error']=='STALE'
    assert resolve(rows,'P',refs[1])['passage']==rows[1]['text']
    # Le cinque famiglie simulano la forma dei risultati, senza connettori reali.
    for family in ('WordCraft','PdfCraft','Drive','ricerca','PEC'):
        data=[dict(rows[0],id=f'D{i}',pos=f'p{i}',source=family) for i in range(20)]
        brief=select(data,'P','termine')
        result=dict(count=len(brief),items=brief,next='resolve')
        def size(obj):
            return len(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode())
        assert all(resolve(data,'P',r)['passage']==rows[0]['text'] for r in brief)
        # Solo sottoinsieme tabellare TOON con scalari ASCII privi di caratteri riservati.
        toon='count: 20\nnext: resolve\nitems[20]{id,rev,pos,sha}:\n'+'\n'.join(
            '  '+','.join(map(str,r.values())) for r in brief)
        assert [line.strip().split(',') for line in toon.splitlines()[3:]]==[
            [r['id'],str(r['rev']),r['pos'],r['sha']] for r in brief]
        details=[size(resolve(data,'P',r)) for r in brief]
        print(family,size(data),size(result),size(result)+details[0],size(result)+sum(details),len(toon.encode()))
    # Un solo vincitore per revisione, anche dopo riapertura del database.
    barrier=Barrier(2)
    def write(value):
        conn=sqlite3.connect(path)
        barrier.wait()
        with conn:
            n=conn.execute('update draft set rev=rev+1,active=? where rev=0',(value,)).rowcount
        conn.close()
        return n
    with ThreadPoolExecutor(2) as pool:
        assert sorted(pool.map(write,['a','b']))==[0,1]
    for i in range(1,501):
        with db:
            assert db.execute('update draft set active=?,rev=rev+1 where rev=?',(str(i),i)).rowcount==1
            assert db.execute("update draft set active='tardivo' where rev=?",(i,)).rowcount==0
        if i in (100,200,500):
            db.close()
            db=sqlite3.connect(path)
            assert db.execute('select * from draft').fetchone()==(i+1,'Intatto',str(i))
            print('ripresa',i,'OK')
    db.close()

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Abilitare asserzioni')
    with tempfile.TemporaryDirectory() as d:
        run(Path(d)/'lab.db')
