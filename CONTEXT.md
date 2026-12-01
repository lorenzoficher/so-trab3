# Trabalho 3 — Sistemas de Arquivos

Estudo de sistemas de arquivos fora do comum (Parte 1) e medição de desempenho de E/S de sistemas de arquivos convencionais (Parte 2).

## Language

**SA (Sistema de Arquivos)**:
Camada que organiza dados em arquivos e diretórios sobre um armazenamento.
_Avoid_: filesystem, FS (em texto corrido)

**SA não usual**:
SA que não é convencional; é o objeto da Parte 1. Engloba as categorias **SA de máquina virtual** e **SA distribuído/paralelo**.
_Avoid_: SA exótico, SA alternativo

**SA convencional**:
SA local de uso geral (NTFS, FAT, ReiserFS, EXT3, EXT4 e similares). Vetado na Parte 1; é o objeto da Parte 2.
_Avoid_: SA comum, SA padrão

**SA distribuído/paralelo**:
SA cujos dados e/ou metadados ficam espalhados em vários nós da rede e são acessados como um único espaço de nomes (ex.: GFS, Lustre, AFS). O NFS está vetado.

**SA de máquina virtual**:
SA projetado para hospedar ou servir discos e arquivos de máquinas virtuais.

**Benchmark de E/S**:
Medição, com o IOZone, de desempenho de leitura e escrita de dois **SA convencionais** sob os mesmos testes.

**Fonte verificada**:
Referência listada em `docs/fontes.md` que alguém da dupla abriu e conferiu; só ela pode ser citada.
_Avoid_: referência, bibliografia (quando o status importa)

## Relationships

- A Parte 1 cobre as categorias de **SA não usual**: um **SA distribuído/paralelo** (GFS) e um **SA de máquina virtual** (VMFS)
- A Parte 2 compara exatamente dois **SA convencionais**: ext4 × Btrfs, ambos sobre o mesmo dispositivo físico

## Flagged ambiguities

- "Objetivos" do enunciado lista categorias de **SA não usual**, não uma exigência de cobri-las todas. Resolvido pelo professor (2026-12-01): pode-se cobrir mais de uma categoria, mas não é obrigatório.
- "Distribuídos (ou paralelos)" é uma categoria só, conforme o texto do enunciado.
