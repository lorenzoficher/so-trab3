# Trabalho 3 — Sistemas de Arquivos (SO)

Trabalho em dupla: **@lorenzoficher** e **@Inaurrara**. Enunciado em `enunciado.txt`.

## Fontes da verdade

Leia antes de agir; em conflito, vale a ordem abaixo.

1. `enunciado.txt` — o que o professor pediu. Nunca reescreva.
2. `CONTEXT.md` — glossário. Use os termos dele (ex.: "SA não usual", "SA convencional").
3. `docs/specs/parte1-sa-nao-usuais.md` e `docs/specs/parte2-benchmark.md` — requisitos (R1, R2…) e critérios de aceite.
4. `docs/adr/` — decisões já tomadas e por quê. Não reabra sem o usuário pedir.
5. `docs/fontes.md` — únicas referências que podem ser citadas.
6. Issues do GitHub (`lorenzoficher/so-trab3`) — quem faz o quê e em que ordem.

## Regras contra erro de IA

- **Nenhuma afirmação técnica sem fonte.** Todo fato sobre GFS, VMFS, ext4, Btrfs ou IOZone no texto ou nos slides cita uma entrada de `docs/fontes.md` com status `verificada`. Sem fonte verificada, escreva `[FONTE?]` no lugar e avise — não preencha de memória.
- **Nunca invente referência.** Pode sugerir fontes, mas elas entram em `docs/fontes.md` como `não verificada` até um humano abrir e conferir.
- **Números da Parte 2 só de `figures/resumo.csv`** (gerado de `results/`). Não arredonde para "uns 30 MB/s", não extrapole, não estime.
- **`results/` é dado bruto: nunca edite, apague ou "corrija".** Se um resultado parecer errado, avise e proponha nova execução.
- **Requisito novo não se inventa.** Se algo não está no enunciado, na spec ou numa resposta do professor registrada, pergunte.
- Se a spec e o pedido do usuário divergirem, aponte a divergência antes de fazer.

## Convenções

- Conversa, documentação, texto, slides, **mensagens de commit, PRs e issues: português**. Commits seguem Conventional Commits com o tipo em inglês (`feat:`, `docs:`, `fix:`…) e a descrição em português (ex.: `docs: adiciona fontes do GFS`). Os três primeiros commits estão em inglês e não serão reescritos.
- Código e identificadores: inglês.
- Texto e slides são feitos no **Overleaf** (template SBC + Beamer), fora deste repositório. Aqui ficam benchmark, dados, figuras e documentação.
- Python roda com `uv run` (dependências em `pyproject.toml`); testes: `uv run --group dev pytest`.
- Benchmark: siga `bench/README.md`. `bench/prepare_device.sh` **apaga** o pendrive — nunca rode sem o usuário pedir.
