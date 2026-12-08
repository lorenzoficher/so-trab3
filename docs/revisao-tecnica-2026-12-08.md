# Revisão técnica em 08/12/2026

## Arquivos e formato

- `overleaf/main.pdf` compila com quatro páginas.
- `overleaf/slides.pdf` compila com oito páginas. O título e os nomes abreviados no rodapé evitam texto fora da largura do quadro.
- `overleaf/relatorio.pdf` compila com duas páginas.
- O artigo cobre características, estrutura, funcionamento e desempenho de GFS e VMFS. Inclui dois diagramas próprios e uma comparação.
- Os slides seguem o roteiro de oito quadros da especificação.
- O relatório apresenta metodologia, resultados, análise e limitações. Usa o gráfico `figures/resumo.png` e a tabela para arquivo de 128 MiB e registro de 1 MiB.

## Dados e fontes

- `results/ext4/` e `results/btrfs/` têm três saídas brutas e um arquivo de metadados por sistema. Os parâmetros registrados são iguais.
- `figures/resumo.csv` tem 48 linhas. Nas 12 células de 128 MiB e registro de 1 MiB, a maior razão entre desvio padrão e média é 3,58%.
- Os 12 valores da tabela do relatório foram encontrados no CSV. Todas as chaves de `\cite{}` usadas pelo artigo e pelo relatório constam em `overleaf/referencias.bib`.
- Não há marcadores `[FONTE?]` ou instruções de preenchimento nos três arquivos `.tex`.

## Conferência online e entrega

- O Overleaf recebeu os seis arquivos principais e os sete PNGs. O artigo compilou online com quatro páginas.
- O ajuste do rodapé foi enviado ao Overleaf. Os slides compilaram online com oito páginas e o relatório com duas. O PDF dos slides baixado do Overleaf foi conferido.
- O relatório foi atualizado com o modelo do computador, processador e versão do Windows. A cópia local recompilou com duas páginas e foi inspecionada visualmente.
- A revisão técnica acima não comprova revisão pessoal de Lorenzo nem entrega ao professor. A usuária dispensou a revisão de Lorenzo para encerrar as issues correspondentes.
- Os resultados, figuras e arquivos LaTeX até `8646f4f` aparecem no GitHub. A alteração posterior do ambiente no relatório ainda precisa ser publicada.
