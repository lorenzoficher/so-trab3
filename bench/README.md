# Parte 2 — Benchmark de E/S (ext4 × Btrfs)

Mede, com o IOZone, a vazão de leitura e escrita de dois SAs convencionais
sobre **o mesmo pendrive**, formatado primeiro em ext4 e depois em Btrfs.

## Testes

| Opção IOZone | Teste | O que mede |
|---|---|---|
| `-i 0` | Escrita / Reescrita | gravação sequencial de um arquivo novo / existente |
| `-i 1` | Leitura / Releitura | leitura sequencial |
| `-i 2` | Leitura / Escrita aleatória | acesso a posições aleatórias do arquivo |

Parâmetros fixos:

- `-I` (O_DIRECT): ignora o cache de página. Sem ele, as leituras mediriam a
  RAM (15 GiB) e não o pendrive.
- `-e`: inclui o `fsync` no tempo, para os dois SAs pagarem pela durabilidade.
- Modo automático `-a` com arquivos de **64 MB a 1 GB** e registros de
  **64 KB a 16 MB**, repetido **3 vezes** por SA (o gráfico mostra média e
  desvio padrão).

Com O_DIRECT, arquivos maiores que 1 GB não mudam o resultado, só alongam o
teste. Num pendrive USB 3, cada execução leva da ordem de 30–60 min (de 3 a 6 h
no total). Para mudar a faixa, use as variáveis `MIN_FILE`, `MAX_FILE`,
`MIN_RECORD` e `MAX_RECORD`.

## Passo a passo

```bash
# 0. dependências (uma vez)
sudo apt install iozone3 btrfs-progs

# 1. descobrir a partição do pendrive (coluna TRAN = usb)
lsblk -o NAME,MODEL,SIZE,TRAN,MOUNTPOINTS

# 2. ext4: formatar, testar rápido, rodar de verdade
sudo bench/prepare_device.sh /dev/sdX1 ext4      # APAGA o pendrive
QUICK=1 bench/run_iozone.sh /mnt/iozone ext4 1   # teste de fumaça (~1 min)
uv run python -c 'import sys; sys.path.insert(0, "bench"); from iozone_report import parse_report; print(sorted(parse_report(open("results/smoke-ext4/run-1.txt").read())))'
#   ^ deve listar 6 testes; se der erro, o parser não entende a saída desta versão do IOZone
bench/run_iozone.sh /mnt/iozone ext4             # 3 execuções

# 3. Btrfs: mesmo pendrive, mesma porta USB
sudo umount /mnt/iozone
sudo bench/prepare_device.sh /dev/sdX1 btrfs
bench/run_iozone.sh /mnt/iozone btrfs

# 4. gráficos e tabela
uv run python bench/plot_results.py              # gera figures/*.png e figures/resumo.csv
```

Durante as execuções, não use o pendrive nem a máquina para tarefas pesadas, e
use sempre a **mesma porta USB**.

## Saídas

- `results/<sa>/run-N.txt`: relatório bruto do IOZone (KB/s);
  `results/<sa>/metadata.txt` guarda kernel, versão do IOZone, opções de
  montagem e modelo do pendrive, para a seção de metodologia.
- `figures/<teste>.png`: vazão × tamanho de registro (arquivo de 1 GB), ext4 e
  Btrfs sobrepostos.
- `figures/resumo.png`: barras por teste (arquivo de 1 GB, registro de 1 MB).
- `figures/resumo.csv`: todos os valores em MB/s, para tabelas no texto.

## Proteções dos scripts

- `prepare_device.sh` só aceita partição de disco **USB** que não contenha
  `/`, `/boot` ou `/home`, e pede para digitar o nome da partição antes de
  formatar.
- `run_iozone.sh` confere que o diretório é um ponto de montagem do SA
  informado (evita medir o NVMe do sistema por engano) e não sobrescreve
  resultados anteriores.

## Testes do parser

```bash
uv run --group dev pytest
```
