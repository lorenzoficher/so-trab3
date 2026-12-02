# Fontes

Únicas referências que podem ser citadas no texto, nos slides e no relatório.

**Regras**

- Status `não verificada`: sugerida (por pessoa ou IA), ainda não aberta por ninguém da dupla. **Não pode ser citada.**
- Status `verificada`: alguém abriu, confirmou autores/título/ano e anotou onde está a informação usada. Escreva quem verificou.
- Ao citar algo, anote em **Usada para** a seção/página da fonte — assim a revisão confere sem reler tudo.
- Dados bibliográficos abaixo foram sugeridos por IA: **confira cada campo** (autores, ano, DOI) antes de mudar o status.
- PDFs das fontes ficam em `docs/refs/`, ignorada pelo git: o repositório é público e licenças como a da ACM proíbem postar o arquivo em servidor. Registre aqui o link público ou o DOI.

## Parte 1 — GFS

| ID | Referência | Status | Verificada por | Usada para |
|---|---|---|---|---|
| gfs-paper | GHEMAWAT, S.; GOBIOFF, H.; LEUNG, S.-T. *The Google File System*. In: Proceedings of the 19th ACM Symposium on Operating Systems Principles (SOSP '03), p. 29–43, 2003. DOI 10.1145/945445.945450. Cópia pública: https://research.google.com/archive/gfs-sosp2003.pdf | verificada | Lorenzo | Páginas do PDF (anais = PDF + 28). **Características:** §1 Introduction, §2.1 Assumptions, §2.2 Interface — p. 1–2. **Estrutura:** §2.3 Architecture, §2.4 Single Master, §2.5 Chunk Size, §2.6 Metadata — p. 2–4. **Funcionamento:** §2.7 Consistency Model, §3 System Interactions, §4 Master Operation, §5 Fault Tolerance — p. 4–10. **Performance:** §6 Measurements, Fig. 3, Tabelas 2–6 — p. 10–13. **Limitações:** §2.4 Single Master, §2.7 Consistency Model, §7 Experiences — p. 2, 4–5, 13. **Figura de arquitetura:** Fig. 1 *GFS Architecture*, p. 3; redesenhar com legenda "Adaptado de Ghemawat et al. (2003)" (nota ACM na p. 1 permite uso em sala de aula, não republicação). |

## Parte 1 — VMFS

| ID | Referência | Status | Verificada por | Usada para |
|---|---|---|---|---|
| vmfs-paper | VAGHANI, S. B. *Virtual Machine File System*. ACM SIGOPS Operating Systems Review, 2010. DOI 10.1145/1899928.1899935 | não verificada | | |
| vmfs-docs | Documentação oficial VMware/Broadcom — *vSphere Storage* (seção sobre VMFS datastores). URL a localizar | não verificada | | |

## Parte 2 — Benchmark

| ID | Referência | Status | Verificada por | Usada para |
|---|---|---|---|---|
| iozone-doc | NORCOTT, W.; CAPPS, D. *Iozone Filesystem Benchmark* (documentação, 18 p.). Disponível em: https://www.iozone.org/docs/IOzone_msword_98.pdf | verificada | Lorenzo | Páginas do PDF. **Definição dos testes** (write, re-write, read, re-read, random read/write): p. 3. **`-a`** (modo automático): p. 5. **`-e`** (fsync/fflush no tempo), **`-f`**, **`-g`**, **`-i`** (0 = write/rewrite, 1 = read/re-read, 2 = random read/write), **`-I`** (O_DIRECT no Linux): p. 6. **`-n`**: p. 7. **`-q`**, **`-R`**: p. 8. **`-y`**: p. 9. |
| ext4-doc | THE LINUX KERNEL DOCUMENTATION. *ext4 Data Structures and Algorithms*, §3.6 Journal (jbd2). Disponível em: https://docs.kernel.org/filesystems/ext4/journal.html | verificada | Lorenzo | **Journaling:** abertura da §3.6 — por padrão (`data=ordered`) o journal registra só metadados; modos `data=journal` e `data=writeback`; fast commits. **Checkpoint do journal:** §3.6.11. |
| btrfs-doc | BTRFS DOCUMENTATION. *Introduction*. Disponível em: https://btrfs.readthedocs.io/en/latest/Introduction.html | verificada | Lorenzo | **Copy-on-write:** seção *Introduction*. **Checksums de dados e metadados:** seção *Feature overview*. |
