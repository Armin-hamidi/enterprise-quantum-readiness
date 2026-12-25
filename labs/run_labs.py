"""Local-only OpenSSL >=3.5 lab; ephemeral keys, no secret material in results."""
import argparse, csv, json, math, os, platform, shutil, socket, statistics, subprocess, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SSL=shutil.which('openssl')

def cmd(*args, cwd, expected=0, input_data=None):
    p=subprocess.run([SSL,*args],cwd=cwd,input=input_data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=20)
    if p.returncode!=expected: raise RuntimeError(f'{args[0]} returned {p.returncode}: {p.stderr.decode(errors="replace")[:600]}')
    return p

def measure(samples,alg,op,fn,n):
    fn() # warmup
    for i in range(n):
        t=time.perf_counter_ns(); fn(); elapsed=(time.perf_counter_ns()-t)/1e6
        samples.append([alg,op,i+1,round(elapsed,6)])

def kem(d,samples,sizes,n):
    for alg in ('ML-KEM-512','ML-KEM-768','ML-KEM-1024'):
        def key(): cmd('genpkey','-algorithm',alg,'-out','private.pem',cwd=d)
        measure(samples,alg,'keygen',key,n)
        cmd('pkey','-in','private.pem','-pubout','-out','public.pem',cwd=d)
        cmd('pkey','-in','private.pem','-pubout','-outform','DER','-out','public.der',cwd=d)
        def enc(): cmd('pkeyutl','-encap','-inkey','public.pem','-pubin','-out','cipher.bin','-secret','secret1.bin',cwd=d)
        def dec(): cmd('pkeyutl','-decap','-inkey','private.pem','-in','cipher.bin','-secret','secret2.bin',cwd=d)
        measure(samples,alg,'encap',enc,n); measure(samples,alg,'decap',dec,n)
        a=(d/'secret1.bin').read_bytes(); b=(d/'secret2.bin').read_bytes()
        if a!=b or len(a)!=32: raise RuntimeError('KEM mismatch')
        sizes.append([alg,(d/'public.der').stat().st_size,(d/'cipher.bin').stat().st_size,'KEM ciphertext',len(a),'agreement pass'])

def sig(d,samples,sizes,n):
    (d/'msg.txt').write_bytes(b'Synthetic payment record: transaction=TEST-001; amount=100')
    (d/'changed.txt').write_bytes(b'Synthetic payment record: transaction=TEST-001; amount=101')
    for alg in ('RSA-3072','ML-DSA-44','ML-DSA-65','SLH-DSA-SHA2-128s'):
        rsa=alg=='RSA-3072'
        def key(): cmd('genpkey','-algorithm','RSA' if rsa else alg,*(['-pkeyopt','rsa_keygen_bits:3072'] if rsa else []),'-out','private.pem',cwd=d)
        measure(samples,alg,'keygen',key,min(n,5) if rsa else n)
        cmd('pkey','-in','private.pem','-pubout','-out','public.pem',cwd=d)
        cmd('pkey','-in','private.pem','-pubout','-outform','DER','-out','public.der',cwd=d)
        extra=['-rawin','-digest','sha256','-pkeyopt','rsa_padding_mode:pss','-pkeyopt','rsa_pss_saltlen:digest'] if rsa else []
        def sign(): cmd('pkeyutl','-sign','-inkey','private.pem','-in','msg.txt','-out','sig.bin',*extra,cwd=d)
        def verify(): cmd('pkeyutl','-verify','-pubin','-inkey','public.pem','-in','msg.txt','-sigfile','sig.bin',*extra,cwd=d)
        measure(samples,alg,'sign',sign,n); measure(samples,alg,'verify',verify,n)
        cmd('pkeyutl','-verify','-pubin','-inkey','public.pem','-in','changed.txt','-sigfile','sig.bin',*extra,cwd=d,expected=1)
        sizes.append([alg,(d/'public.der').stat().st_size,(d/'sig.bin').stat().st_size,'signature','','valid and tamper rejection pass'])

def tls(d):
    cmd('req','-x509','-newkey','rsa:2048','-nodes','-keyout','tls.key','-out','tls.pem','-days','1','-subj','/CN=localhost','-addext','subjectAltName=DNS:localhost','-addext','basicConstraints=critical,CA:TRUE',cwd=d)
    rows=[]
    for group in ('X25519','X25519MLKEM768'):
        with socket.socket() as s:
            s.bind(('127.0.0.1',0)); port=s.getsockname()[1]
        server=subprocess.Popen([SSL,'s_server','-accept',f'127.0.0.1:{port}','-cert','tls.pem','-key','tls.key','-tls1_3','-groups',group,'-www','-quiet'],cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            # Local readiness probe, no remote connections.
            for _ in range(50):
                try:
                    with socket.create_connection(('127.0.0.1',port),timeout=.1): pass
                    break
                except OSError: time.sleep(.05)
            else: raise RuntimeError('Local TLS server not ready')
            p=cmd('s_client','-connect',f'127.0.0.1:{port}','-servername','localhost','-verify_hostname','localhost','-verify_return_error','-CAfile','tls.pem','-tls1_3','-groups',group,'-brief',cwd=d,input_data=b'')
            evidence=p.stderr.decode(errors='replace')+p.stdout.decode(errors='replace')
            group_lines=[line for line in evidence.splitlines() if ('group' in line.lower() or 'temp key' in line.lower()) and group.lower() in line.lower()]
            if not group_lines or 'Verification: OK' not in evidence or 'TLSv1.3' not in evidence: raise RuntimeError('TLS evidence missing: '+evidence[:500])
            rows.append([group,'TLSv1.3','RSA certificate','PASS',group_lines[0]])
        finally:
            server.terminate()
            try: server.wait(timeout=3)
            except subprocess.TimeoutExpired: server.kill(); server.wait()
    return rows

def write_csv(path,headers,rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(headers);w.writerows(rows)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--iterations',type=int,default=20); p.add_argument('--output',type=Path,default=ROOT/'results'/'lab-local'); a=p.parse_args()
    if not 3<=a.iterations<=200: p.error('iterations must be 3–200')
    if not SSL: raise SystemExit('Install OpenSSL 3.5+ first')
    version=subprocess.check_output([SSL,'version'],text=True).strip()
    import re
    match=re.search(r'OpenSSL (\d+)\.(\d+)',version)
    if not match or tuple(map(int,match.groups()))<(3,5): raise SystemExit('OpenSSL 3.5+ required; found '+version)
    samples=[];sizes=[]; a.output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='eqr-lab-') as temp:
        d=Path(temp); kem(d,samples,sizes,a.iterations); sig(d,samples,sizes,a.iterations); tlsrows=tls(d)
    write_csv(a.output/'timings.csv',['algorithm','operation','iteration','milliseconds'],samples)
    write_csv(a.output/'artifact-sizes.csv',['algorithm','public_key_der_bytes','output_bytes','output_type','shared_secret_bytes','functional_check'],sizes)
    write_csv(a.output/'tls.csv',['group','protocol','authentication','result','negotiated_evidence'],tlsrows)
    summary=[]
    for alg,op in sorted({(x[0],x[1]) for x in samples}):
        vals=sorted(x[3] for x in samples if x[:2]==[alg,op]);summary.append([alg,op,len(vals),round(statistics.median(vals),4),round(vals[math.ceil(.95*len(vals))-1],4)])
    write_csv(a.output/'timing-summary.csv',['algorithm','operation','n','median_ms','p95_ms'],summary)
    (a.output/'environment.json').write_text(json.dumps({'openssl':version,'python':platform.python_version(),'os':platform.system(),'architecture':platform.machine(),'iterations':a.iterations,'measurement':'process wall time including startup, file I/O and key parsing; one warmup per operation; RSA keygen max 5 samples','clock_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())},indent=2)+'\n')
    print('PASS: KEM, signatures, tamper rejection and local TLS; wrote',a.output)
if __name__=='__main__': main()
