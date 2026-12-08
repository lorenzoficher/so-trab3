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
- O ajuste posterior no rodapé de `slides.tex` ainda precisa ser reenviado. A compilação online dos slides e do relatório ainda precisa ser confirmada.
- A revisão técnica acima não substitui a revisão pessoal de Lorenzo nem comprova entrega ao professor.
- O `git push` falhou neste ambiente porque o gerenciador de credenciais não conseguiu iniciar. A integração GitHub recusou a atualização da issue #3 com HTTP 403. Os commits locais ainda não aparecem no repositório remoto.
