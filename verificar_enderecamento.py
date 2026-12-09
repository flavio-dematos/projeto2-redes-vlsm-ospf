"""Verifica o plano de enderecamento VLSM do Projeto 2 (bloco 10.20.0.0/22).

Checa: capacidade de cada sub-rede, pertinencia ao bloco, ausencia de
sobreposicao (incluindo blocos reservados) e calcula o aproveitamento.
Uso: python verificar_enderecamento.py
"""
import ipaddress as ip
from itertools import combinations

BLOCO = ip.ip_network("10.20.0.0/22")

# nome, rede, hosts exigidos (+1 gateway +1 infraestrutura)
SUBREDES = [
    ("Administracao", "10.20.0.0/25", 100),
    ("Laboratorios", "10.20.1.0/26", 60),
    ("Servidores", "10.20.1.128/27", 20),
    ("Desenvolvimento", "10.20.2.0/26", 50),
    ("Suporte", "10.20.2.128/27", 25),
    ("Operacoes", "10.20.3.0/26", 40),
    ("Enlace R1-R2", "10.20.3.128/30", 0),
    ("Enlace R1-R3", "10.20.3.132/30", 0),
    ("Enlace R2-R3", "10.20.3.136/30", 0),
]
RESERVAS = [
    ("Expansao Administracao", "10.20.0.128/25"),
    ("Expansao Laboratorios", "10.20.1.64/26"),
    ("Expansao Servidores", "10.20.1.160/27"),
    ("Novos deptos Sede", "10.20.1.192/26"),
    ("Expansao Desenvolvimento", "10.20.2.64/26"),
    ("Expansao Suporte", "10.20.2.160/27"),
    ("Novos deptos Unidade 1", "10.20.2.192/26"),
    ("Expansao Operacoes", "10.20.3.64/26"),
    ("Novos enlaces P2P", "10.20.3.140/30"),
    ("Novos enlaces P2P", "10.20.3.144/28"),
    ("Livre (gerencia/loopbacks/futuro)", "10.20.3.160/27"),
    ("Livre (nova unidade)", "10.20.3.192/26"),
]

todas = []
print(f"{'Sub-rede':<17}{'CIDR':<17}{'Mascara':<17}{'1o util':<14}"
      f"{'Ultimo util':<14}{'Broadcast':<14}{'Uteis':>6}{'Exig.':>6}{'Sobra':>6}")
for nome, cidr, hosts in SUBREDES:
    n = ip.ip_network(cidr)
    assert n.subnet_of(BLOCO), nome
    uteis = n.num_addresses - 2
    exig = hosts + 2 if hosts else 2  # hosts + gateway + infra (enlace: 2 roteadores)
    assert uteis >= exig, f"{nome}: capacidade insuficiente"
    h = list(n.hosts())
    print(f"{nome:<17}{cidr:<17}{str(n.netmask):<17}{str(h[0]):<14}"
          f"{str(h[-1]):<14}{str(n.broadcast_address):<14}{uteis:>6}{exig:>6}{uteis-exig:>6}")
    todas.append((nome, n))
for nome, cidr in RESERVAS:
    n = ip.ip_network(cidr)
    assert n.subnet_of(BLOCO), nome
    todas.append((nome, n))

for (a, na), (b, nb) in combinations(todas, 2):
    assert not na.overlaps(nb), f"SOBREPOSICAO: {a} {na} x {b} {nb}"
print("\nOK: nenhuma sobreposicao entre", len(todas), "blocos (alocados + reservados).")

total = sum(n.num_addresses for _, n in todas)
assert total == BLOCO.num_addresses, f"cobertura {total} != {BLOCO.num_addresses}"
print(f"OK: alocados + reservados cobrem exatamente o bloco /22 ({total} enderecos).")

alocado = sum(ip.ip_network(c).num_addresses for _, c, _ in SUBREDES)
exigido = sum(h for *_, h in SUBREDES) + 6 + 6  # hosts + 6 gateways + 6 IPs de enlace
print(f"Enderecos alocados: {alocado} de {BLOCO.num_addresses} ({alocado/BLOCO.num_addresses:.1%})")
print(f"Enderecos efetivamente exigidos: {exigido} -> eficiencia nas sub-redes alocadas: {exigido/alocado:.1%}")
mascara_unica = 9 * 128  # se todas usassem /25 (exigido pela maior LAN)
print(f"Com mascara unica /25 para as 9 sub-redes seriam necessarios {mascara_unica} enderecos (> 1024: nao cabe).")
