# Benchmark de E/S da Parte 2

Este procedimento segue a decisão registrada em `docs/adr/0002-benchmark-no-wsl2-usbipd.md`: comparar ext4 e Btrfs no mesmo pendrive, dentro do WSL2, com IOZone e O_DIRECT.

Para a coleta no CENTON DS Sport de 8 GB em 08/12/2026, usar a matriz curta da ADR 0003. Duas tentativas com a faixa original perderam a conexão USB/IP. A matriz curta usa arquivos de 64 e 128 MiB e registros de 1 e 2 MiB, mantendo os testes e três repetições por sistema.

O dispositivo usado foi um CENTON DS Sport de 8 GB (8.021.606.400 bytes), identificado inicialmente no Windows como disco 1, unidade D: FAT32 e BUSID 2-5 em 08/12/2026. A dupla aceitou usar 8 GB. A usuária autorizou explicitamente em 08/12/2026 apagar todo o conteúdo deste pendrive para o trabalho. A coleta válida usou arquivos de até 128 MiB; o script exige espaço livre superior a 2 GiB antes de medir. Confirmar novamente modelo, capacidade, BUSID e partição no momento da conexão, pois esses identificadores podem mudar. A autorização vale para este CENTON, não para qualquer outro disco que eventualmente receba a letra D: ou o BUSID 2-5.

## Antes de conectar o pendrive

1. No Windows, conferir `wsl --list --verbose`. É necessária uma distribuição Ubuntu com versão 2.
2. Em PowerShell como administrador, se ainda não instalado: `wsl --install -d Ubuntu`; após qualquer pedido de reinicialização, concluir a instalação e abrir o Ubuntu para criar o usuário Linux.
3. Atualizar o WSL com `wsl --update` e instalar o usbipd-win conforme a documentação oficial listada em `docs/fontes.md`.
4. No Ubuntu, instalar dependências: `sudo apt update && sudo apt install iozone3 btrfs-progs git` e instalar `uv` conforme a documentação oficial do projeto. Confirmar `grep btrfs /proc/filesystems`.
5. Clonar o repositório para o diretório Linux do usuário, por exemplo `~/so-trab3`, e não para `/mnt/c`.

Se os comandos do Windows retornarem acesso negado, não prossiga com o pendrive. Resolver primeiro as permissões/instalação do WSL e repetir as verificações.

## Identificar e repassar o pendrive

1. Conectar o pendrive e executar `usbipd list` no PowerShell. Anotar BUSID, fabricante/modelo e capacidade. Não deduzir o dispositivo apenas pela letra de unidade.
2. Abrir o Ubuntu e, no PowerShell como administrador, executar `usbipd bind --busid <BUSID>` (uma vez) e `usbipd attach --wsl --busid <BUSID> --auto-attach`.
3. No Ubuntu, conferir `lsblk -o NAME,MODEL,SIZE,TRAN,FSTYPE,MOUNTPOINTS`. O disco escolhido precisa aparecer com transporte `usb`, modelo e capacidade correspondentes ao pendrive identificado no Windows.
4. Antes de qualquer formatação, confirmar a partição e seus dados com a usuária. `bench/prepare_device.sh` apaga tudo na partição selecionada e pede confirmação interativa. Nunca executar em disco interno.

## Teste rápido ext4

Depois que a usuária confirmar qual partição pode ser apagada, e somente então:

```bash
sudo bench/prepare_device.sh /dev/sdX1 ext4
QUICK=1 bench/run_iozone.sh /mnt/iozone ext4 1
```

O teste rápido escreve um arquivo de 64 MiB no dispositivo. O script exige que o ponto de montagem seja ext4 e verifica espaço antes de iniciar.

Confira os seis testes na saída:

```bash
uv run python -c 'import sys; from pathlib import Path; sys.path.insert(0, "bench"); from iozone_report import parse_report; p=Path("results/smoke-ext4/run-1.txt"); r=parse_report(p.read_text()); print(sorted(r)); assert len(r) == 6'
```

Se falhar, preservar a saída bruta e corrigir o parser antes das medições longas.

## Medições completas

Com fumaça e parser aprovados:

```bash
MIN_FILE=64m MAX_FILE=128m MIN_RECORD=1m MAX_RECORD=2m bash bench/run_iozone.sh /mnt/iozone ext4
sudo umount /mnt/iozone
sudo bench/prepare_device.sh /dev/sdX1 btrfs
MIN_FILE=64m MAX_FILE=128m MIN_RECORD=1m MAX_RECORD=2m bash bench/run_iozone.sh /mnt/iozone btrfs
uv run python bench/plot_results.py
```

O script faz três execuções por sistema. Os parâmetros são `-I -e -R -i 0 -i 1 -i 2`. Sem as variáveis de ambiente, o script usa a faixa original de 64 MiB a 1 GiB e registros de 64 KiB a 16 MiB. Nesta coleta, os comandos acima selecionam a matriz curta. O teste rápido usa arquivo de 64 MiB e registro de 1 MiB. Não altere os parâmetros entre ext4 e Btrfs.

As medições podem levar horas. Notebook na tomada, suspensão desligada, mesma porta USB e sem uso pesado do computador ou pendrive. Não feche a janela do Ubuntu durante os testes.

## Verificação e arquivos produzidos

- `results/smoke-ext4/`: uma execução curta para validar ferramenta e parser; não usar nos gráficos.
- `results/ext4/` e `results/btrfs/`: três saídas brutas `run-N.txt` e `metadata.txt` por sistema.
- `figures/`: gráficos e `resumo.csv` gerados pelo script.
- Conferir que os metadados indicam o mesmo dispositivo, kernel e parâmetros.
- Para arquivo de 128 MiB, se o desvio padrão ultrapassar aproximadamente 15% da média, investigar e repetir todas as três execuções daquele sistema.
- Nunca editar, apagar ou completar manualmente arquivos em `results/`. Fazer commit e push dos dados e figuras após conferência.

Ao terminar, desmontar o sistema de arquivos no Ubuntu e devolver o dispositivo com `usbipd detach --busid <BUSID>` no PowerShell. O Windows não lê ext4/Btrfs; se oferecer formatar, cancelar enquanto os dados não estiverem guardados no repositório.
