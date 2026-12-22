#!/usr/bin/env python3
"""Emite evento real de mosca-varejeira para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("mosca-varejeira")
if __name__ == "__main__":
    print(emissor.emitir("quarentena origem suspeita .onion", ip="1.2.3.4"))
