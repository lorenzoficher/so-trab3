# 0002 — Benchmark roda no WSL2, com o pendrive repassado pelo usbipd-win

## Status

Aceita em 04/12/2026. A coleta de 08/12/2026 também adotou o pendrive de 8 GB e a matriz curta descrita na ADR 0003.

## Contexto

A ADR 0001 supõe Linux nativo. Quem tem o pendrive e roda o benchmark (#3–#6) é a @Inaurrara, que usa Windows. O ext4 e o Btrfs são SAs do Linux: o Windows não monta ext4, e o Btrfs só por um driver de terceiros (WinBtrfs), que não é o código do kernel Linux. Os scripts de `bench/` são bash e usam `lsblk`, `mkfs`, `mount` e `findmnt`.

## Decisão

- O benchmark roda no **WSL2 (Ubuntu)** da máquina da @Inaurrara.
- O pendrive é entregue ao kernel do WSL2 pelo **usbipd-win** (`usbipd attach --wsl`). Dentro do WSL ele aparece como disco USB (`/dev/sdX`, TRAN = `usb`), e os scripts de `bench/` rodam sem alteração.
- Permanecem o mesmo pendrive, a mesma porta USB, O_DIRECT (`-I`), a sincronização no tempo (`-e`) e três execuções por sistema. A faixa de tamanhos foi reduzida conforme a ADR 0003 após desconexões USB/IP.
- O ext4 e o Btrfs rodam **os dois** no WSL2, no mesmo BUSID, sem trocar de máquina entre um e outro.
- A dupla aceitou usar o CENTON DS Sport de 8 GB em 08/12/2026, embora a issue #3 mencionasse inicialmente 16 GB.

## Alternativas consideradas

- **@lorenzoficher roda na máquina dele (Linux nativo)**: mais fiel à 0001, mas exige levar o pendrive até ele e refazer a divisão de tarefas.
- **Ubuntu live a partir de um segundo pendrive**: Linux nativo, mas precisa de outro pendrive e de cuidado para não perder os resultados ao desligar.
- **`wsl --mount`**: monta discos físicos no WSL2, mas não aceita pendrive/USB.
- **WinBtrfs + NTFS ou exFAT no lugar do ext4**: rodaria no Windows nativo, mas troca os SAs (R3 da spec) e invalida o rascunho do relatório da Parte 2.
- **Máquina virtual (VirtualBox) com passagem de USB**: mesmo tipo de camada virtual do usbipd, com mais configuração.

## Consequências

- O caminho até o pendrive inclui USB/IP entre o Windows e o WSL2. Como ambos os sistemas passaram pelo mesmo caminho, os resultados permitem comparar estas duas configurações medidas, sem representar o desempenho de Linux nativo.
- Os metadados registram o kernel do WSL2, o dispositivo e os parâmetros efetivos. A Metodologia descreve esse ambiente.
- Se o Windows suspender ou o WSL reiniciar no meio de uma execução, o pendrive desconecta e a execução se perde: suspensão desligada durante o benchmark.
- O kernel reconheceu o pendrive e montou Btrfs; as três execuções válidas de cada sistema estão em `results/`.
