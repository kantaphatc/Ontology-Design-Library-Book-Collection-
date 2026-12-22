"""ทดสอบ CQ01–CQ11 และ diagnostics ด้วย OWL 2 RL reasoner (rdflib + owlrl) เทียบ Reasoning OFF / ON
รัน: python3 test/test_reasoning.py  (จากโฟลเดอร์หลักของชุดไฟล์)"""
import glob, csv, rdflib, owlrl
from rdflib import Graph
S = Graph(); S.parse('data/FPJ_G02_schema.ttl'); I = Graph(); I.parse('data/FPJ_G02_instances.ttl')
base = S + I; inf = Graph()
for t in base: inf.add(t)
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(inf)
short = lambda v: str(v).split('#')[-1]
def run(g, q):
    r = g.query(q)
    return r.askAnswer if r.type == 'ASK' else [tuple(short(v) for v in row) for row in r]
rows, out = [], [f'schema {len(S)} triples | instances {len(I)} triples | หลัง reasoning {len(inf)} triples', '']
for f in sorted(glob.glob('queries/CQ*.rq')) + sorted(glob.glob('diagnostics/0[2-4]*.rq')):
    q = open(f, encoding='utf8').read(); head = q.splitlines()[0].lstrip('# ').strip()
    off, on = run(base, q), run(inf, q)
    out += ['=' * 70, f'{f}  {head}', f'  OFF: {off}', f'  ON : {on}']
    rows.append([f.split('/')[-1], head, off if isinstance(off, bool) else len(off), on if isinstance(on, bool) else len(on),
                 '' if isinstance(on, bool) else '; '.join(' | '.join(r) for r in on)])
open('test/test_output.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n')
with open('test/CQ_expected_results.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['ไฟล์', 'คำถาม', 'แถว (Reasoning OFF)', 'แถว (Reasoning ON)', 'ผลเมื่อเปิด Reasoning']); w.writerows(rows)
for r in rows: print(f'{r[0]:24} OFF={str(r[2]):6} ON={str(r[3]):6} {r[4][:90]}')
