import subprocess, datetime, os, sys
os.makedirs('logs', exist_ok=True)
with open('logs/test_run.log', 'w', encoding='utf-8') as f:
    f.write('Test run at ' + datetime.datetime.utcnow().isoformat() + "Z\n")
    p = subprocess.run([sys.executable, '-m', 'pytest', '-q'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.decode('utf-8')
    f.write(out)
    if p.returncode == 0:
        f.write('TEST PASSED\n')
        sys.exit(0)
    else:
        f.write('TEST FAILED\n')
        sys.exit(p.returncode)
