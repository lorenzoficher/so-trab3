# Andamento das issues

Atualizado em 08/12/2026 após consulta ao GitHub e revisão do clone local.

## Issues abertas

| Issue | Situação verificada | Próximo passo |
|---|---|---|
| #2 Overleaf | `overleaf/` reúne artigo, oito slides e relatório. Os três documentos compilaram localmente em PDF; o relatório tem duas páginas. Não foi confirmado que estejam no projeto online ou compartilhados com Lorenzo. | Importar/atualizar projeto online, selecionar o documento principal, preencher autores e compartilhar. |
| #3 WSL2 + usbipd + fumaça | Ubuntu WSL2, usbipd-win 5.3.0, IOZone 3.508 e btrfs-progs instalados. O CENTON DS Sport de 8 GB foi autorizado e identificado no Ubuntu como dispositivo USB de 7,5 GiB. O teste rápido ext4 terminou em `results/smoke-ext4/run-1.txt`; o parser reconheceu seis testes. O teste rápido Btrfs também terminou. A atualização `wsl --update` recebeu 403, mas o kernel 6.18.33.2 funcionou com o repasse USB. | Registrar adaptação de 16 GB para 8 GB na descrição online quando houver acesso de escrita. |
| #4 ext4 | A série final de três execuções da matriz curta está em `results/ext4/`, com metadados e seis testes por arquivo. A série anterior, com variação acima de 15% em duas células, está preservada em `results/smoke-ext4-variavel-20261208/` e não entrou nos gráficos. | Publicar os dados e registrar a mudança de matriz na issue online. |
| #5 Btrfs | A série final de três execuções da mesma matriz está em `results/btrfs/`, com metadados e seis testes por arquivo. Nenhuma célula do arquivo de 128 MiB ultrapassou 15% de variação. | Publicar os dados e registrar a mudança de matriz na issue online. |
| #6 gráficos | `figures/resumo.csv` e sete PNGs foram gerados das séries finais; o CSV tem 48 linhas de resultados. As figuras foram copiadas para `overleaf/figures/`. | Publicar os arquivos e pedir conferência da dupla. |
| #16 relatório Parte 2 | Rascunho em `overleaf/relatorio.tex` usa os resultados medidos, explicita o protocolo e as limitações. O PDF local compilou com duas páginas e foi inspecionado. | Preencher autores, sincronizar com Overleaf, confirmar formato com a dupla e obter revisão de Lorenzo. |
| #17 revisão cruzada | Ainda não concluída conforme critérios da issue. | Lorenzo e Inaurrara revisarem as partes designadas e checklist/citações. |
| #18 revisão final e entrega | Pendente; exige revisão, PDFs e entrega ao professor. | Conferir contagem/formato, exportar PDFs e registrar entrega. |

## Issues fechadas

GitHub mostra #1 e #7 a #15 fechadas (10 issues). O fechamento não comprova, por si só, que os arquivos locais e Overleaf estejam sincronizados. O histórico do repositório registra que a dupla escolheu um relatório separado de aproximadamente duas páginas no template SBC sem consultar o professor.

## Arquivos locais e histórico

- `overleaf/` é uma cópia local para abrir no VS Code; não confirma sincronização com Overleaf.
- `docs/fontes.md` mantém as entradas verificadas. NTFS/exFAT foram verificadas pela usuária, mas não são pertinentes ao protocolo atual ext4/Btrfs.
- `docs/fontes.md` também lista documentação oficial Microsoft para WSL e o projeto usbipd-win, usados para embasar o procedimento de repasse USB.
- O IOZone Windows instalado anteriormente falhou ao iniciar. O protocolo atual usa IOZone Linux dentro do WSL2; essa falha não foi usada como medição.
- As medições finais foram executadas em 08/12/2026. `results/ext4/` e `results/btrfs/` contêm as saídas brutas; tentativas interrompidas e descartadas ficam em `results/smoke-*/` e não entram nos gráficos.
- Os arquivos do clone que descreviam Windows/NTFS/exFAT foram substituídos pelo procedimento atual WSL2/ext4/Btrfs.
- A descrição online da issue #3 ainda diz 16 GB. A integração GitHub recusou a edição com HTTP 403 em 08/12/2026. Substituir manualmente a frase `Nada. Precisa do pendrive (≥ 16 GB, USB 3 de preferência).` por `A dupla aceitou usar o pendrive CENTON DS Sport de 8 GB em 08/12/2026. A matriz foi reduzida após desconexões USB/IP, conforme docs/adr/0003-matriz-curta-usbipd.md.`
- As descrições online de #4, #5 e #6 também precisam refletir a matriz curta: arquivos de 64 e 128 MiB, registros de 1 e 2 MiB, três execuções por sistema. A justificativa e as limitações estão na ADR 0003.
