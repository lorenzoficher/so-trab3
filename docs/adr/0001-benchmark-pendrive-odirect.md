# 0001: Benchmark em pendrive único, com O_DIRECT e arquivos até 1 GiB

## Status

Aceita em 01/12/2026 para comparação Linux de ext4 e Btrfs. A ADR 0002 registra o uso do WSL2 e usbipd-win nesta máquina Windows.

## Contexto

A Parte 2 compara dois sistemas de arquivos convencionais com IOZone. Para manter a comparação controlada, foi escolhido usar o mesmo dispositivo físico nos dois sistemas. A opção `-I` solicita O_DIRECT no IOZone e `-e` inclui sincronização nos tempos, conforme a documentação em `docs/fontes.md`.

## Decisão

- Testar ext4 e Btrfs no mesmo pendrive USB e na mesma porta.
- Usar IOZone com `-I -e -R -i 0 -i 1 -i 2`.
- Usar arquivos de 64 MiB a 1 GiB e registros de 64 KiB a 16 MiB, com três execuções por sistema.
- Guardar saídas brutas e metadados para reproduzir a análise.
- No computador Windows da equipe, usar WSL2 com usbipd-win para repassar o dispositivo USB ao kernel Linux. Procedimento operacional na ADR 0002.

## Alternativas consideradas

- Imagem loop no disco interno: o sistema de arquivos testado ficaria sobre outro sistema de arquivos, introduzindo uma camada adicional.
- Particionar o disco interno: alteraria o armazenamento do sistema e aumentaria o risco operacional.
- Arquivos muito maiores sem O_DIRECT: aumentariam a duração das medições.

## Consequências

- Os resultados descrevem o pendrive e o barramento usados; não são números universais de desempenho dos sistemas de arquivos.
- O protocolo depende de repasse USB para WSL2 e de confirmar cuidadosamente a identidade do dispositivo.
- A preparação da partição apaga os dados. Confirmar a unidade imediatamente antes da formatação.
