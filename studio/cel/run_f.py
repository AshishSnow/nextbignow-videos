import subprocess
ps=[subprocess.Popen(['python3','ferrari_cel.py','ffull','1.0',a,b],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for a,b in (('1','501'),('503','1003'))]
print([p.wait() for p in ps])
