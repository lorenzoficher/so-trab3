# Spec — Parte 1: SAs não usuais (GFS e VMFS)

## Objetivo

Apresentar e descrever dois **SA não usuais** — o **GFS (Google File System)**, como **SA distribuído/paralelo**, e o **VMFS**, como **SA de máquina virtual** — em uma apresentação de 8 slides e um texto de cerca de 4 páginas.

## Requisitos

Cada requisito aponta a origem: **[E]** enunciado, **[P]** resposta do professor, **[D]** decisão da dupla.

| ID | Requisito | Origem |
|---|---|---|
| R1 | O objeto de estudo são SAs não usuais; NFS, NTFS, FAT, ReiserFS, EXT3, EXT4 e similares **não** podem ser o objeto (podem aparecer só como comparação) | [E] "NÃO VALE" |
| R2 | Cobrir mais de uma categoria é permitido; a dupla cobre duas: GFS (distribuído/paralelo) e VMFS (máquina virtual) | [P] 2026-12-01 "Podem cobrir mais de uma área" + [D] |
| R3 | Para **cada** SA, detalhar: **características**, **estrutura**, **funcionamento** e **performance** | [E] "Detalhar, características, estrutura, funcionamento, performance" |
| R4 | Apresentação com **8 slides** | [E] |
| R5 | Texto de **cerca de 4 páginas** com as mesmas informações de R3 | [E] "tipo 4 páginas" |
| R6 | O texto tem **ilustrações** (ao menos uma de arquitetura por SA) | [E] "(+ilustrações)" |
| R7 | Um slide compara GFS e VMFS | [D] |
| R8 | Toda afirmação técnica cita uma fonte `verificada` de `docs/fontes.md` | [D] |
| R9 | Texto no template SBC e slides em Beamer, no Overleaf | [D] |

## Estrutura do texto (~4 páginas)

1. **Introdução** (~⅓ pág.) — o que é SA não usual; por que GFS e VMFS.
2. **Google File System** (~1½ pág.) — características; estrutura (componentes e papéis); funcionamento (como uma leitura e uma escrita acontecem); performance (o que as fontes medem e as limitações). Figura de arquitetura.
3. **VMFS** (~1½ pág.) — mesmos quatro tópicos. Figura de arquitetura.
4. **Comparação e conclusão** (~½ pág.) — tabela GFS × VMFS.
5. **Referências** — somente de `docs/fontes.md`.

O conteúdo de cada tópico vem **das fontes**, não desta spec: a spec diz o que cobrir, não o que afirmar.

## Roteiro dos 8 slides

| # | Slide |
|---|---|
| 1 | Título + o que é SA não usual |
| 2 | GFS — características e estrutura (figura) |
| 3 | GFS — funcionamento |
| 4 | GFS — performance e limitações |
| 5 | VMFS — características e estrutura (figura) |
| 6 | VMFS — funcionamento |
| 7 | VMFS — performance e limitações |
| 8 | Comparação GFS × VMFS + conclusão |

## Critérios de aceite

- [ ] Os quatro tópicos de R3 aparecem para GFS e para VMFS, no texto e nos slides
- [ ] Exatamente 8 slides (R4)
- [ ] Texto entre 3,5 e 4,5 páginas, com referências
- [ ] Ao menos uma figura por SA, com fonte na legenda (R6)
- [ ] Nenhum `[FONTE?]` restante; toda citação existe em `docs/fontes.md` como `verificada` (R8)
- [ ] Nenhum SA vetado tratado como objeto de estudo (R1)
- [ ] Revisão cruzada feita (cada um revisou a parte do outro)
- [ ] Passada de revisão de marcas de texto gerado por IA

## Fora de escopo

- Benchmark próprio de GFS ou VMFS (a performance vem das fontes).
- Terceiro SA (ex.: Lustre).
- Resultados da Parte 2 dentro dos 8 slides — o formato da Parte 2 está em `parte2-benchmark.md`.
