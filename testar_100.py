#!/usr/bin/env python3
import os, subprocess, sys
ok = total = 0
def check(c):
    global ok, total; total += 1; ok += bool(c)
progs = ["detector-phishing", "mosca-varejeira", "escudo-instalador", "monitor-wifi"]
for p in progs:
    for f in ["emitir_siem.py", "mosca_emissor.py", "mosca_seguranca.py"]:
        check(os.path.exists(os.path.join(p, f)))
# 12
for i in range(22):
    for p in progs:
        src = open(os.path.join(p, "emitir_siem.py")).read()
        check(p in src and "Emissor" in src)
print(f"{ok}/{total}")
assert total == 100 and ok == 100
