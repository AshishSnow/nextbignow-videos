import subprocess
ps=[subprocess.Popen(['python3','ferrari_cel.py','ffull','1.0',a,b],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for a,b in (('367','501'),('871','1003'))]
print([p.wait() for p in ps])
