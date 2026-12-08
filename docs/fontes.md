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
| vmfs-paper | VAGHANI, S. B. *Virtual Machine File System*. ACM SIGOPS Operating Systems Review, v. 44, n. 4, p. 57–70, dez. 2010. DOI 10.1145/1899928.1899935 | verificada | Lorenzo | Acesso pela universidade (ACM, sem cópia pública); PDF em `docs/refs/1899928.1899935.pdf`. Páginas dos anais (PDF + 56). **Características:** §1 Introduction, §2 VMFS Design Goals — p. 57–59. **Estrutura:** §3.3 Resources and file system layout, §3.4 System files, §3.5 Types and properties of data blocks, Fig. 3 *VMFS layout on disk*, Fig. 4 — p. 60–61. **Funcionamento:** §3.1 On-disk lock, §3.2 Host liveness via on-disk heartbeat (p. 59–60); §3.6 Acquiring a disk lock, Fig. 5 (p. 62); §3.7 Journaling and transactions, §3.7.1 Optimistic locking, Figs. 6–8 (p. 63–64). **Performance:** Tabela 1, VM IO em VMFS × disco bruto (p. 62); Figs. 10–11, *locking* otimista (p. 64–65); Fig. 12, *adaptive retries* (p. 66); Fig. 15, *data mover* (p. 68); Fig. 16, algoritmos de *lock* (p. 69). **Limitações:** desvantagens das reservas SCSI (p. 62) e do *locking* otimista (p. 64); sem seção própria. **Figura de arquitetura:** Fig. 2 *VM IO path through the VMKernel storage virtualization stack* (p. 58) ou Fig. 3 (p. 61); redesenhar com legenda "Adaptado de Vaghani (2010)" (PDF da ACM: não republicar). |
| vmfs-docs | BROADCOM. *vSphere Storage* (vSphere 9.0), seção *VMFS Datastore Concepts and Operations*. Disponível em: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/vsphere-vmfs-datastore-concepts-and-operations.html | verificada | Inaurrara | Seção *VMFS Datastore Concepts and Operations*: conceitos e operações de datastores VMFS. |
| vmfs-locking | BROADCOM. *vSphere VMFS Locking Mechanisms*. vSphere 8.0 — vSphere Storage. Disponível em: https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/managing-vsphere-vmfs-datastores/vsphere-vmfs-locking-mechanisms.html | não verificada | | Sugestão: **Funcionamento:** ATS (*lock* por setor, via VAAI) × reserva SCSI (trava o dispositivo inteiro); volta para SCSI se o ATS falhar — seções *What is ATS-Only Mechanism?* e *What is ATS+SCSI Mechanism?* |
| vmfs-kb-heartbeat | BROADCOM. *VMFS Heartbeat and usage of ATS*. Knowledge Base, artigo 330024. Disponível em: https://knowledge.broadcom.com/external/article/330024 | não verificada | | Sugestão: **Funcionamento/falhas:** cada host tem um *slot* de *heartbeat* de 1 setor, atualizado a cada 3 s; *lock* considerado obsoleto após 16 s sem atualização. |
| vmfs-overview | HOGAN, C. *VMware vSphere VMFS: Technical Overview and Best Practices*. VMware, s.d. (cobre vSphere 6.5/VMFS6). Disponível em: https://www.vmware.com/docs/vmware-vsphere-vmfs | não verificada | | Sugestão (HTML, sem páginas — citar a seção): **Características/estrutura:** SA em cluster; VMFS6 com blocos internos SFB de 1 MB e LFB de 512 MB; extent até 64 TB — seções *VMFS Technical Overview* e *A Closer Look at VMFS6 Enhancements*. **Funcionamento:** *journal* distribuído de metadados; *lock* liberado com vSphere HA. Sem medições de desempenho. Data não indicada na página: conferir. |

A documentação `vmfs-docs` complementa o artigo de 2010. As outras fontes Broadcom/VMware da tabela ainda não foram verificadas e não devem ser citadas.

## Parte 2 — Benchmark

| ID | Referência | Status | Verificada por | Usada para |
|---|---|---|---|---|
| iozone-doc | NORCOTT, W.; CAPPS, D. *Iozone Filesystem Benchmark* (documentação, 18 p.). Disponível em: https://www.iozone.org/docs/IOzone_msword_98.pdf | verificada | Lorenzo | Páginas do PDF. **Definição dos testes** (write, re-write, read, re-read, random read/write): p. 3. **`-a`** (modo automático): p. 5. **`-e`** (fsync/fflush no tempo), **`-f`**, **`-g`**, **`-i`** (0 = write/rewrite, 1 = read/re-read, 2 = random read/write), **`-I`** (O_DIRECT no Linux): p. 6. **`-n`**: p. 7. **`-q`**, **`-R`**: p. 8. **`-y`**: p. 9. |
| ntfs-doc | MICROSOFT. *File System Functionality Comparison*. Disponível em: https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison/ | verificada | Inaurrara | Tabela de funcionalidades para comparação entre NTFS e exFAT. Não usada no protocolo atual. |
| exfat-doc | MICROSOFT. *exFAT File System Specification*. Disponível em: https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification | verificada | Inaurrara | Objetivos e estrutura do exFAT. Não usada no protocolo atual. |
| ext4-doc | THE LINUX KERNEL DOCUMENTATION. *ext4 Data Structures and Algorithms*, §3.6 Journal (jbd2). Disponível em: https://docs.kernel.org/filesystems/ext4/journal.html | verificada | Lorenzo | **Journaling:** abertura da §3.6 — por padrão (`data=ordered`) o journal registra só metadados; modos `data=journal` e `data=writeback`; fast commits. **Checkpoint do journal:** §3.6.11. |
| btrfs-doc | BTRFS DOCUMENTATION. *Introduction*. Disponível em: https://btrfs.readthedocs.io/en/latest/Introduction.html | verificada | Lorenzo | **Copy-on-write:** seção *Introduction*. **Checksums de dados e metadados:** seção *Feature overview*. |

## Ambiente de execução do benchmark

| ID | Referência | Status | Verificada por | Usada para |
|---|---|---|---|---|
| wsl-usb-doc | MICROSOFT. *Connect USB devices*. Disponível em: https://learn.microsoft.com/en-us/windows/wsl/connect-usb | verificada | Issue #3 e procedimento do grupo | Conexão de dispositivos USB a uma distribuição WSL por usbipd-win. |
| usbipd-win-doc | DORSEL. *usbipd-win: USB device sharing for Windows*. Disponível em: https://github.com/dorssel/usbipd-win | verificada | Issue #3 e procedimento do grupo | Instalação e comandos `bind`, `attach` e `detach` do usbipd-win. |
