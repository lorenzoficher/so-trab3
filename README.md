# Trabalho 3 — Sistemas de Arquivos

Sistemas Operacionais, Universidade Federal do Pampa (UNIPAMPA).
Inaurrara Flores e Lorenzo Ficher.

O enunciado está em [`enunciado.txt`](enunciado.txt).

## Entregáveis

| Parte | Conteúdo | PDF | Fonte LaTeX |
|---|---|---|---|
| 1 | Texto sobre GFS e VMFS (modelo SBC, 4 páginas) | [`overleaf/main.pdf`](overleaf/main.pdf) | [`overleaf/main.tex`](overleaf/main.tex) |
| 1 | Apresentação (8 slides) | [`overleaf/slides.pdf`](overleaf/slides.pdf) | [`overleaf/slides.tex`](overleaf/slides.tex) |
| 2 | Relatório do benchmark ext4 × Btrfs com IOZone (2 páginas) | [`overleaf/relatorio.pdf`](overleaf/relatorio.pdf) | [`overleaf/relatorio.tex`](overleaf/relatorio.tex) |

As referências estão em [`overleaf/referencias.bib`](overleaf/referencias.bib) e em [`docs/fontes.md`](docs/fontes.md).

A autora confirmou a entrega dos três PDFs ao professor em 08/12/2026.

## Dados da Parte 2

- [`results/ext4/`](results/ext4) e [`results/btrfs/`](results/btrfs): saídas brutas das três execuções válidas do IOZone em cada sistema de arquivos e os metadados da coleta (dispositivo, kernel e parâmetros).
- [`figures/resumo.csv`](figures/resumo.csv): média e desvio padrão de cada teste, gerados das saídas brutas. A tabela do relatório vem deste arquivo.
- [`figures/`](figures): gráficos dos seis testes e o gráfico de resumo.
- [`docs/adr/`](docs/adr): decisões sobre o ambiente e os parâmetros do benchmark, incluindo a redução da matriz de testes (ADR 0003).

## Código

- [`bench/run_iozone.sh`](bench/run_iozone.sh): executa o IOZone três vezes em um sistema de arquivos montado.
- [`bench/iozone_report.py`](bench/iozone_report.py): lê a saída do IOZone.
- [`bench/plot_results.py`](bench/plot_results.py): gera `figures/resumo.csv` e os gráficos a partir de `results/`.
- [`bench/prepare_device.sh`](bench/prepare_device.sh): formata o pendrive. **Apaga todo o conteúdo da partição indicada.**

O procedimento completo está em [`bench/README.md`](bench/README.md). Os scripts Python usam [uv](https://docs.astral.sh/uv/):

```bash
uv run python bench/plot_results.py   # regenera CSV e gráficos a partir de results/
uv run --group dev pytest             # testes do leitor de saída do IOZone
```
