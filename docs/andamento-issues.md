# Andamento das issues

Atualizado em 08/12/2026 após revisão dos arquivos locais e das issues do GitHub.

## Entregáveis preparados

- O projeto no Overleaf contém artigo, slides, relatório, bibliografia e sete gráficos. O artigo compilou online com 4 páginas, os slides com 8 e o relatório com 2.
- `overleaf/main.pdf`, `overleaf/slides.pdf` e `overleaf/relatorio.pdf` são cópias locais compiladas. O PDF de 8 páginas baixado do Overleaf foi conferido em 08/12/2026.
- As três execuções válidas por sistema estão em `results/ext4/` e `results/btrfs/`. Os gráficos e `figures/resumo.csv` foram gerados dessas saídas. As tentativas interrompidas e a série ext4 descartada ficam em `results/smoke-*/` e não entram nos resultados.
- O relatório apresenta o computador, Windows, Ubuntu e kernel WSL2, pendrive, parâmetros, dados, análise e limitações. Os gráficos individuais permanecem em `figures/`, enquanto o relatório de 2 páginas inclui o resumo e a tabela.
- O pendrive foi desconectado do WSL2 com `usbipd detach --busid 2-5` após as medições.

## Decisões e pendências

- A usuária informou que enviou um PDF a Lorenzo e dispensou a confirmação de acesso dele ao Overleaf para a issue #2. O convite de edição foi enviado, mas sua aceitação não foi comprovada.
- A usuária autorizou concluir a issue #16 sem aprovação de Lorenzo. A revisão técnica e a comparação dos números com o CSV estão registradas em `docs/revisao-tecnica-2026-12-08.md`.
- A usuária dispensou a revisão pessoal de Lorenzo prevista na issue #17. Isso deve constar explicitamente no fechamento, sem afirmar que ele revisou.
- A issue #18 ainda exige conferir a revisão final e comprovar a entrega ao professor. O envio do PDF a Lorenzo não comprova essa entrega. O PDF de 8 páginas baixado do Overleaf é dos slides; os PDFs do artigo e do relatório existem localmente e compilaram online, mas seu download do Overleaf ainda não foi confirmado.
- A mudança para o pendrive de 8 GB e para a matriz curta está documentada em `docs/adr/0003-matriz-curta-usbipd.md` e nos comentários das issues de benchmark.

## Estado do GitHub antes desta atualização

As issues #2, #16, #17 e #18 estavam abertas. As issues #1 e #3 a #15 estavam fechadas. O repositório remoto continha os resultados, figuras e arquivos LaTeX até o commit `8646f4f`.
