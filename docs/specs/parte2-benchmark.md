# Spec — Parte 2: Benchmark de E/S (ext4 × Btrfs)

## Objetivo

Avaliar, com o IOZone, a performance de E/S de dois **SA convencionais** — ext4 e Btrfs — sob os mesmos testes e no mesmo dispositivo, e explicar as diferenças.

## Requisitos

Origem: **[E]** enunciado, **[D]** decisão da dupla, **[ADR]** `docs/adr/`.

| ID | Requisito | Origem |
|---|---|---|
| R1 | Usar a ferramenta **IOZone** | [E] |
| R2 | Especificar **ao menos três** parâmetros/testes: escrita/reescrita (`-i 0`), leitura/releitura (`-i 1`), leitura/escrita aleatória (`-i 2`) | [E] + [D] |
| R3 | Avaliar **dois** SAs: ext4 e Btrfs | [E] + [D] |
| R4 | Os dois SAs rodam no **mesmo pendrive**, na **mesma porta USB**, na mesma máquina | [ADR 0001] |
| R5 | O_DIRECT (`-I`), fsync no tempo (`-e`), arquivos 64 MB–1 GB, registros 64 KB–16 MB | [ADR 0001] |
| R6 | 3 execuções por SA; resultados apresentados como média ± desvio padrão | [D] |
| R7 | Dados brutos (`results/`) e metadados de cada execução versionados no repositório | [D] |
| R8 | Números citados no relatório vêm de `figures/resumo.csv` | [D] |

## Procedimento

Ver `bench/README.md`. Resumo da ordem: dependências → teste de fumaça (`QUICK=1`) → ext4 (3×) → Btrfs (3×) → `plot_results.py`.

## Resultado válido

Uma execução só entra na análise se:

- `results/<sa>/metadata.txt` mostra o mesmo dispositivo e a mesma faixa de parâmetros para os dois SAs;
- as 3 execuções de cada SA terminaram (3 arquivos `run-N.txt`);
- o desvio padrão de cada teste, no arquivo de 1 GB, é pequeno em relação à média. Se passar de ~15 %, investigar (pendrive aquecendo, outro processo usando disco) e repetir aquele SA inteiro, não só a execução ruim.

## O que o relatório da Parte 2 contém

1. **Metodologia** — máquina, kernel, pendrive (de `metadata.txt`), parâmetros do IOZone e por quê (ADR 0001).
2. **Resultados** — `figures/resumo.png` + um gráfico por teste; tabela com valores de `resumo.csv`.
3. **Análise** — explicar as diferenças pelas características dos SAs (ex.: journaling no ext4, copy-on-write no Btrfs), **com fonte** de `docs/fontes.md`.
4. **Limitações** — barramento USB e controlador do pendrive podem ser o gargalo; um único dispositivo; sem cache (O_DIRECT) não representa uso cotidiano.

## Formato de entrega

- O enunciado não diz como entregar a Parte 2. **Por ora: relatório separado de ~2 páginas**, no mesmo template SBC do texto da Parte 1 [D].
- Pendente: @Inaurrara confirma com o professor. Se ele pedir outro formato, só a montagem muda — as quatro seções abaixo continuam valendo.

## Critérios de aceite

- [ ] Teste de fumaça rodou e o parser leu a saída real
- [ ] `results/ext4/` e `results/btrfs/` com 3 execuções e `metadata.txt` cada
- [ ] Figuras e `resumo.csv` gerados a partir desses resultados
- [ ] Relatório com as quatro seções acima; todo número confere com `resumo.csv`
- [ ] Toda explicação técnica com fonte `verificada`
