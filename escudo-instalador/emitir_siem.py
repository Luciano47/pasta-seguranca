#!/usr/bin/env python3
"""Emite evento real de escudo-instalador para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-instalador")
if __name__ == "__main__":
    print(emissor.emitir("bloqueio instalador fatura.pdf.exe", ip="1.2.3.4"))
