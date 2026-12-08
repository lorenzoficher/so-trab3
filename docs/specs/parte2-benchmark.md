# Spec: Parte 2, benchmark de E/S

## Objetivo

Comparar o desempenho de ext4 e Btrfs com IOZone no mesmo pendrive, dentro do WSL2, seguindo o procedimento `bench/README.md` e a decisão `docs/adr/0002-benchmark-no-wsl2-usbipd.md`.

## Requisitos

O enunciado pede IOZone, pelo menos três testes e dois sistemas de arquivos. As opções abaixo foram definidas pela dupla e não devem ser apresentadas como exigências do enunciado.

| ID | Requisito do protocolo | Origem |
|---|---|---|
| R1 | Usar IOZone | Enunciado |
| R2 | Usar os testes `-i 0`, `-i 1` e `-i 2` | Decisão da dupla |
| R3 | Comparar ext4 e Btrfs | Decisão da dupla |
| R4 | Usar o mesmo pendrive, porta USB e máquina | Decisão da dupla |
| R5 | Usar WSL2 com repasse USB por usbipd-win | Decisão de execução compatível com o ambiente Windows |
| R6 | Usar `-I -e -R`; nesta coleta, arquivos de 64 e 128 MiB e registros de 1 e 2 MiB | ADR 0001 e adaptação justificada na ADR 0003 |
| R7 | Fazer três execuções por sistema e apresentar média e desvio padrão | Decisão da dupla |
| R8 | Preservar saídas brutas e metadados; gráficos e CSV são gerados pelo código do projeto | Decisão da dupla |

## Procedimento

Seguir `bench/README.md`: configurar WSL2, instalar dependências, clonar dentro do sistema de arquivos Linux, repassar o pendrive com usbipd, confirmar o dispositivo em `lsblk`, validar uma execução rápida ext4 e o parser, executar três medições ext4, depois formatar o mesmo dispositivo em Btrfs e repetir as três medições. Gerar os gráficos com `uv run python bench/plot_results.py`.

**Atenção:** `bench/prepare_device.sh` formata a partição indicada e apaga os dados. Confirmar o dispositivo e obter autorização da usuária imediatamente antes de cada formatação. Não executar contra disco interno.

## Resultado válido

- Os metadados de ext4 e Btrfs identificam o mesmo pendrive, kernel e parâmetros.
- Há três arquivos de saída bruta por sistema, sem edição manual.
- O parser reconhece os seis testes na saída rápida e nas saídas completas.
- No arquivo de 128 MiB, se o desvio padrão ultrapassar aproximadamente 15% da média, investigar a variação e repetir as três execuções do sistema afetado.
- `figures/` e `resumo.csv` são derivados dos dados brutos pelo script do projeto.

## Conteúdo do relatório

1. **Metodologia:** computador, versão do Windows, versão/kernel do WSL, identificação do pendrive e parâmetros com justificativa.
2. **Resultados:** gráficos e tabela baseada exclusivamente em `figures/resumo.csv`.
3. **Análise:** diferenças entre ext4 e Btrfs explicadas somente com fontes verificadas em `docs/fontes.md`.
4. **Limitações:** um único dispositivo e gargalos possíveis no pendrive/controlador e no barramento USB.

## Formato de entrega

O formato escolhido pela dupla em 03/12/2026 é um relatório separado de aproximadamente duas páginas no template SBC. A issue #1 está fechada no GitHub; o repositório registra que a dupla decidiu sem consultar o professor.

## Critérios de aceite

- [x] Teste rápido ext4 executado e seis testes reconhecidos pelo parser
- [x] `results/ext4/` e `results/btrfs/` com três execuções e metadados cada
- [x] Figuras e CSV gerados dos dados reais
- [x] Variação analisada conforme o limite aproximado de 15%
- [x] Relatório local com as quatro seções; números conferem com o CSV
- [x] Afirmações técnicas apoiadas em fontes marcadas como verificadas
