# Material para o Overleaf

Esta pasta reúne a cópia local dos documentos preparados para o trabalho. Abra `work/so-trab3` no VS Code para consultar também o enunciado, as especificações e as fontes.

## Arquivos

- `main.tex`: texto da Parte 1 no modelo SBC. O PDF local tem quatro páginas.
- `slides.tex`: apresentação Beamer com oito quadros, incluindo a capa. O PDF local tem oito páginas.
- `relatorio.tex`: relatório da Parte 2 no modelo SBC, com a tabela de resultados reais de ext4 e Btrfs. O PDF local compilado está em `relatorio.pdf` e tem duas páginas.
- `figures/`: cópias dos sete gráficos gerados a partir de `results/`, prontas para enviar ao Overleaf.
- `referencias.bib`: referências que constam em `docs/fontes.md`.
- `sbc-template.sty` e `sbc.bst`: arquivos de estilo SBC obtidos do espelho público `hellsdeur/template-sbc`.

Os três arquivos `.tex` são documentos independentes. No Overleaf, selecione o arquivo desejado como documento principal antes de compilar. O artigo inclui diagramas TikZ feitos no próprio arquivo.

## Situação do conteúdo

Os documentos têm um rascunho escrito em português e citações às fontes verificadas. Os nomes dos autores seguem os exibidos no projeto online do Overleaf. Os e-mails não foram informados. O relatório usa somente os números de `figures/resumo.csv`, gerado das três execuções válidas de cada sistema. A matriz final usa arquivos de 64 e 128 MiB e registros de 1 e 2 MiB, conforme `docs/adr/0003-matriz-curta-usbipd.md`. A versão local do relatório foi compilada e teve as duas páginas inspecionadas em 08/12/2026. Os arquivos principais e os sete PNGs foram enviados ao projeto online em 08/12/2026. O ajuste posterior do rodapé em `slides.tex` ainda precisa ser reenviado. O artigo compilou online com quatro páginas; slides e relatório ainda precisam de conferência da compilação online. Antes da entrega, também são necessárias a revisão cruzada e a conferência das referências.

Não execute `bench/prepare_device.sh` sem autorização explícita. O script formata o dispositivo selecionado.

