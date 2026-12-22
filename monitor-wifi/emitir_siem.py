#!/usr/bin/env python3
"""Emite evento real de monitor-wifi para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("monitor-wifi")
if __name__ == "__main__":
    print(emissor.emitir("aparelho desconhecido na rede", ip="1.2.3.4"))
