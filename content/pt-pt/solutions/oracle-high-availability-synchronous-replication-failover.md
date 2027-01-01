---
title: "Oracle: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do Oracle com o SafeKit: replicação síncrona e failover automático em 2 nós para qualquer edição, incluindo a SE2, sem RAC, Data Guard nem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do Oracle, Como funciona o módulo oracle.safe, O que acontece durante um failover do Oracle, Alta disponibilidade nativa do Oracle e SafeKit, Quando o SafeKit não é a escolha certa para o Oracle, Perguntas frequentes sobre alta disponibilidade do Oracle, Páginas relacionadas"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: alta disponibilidade sem perda de dados {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o Oracle com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Oracle no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Oracle: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-oracle-1024.svg "w:512")

## O que o SafeKit protege numa implementação do Oracle {#what-safekit-protects-oracle}

O Oracle é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software Oracle. Replica apenas as pastas que mudam enquanto a base de dados está em execução:

  * os **datafiles** da sua base de dados,
  * os **control files**,
  * os **online redo logs**, e os redo logs arquivados se utilizar o modo ARCHIVELOG.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao Oracle através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Guia de instalação rápida: Oracle (oracle.safe) ></a>

## Como funciona o módulo oracle.safe {#oracle-safe-module}

O módulo **oracle.safe** é uma configuração do SafeKit pronta a utilizar com o Oracle. Existe para Windows e Linux. Basta definir alguns valores na consola web do SafeKit:

| Definição | Windows | Linux |
|---|---|---|
| Serviços do Oracle iniciados pelo SafeKit (macro SERVICES) | `OracleService` por predefinição. Introduza o nome do serviço da sua instância, por exemplo `OracleServiceORCL`. Pode adicionar o serviço do listener à lista. | `oracle` por predefinição. Introduza o nome do seu serviço systemd do Oracle, normalmente `dbora`, que inicia o listener e as bases de dados com `dbstart` e `dbshut`. Se não existir, crie-o antes de configurar o módulo. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. | O SafeKit **desativa** o início automático destes serviços no arranque. |
| Checker de processos | Monitoriza o `oracle.exe`. Para monitorizar apenas uma instância, adicione o respetivo SID ao checker. | Monitoriza os processos em segundo plano do Oracle (`ora_*`). Para monitorizar apenas uma instância, adicione o respetivo SID ao checker. |
| Checker do listener | Opcional (`tnslsnr.exe`), desativado por predefinição. | Opcional (`tnslsnr`), desativado por predefinição. |
| Endereço IP virtual | Utilizado pelo listener do Oracle Net (SQL\*Net). Aponte o `tnsnames.ora` ou as suas cadeias de ligação para este endereço. | Igual ao Windows. |
| Pastas replicadas | Vazias por predefinição: introduz as pastas dos datafiles, control files e redo logs. | Igual ao Windows. |

Para reiniciar outros serviços juntamente com o Oracle, por exemplo o listener, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no Oracle {#oracle-based-application}

Se a sua aplicação utiliza o Oracle, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do Oracle. O SafeKit inicia-os depois do Oracle, para-os antes do Oracle e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados Oracle. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `oracle.exe` (Windows) ou `ora_*` (Linux) do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do Oracle. O Data Guard e o RAC protegem apenas a base de dados: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do Oracle {#oracle-failover-sequence}

  1. **Funcionamento normal:** o Oracle é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nos datafiles, control files e redo logs.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do Oracle falhar, o SafeKit começa por reiniciar o Oracle no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do Oracle.
  4. **Recuperação:** o Oracle abre a base de dados e efetua a sua recuperação normal após falha (crash recovery) a partir dos redo logs. Como os redo logs foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O Oracle continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação após falha do Oracle.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Oracle e SafeKit {#native-oracle-high-availability-vs-safekit}

O Oracle oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Oracle Data Guard | Sim, com um observador (Fast-Start Failover) | 2 servidores + observador | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sim | 2 servidores + armazenamento partilhado | Armazenamento partilhado; opção da Enterprise Edition  
Oracle Standard Edition High Availability | Sim | 2 servidores + armazenamento partilhado | Armazenamento partilhado (Oracle ASM); Standard Edition 2  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o Oracle {#oracle-safekit-limits}

  * **Precisa de uma base de dados standby legível** para relatórios ou cópias de segurança: utilize o Oracle Active Data Guard. Com o SafeKit, o servidor secundário é uma cópia standby que o Oracle não abre.
  * **Precisa de mais de dois nós ou de balanceamento de carga da base de dados:** utilize o Oracle RAC.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize replicação assíncrona, por exemplo o Data Guard.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.
  * **A base de dados está armazenada no Oracle ASM:** o SafeKit não suporta o Oracle ASM. Replica pastas de ficheiros, pelo que a base de dados tem de estar armazenada num sistema de ficheiros.

Verifique os termos de licenciamento do Oracle para o servidor secundário. Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) ou [kvm.safe](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): o Oracle é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do Oracle](/pt-pt/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Oracle {#oracle-ha-faq}

### O SafeKit funciona com o Oracle Standard Edition 2? {#oracle-se2}

Sim. O SafeKit replica os ficheiros da base de dados, pelo que funciona com todas as edições do Oracle. Não precisa da Enterprise Edition, exigida pelo Data Guard.

### Posso proteger várias instâncias do Oracle nos mesmos servidores? {#oracle-several-instances}

Sim. Indique os serviços de cada instância na macro SERVICES, adicione um checker para cada SID e adicione as pastas de cada base de dados às pastas replicadas.

### Tenho de alterar a minha aplicação? {#oracle-application-changes}

Não. A aplicação liga-se ao endereço IP virtual em vez do endereço de um servidor. A base de dados permanece nas suas pastas habituais.

### O SafeKit também pode proteger a aplicação que utiliza o Oracle? {#oracle-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no Oracle](#oracle-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Oracle (oracle.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

Oracle e MySQL são marcas registadas da Oracle e/ou das suas afiliadas.

{{%  insert-safekit-4-buttons-pt-pt  %}}