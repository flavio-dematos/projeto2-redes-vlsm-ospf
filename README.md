# Projeto 2 – Endereçamento IPv4 com VLSM e Roteamento OSPFv2

**CIC0124 – Redes de Computadores · Universidade de Brasília · Profa. Priscila Solís**
**Autor:** Flávio dos Santos Barros de Matos (252033452)

Projeto, implementação e avaliação, no Cisco Packet Tracer, de uma rede corporativa com uma sede e duas unidades remotas. O bloco `10.20.0.0/22` foi dividido com VLSM, e três roteadores em triângulo executam OSPFv2 na área 0, com testes de falha e recuperação de enlace.

- 📄 **Relatório (IEEE):** [`Projeto2_FlavioMatos_252033452.pdf`](Projeto2_FlavioMatos_252033452.pdf)
- 🎬 **Vídeo de apresentação:** https://youtu.be/nxWcrv_zhtk

## Conteúdo do repositório

| Arquivo / pasta | Descrição |
|---|---|
| `Projeto2_FlavioMatos_252033452.pdf` | Relatório final, no formato IEEEtran |
| `projeto2.pkt` | Topologia completa no Cisco Packet Tracer 9.0.1 |
| `configs/` | Configurações de R1, R2, R3, dos switches e dos hosts |
| `relatorio/` | Código-fonte LaTeX do relatório e capturas dos testes |
| `verificar_enderecamento.py` | Script que verifica o plano de endereçamento (capacidade, sobreposição e aproveitamento) |

## Plano de endereçamento (resumo)

| Sub-rede | CIDR | Gateway |
|---|---|---|
| Administração (Sede) | 10.20.0.0/25 | 10.20.0.1 |
| Laboratórios (Sede) | 10.20.1.0/26 | 10.20.1.1 |
| Servidores (Sede) | 10.20.1.128/27 | 10.20.1.129 |
| Desenvolvimento (Unidade 1) | 10.20.2.0/26 | 10.20.2.1 |
| Suporte técnico (Unidade 1) | 10.20.2.128/27 | 10.20.2.129 |
| Operações (Unidade 2) | 10.20.3.0/26 | 10.20.3.1 |
| Enlaces R1–R2 / R1–R3 / R2–R3 | 10.20.3.128/30, .132/30, .136/30 | – |

O bloco vizinho de cada sub-rede ficou reservado, para que qualquer departamento possa dobrar de tamanho sem renumeração.

## Como reproduzir

1. Abra `projeto2.pkt` no Cisco Packet Tracer 9.x e espere as portas ficarem verdes.
2. No R1: `enable` e depois `show ip ospf neighbor` e `show ip route ospf`.
3. Para verificar o plano de endereçamento: `python verificar_enderecamento.py`.
4. Para compilar o relatório: `pdflatex relatorio.tex` (duas vezes), dentro da pasta `relatorio/`.
