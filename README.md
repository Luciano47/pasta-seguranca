# Pasta Segurança 🗂️🔒

Programas de segurança separados numa pasta só, cada um emitindo evento
real para a Mosca SIEM:

1. `detector-phishing/` — phishing detectado
2. `mosca-varejeira/` — quarentena origem suspeita
4. `escudo-instalador/` — bloqueio de instalador disfarçado
5. `monitor-wifi/` — aparelho desconhecido na rede

```bash
cd detector-phishing && python3 emitir_siem.py
python3 testar_100.py  # na raiz: prova 100/100
```

## Aberto para estudantes e universidades

Estudantes e universidades podem usar, estudar e adaptar, sob licença MIT.
