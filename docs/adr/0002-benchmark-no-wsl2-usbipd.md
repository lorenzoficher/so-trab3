# 0002 — Benchmark roda no WSL2, com o pendrive repassado pelo usbipd-win

## Status

Aceita (2026-12-04). Complementa a 0001: muda **onde** o benchmark roda, não **o que** ele mede.

## Contexto

A ADR 0001 supõe Linux nativo. Quem tem o pendrive e roda o benchmark (#3–#6) é a @Inaurrara, que usa Windows. O ext4 e o Btrfs são SAs do Linux: o Windows não monta ext4, e o Btrfs só por um driver de terceiros (WinBtrfs), que não é o código do kernel Linux. Os scripts de `bench/` são bash e usam `lsblk`, `mkfs`, `mount` e `findmnt`.

## Decisão

- O benchmark roda no **WSL2 (Ubuntu)** da máquina da @Inaurrara.
- O pendrive é entregue ao kernel do WSL2 pelo **usbipd-win** (`usbipd attach --wsl`). Dentro do WSL ele aparece como disco USB (`/dev/sdX`, TRAN = `usb`), e os scripts de `bench/` rodam sem alteração.
- Todo o resto da 0001 vale: mesmo pendrive, mesma porta USB, O_DIRECT (`-I`), fsync no tempo (`-e`), arquivos de 64 MB a 1 GB, registros de 64 KB a 16 MB, 3 execuções por SA.
- O ext4 e o Btrfs rodam **os dois** no WSL2, no mesmo BUSID, sem trocar de máquina entre um e outro.

## Alternativas consideradas

- **@lorenzoficher roda na máquina dele (Linux nativo)**: mais fiel à 0001, mas exige levar o pendrive até ele e refazer a divisão de tarefas.
- **Ubuntu live a partir de um segundo pendrive**: Linux nativo, mas precisa de outro pendrive e de cuidado para não perder os resultados ao desligar.
- **`wsl --mount`**: monta discos físicos no WSL2, mas não aceita pendrive/USB.
- **WinBtrfs + NTFS ou exFAT no lugar do ext4**: rodaria no Windows nativo, mas troca os SAs (R3 da spec) e invalida o rascunho do relatório da Parte 2.
- **Máquina virtual (VirtualBox) com passagem de USB**: mesmo tipo de camada virtual do usbipd, com mais configuração.

## Consequências

- O caminho até o pendrive ganha uma camada: USB/IP entre o Windows e a VM do WSL2. A vazão absoluta pode ficar abaixo da de um Linux nativo. Como os dois SAs passam pela mesma camada, a **comparação** continua válida — e isso vai em "Limitações" no relatório (com fonte, ou `[FONTE?]`).
- O `metadata.txt` vai registrar o kernel do WSL2 (algo como `*-microsoft-standard-WSL2`) e o hardware da @Inaurrara. A seção de Metodologia descreve esse ambiente, não o da 0001.
- Se o Windows suspender ou o WSL reiniciar no meio de uma execução, o pendrive desconecta e a execução se perde: suspensão desligada durante o benchmark.
- Se o kernel do WSL2 não reconhecer o pendrive como disco ou não montar Btrfs (checagens no início de #3), esta decisão cai e volta-se às alternativas acima.
