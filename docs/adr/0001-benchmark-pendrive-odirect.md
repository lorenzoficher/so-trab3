# 0001 — Benchmark em pendrive único, com O_DIRECT e arquivos até 1 GB

## Status

Aceita (2026-12-01).

## Contexto

A Parte 2 compara ext4 × Btrfs com o IOZone. A máquina tem um único NVMe, com o sistema em ext4, e 15 GiB de RAM. Sem cuidado, as leituras medem o cache de página (RAM), não o disco, e os dois SAs acabam em dispositivos ou condições diferentes.

## Decisão

- Os dois SAs são testados **no mesmo pendrive USB, na mesma porta**: formata em ext4, mede; reformata em Btrfs, mede.
- IOZone com **`-I` (O_DIRECT)** e **`-e` (fsync incluído no tempo)**.
- Modo automático com arquivos de **64 MB a 1 GB** e registros de **64 KB a 16 MB**, **3 execuções** por SA.

## Alternativas consideradas

- **Imagem loop no NVMe**: sem hardware extra, mas o SA testado fica empilhado sobre o ext4 do sistema — mede a soma dos dois.
- **Nova partição no NVMe**: mais fiel, mas exige encolher a partição raiz, com risco de perda de dados.
- **Sem O_DIRECT, arquivos ≥ 2× RAM (~32 GB)**: também neutraliza o cache, mas multiplica o tempo num pendrive (dezenas de horas).
- **Arquivos até 4 GB**: com O_DIRECT o cache já não interfere; 4 GB só alongaria o teste.

## Consequências

- Os números refletem o pendrive e o barramento USB, não um SSD/HD — vale para **comparar** os SAs, não como vazão absoluta. Isso vai em "Limitações" no relatório.
- O_DIRECT não representa o uso cotidiano (que passa pelo cache).
- Mudar qualquer parâmetro depois exige refazer as 6 execuções (3–6 h).
