import csv, json, subprocess, sys, struct
from pathlib import Path
root = Path('/home/shinaoka/work/p287.1')
probes = {
    'default': root/'probe/target-default/release/pfaffian-colmat-probe',
    'x86-v4': root/'probe/target-x86v4/release/pfaffian-colmat-probe',
}
fortran = root/'fortran-runner'
sizes = [2,64,128,256,512,1024]
dtypes = ['f64','c64']
widths = [0,1,4,8,32]
def run(cmd):
    out = subprocess.check_output(cmd, text=True).strip()
    return json.loads(out)
rows=[]
refs={}
for n in sizes:
    for dtype in dtypes:
        m = root/f'matrices/n{n}-{dtype}.bin'
        f = run(['taskset','-c','4',str(fortran),str(m),str(n),dtype,'1','--smoke'])
        refs[(n,dtype)] = (f['pf_re'], f['pf_im'])
        rows.append(dict(build='pfapack-fortran', n=n, dtype=dtype, threads=1, pf_re=f['pf_re'], pf_im=f['pf_im'],
                         runtime_lane='', f64_lanes='', c64_lanes='', match_fortran=True, max_abs_diff=0.0))
for build, exe in probes.items():
    for n in sizes:
        for dtype in dtypes:
            m = root/f'matrices/n{n}-{dtype}.bin'
            ref = refs[(n,dtype)]
            for w in widths:
                cpus = '4' if w in (0,1) else '4-11'
                r = run(['taskset','-c',cpus,str(exe),str(m),str(n),dtype,str(w),'--smoke'])
                diff = max(abs(r['pf_re']-ref[0]), abs(r['pf_im']-ref[1]))
                scale = max(abs(r['pf_re']), abs(r['pf_im']), abs(ref[0]), abs(ref[1]), 1e-300)
                ok = diff <= 5e-10*scale
                rows.append(dict(build=build, n=n, dtype=dtype, threads=w, pf_re=r['pf_re'], pf_im=r['pf_im'],
                                 runtime_lane=r['runtime_lane'], f64_lanes=r['f64_lanes'], c64_lanes=r['c64_lanes'],
                                 match_fortran=ok, max_abs_diff=diff))
                if not ok:
                    print('MISMATCH', build, n, dtype, w, r, ref, file=sys.stderr)
with (root/'results/smoke-correctness.csv').open('w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('rows', len(rows), 'all_match', all(r['match_fortran'] for r in rows))
