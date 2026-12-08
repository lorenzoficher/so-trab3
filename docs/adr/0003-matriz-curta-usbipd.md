# 0003: Matriz curta no pendrive de 8 GB

## Status

Adotada e validada para a coleta de 08/12/2026. Substitui somente a faixa de tamanhos da ADR 0001 nesta coleta.

## Contexto

O CENTON DS Sport de 8 GB foi aceito pela dupla. O teste rápido ext4 terminou e o parser identificou seis testes. Duas tentativas com a matriz original foram interrompidas por perda da conexão USB/IP: uma durante escrita e outra durante leitura. O `dmesg` registrou reset/desconexão do dispositivo e, na segunda tentativa, `vhci_hcd: xmit failed -110`. As saídas incompletas foram preservadas fora dos diretórios válidos e não entram nos gráficos.

## Decisão

Usar os mesmos testes e opções `-I -e -R -i 0 -i 1 -i 2`, com arquivos de 64 e 128 MiB, registros de 1 e 2 MiB e três repetições por sistema. Executar no mesmo pendrive e porta USB, com a VPN desconectada durante a coleta:

```bash
MIN_FILE=64m MAX_FILE=128m MIN_RECORD=1m MAX_RECORD=2m bash bench/run_iozone.sh /mnt/iozone ext4
MIN_FILE=64m MAX_FILE=128m MIN_RECORD=1m MAX_RECORD=2m bash bench/run_iozone.sh /mnt/iozone btrfs
```

A primeira série ext4 terminou sem erro às 13:03, mas a validação posterior encontrou coeficientes de variação de 15,1% em leitura e 18,1% em releitura para 128 MiB e registro de 1 MiB. As três saídas foram preservadas sem edição em `results/smoke-ext4-variavel-20261208/` e a série foi repetida por inteiro. As séries finais estão em `results/ext4/` e `results/btrfs/`, com três saídas cada, seis testes por saída, quatro combinações por teste e valores positivos. Nenhuma célula do arquivo de 128 MiB ultrapassou 15% de variação. `figures/resumo.csv` e os sete gráficos foram gerados dessas séries.

## Limitações

O arquivo máximo de 128 MiB é menor que o plano inicial de 1 GiB. O protocolo ainda usa O_DIRECT para reduzir a influência do cache, mas os resultados descrevem somente este tamanho de arquivo, esta máquina, este pendrive e o caminho USB/IP do WSL2. Não extrapolar para arquivos maiores, discos internos ou outros sistemas.
