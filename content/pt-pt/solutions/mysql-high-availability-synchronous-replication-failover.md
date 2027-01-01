---
title: "MySQL: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do MySQL com o SafeKit: replicação síncrona e failover automático em 2 nós para Community ou Enterprise, sem InnoDB Cluster nem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do MySQL, Como funciona o módulo mysql.safe, O que acontece durante um failover do MySQL, Alta disponibilidade nativa do MySQL e SafeKit, Quando o SafeKit não é a escolha certa para o MySQL, Perguntas frequentes sobre alta disponibilidade do MySQL, Páginas relacionadas"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# MySQL: alta disponibilidade sem perda de dados {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o MySQL com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o MySQL no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para MySQL: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-mysql-1024.svg "w:512")

## O que o SafeKit protege numa implementação do MySQL {#what-safekit-protects-mysql}

O MySQL é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software MySQL. Replica o **diretório de dados do MySQL**, que contém:

  * as **bases de dados** e os tablespaces InnoDB,
  * os **redo logs do InnoDB** e os **binary logs**,
  * em Windows, o ficheiro de configuração `my.ini`, que se encontra na mesma pasta por predefinição.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao MySQL através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Guia de instalação rápida: MySQL (mysql.safe) ></a>

## Como funciona o módulo mysql.safe {#mysql-safe-module}

O módulo **mysql.safe** é uma configuração do SafeKit pronta a utilizar com o MySQL. Existe para Windows e Linux. Basta definir alguns valores na consola web do SafeKit:

| Definição | Windows | Linux |
|---|---|---|
| Serviços do MySQL iniciados pelo SafeKit (macro SERVICES) | `mysql` por predefinição. Introduza o nome do seu serviço, por exemplo `MySQL80`. | `mysqld` por predefinição (família Red Hat). Em Debian e Ubuntu, o serviço é `mysql`. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. | O SafeKit **desativa** o início automático destes serviços no arranque. |
| Checker de processos | Monitoriza o `mysqld.exe`. | Monitoriza o `mysqld`. |
| Endereço IP virtual | Os clientes e as aplicações ligam-se a este endereço, por predefinição na porta 3306. | Igual ao Windows. |
| Pastas replicadas | `C:\ProgramData\MySQL\MySQL Server 5.7` por predefinição. Altere-a de acordo com a sua versão, por exemplo `MySQL Server 8.0`. | `/var/lib/mysql` por predefinição. |

Para reiniciar outros serviços juntamente com o MySQL, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no MySQL {#mysql-based-application}

Se a sua aplicação utiliza o MySQL, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do MySQL. O SafeKit inicia-os depois do MySQL, para-os antes do MySQL e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados MySQL. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `mysqld` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do MySQL. A replicação do MySQL e o InnoDB Cluster protegem apenas o MySQL: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do MySQL {#mysql-failover-sequence}

  1. **Funcionamento normal:** o MySQL é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do MySQL falhar, o SafeKit começa por reiniciar o MySQL no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do MySQL.
  4. **Recuperação:** o MySQL arranca e o InnoDB efetua a sua recuperação normal após falha (crash recovery) a partir dos redo logs. Como os redo logs foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O MySQL continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação do MySQL.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do MySQL e SafeKit {#native-mysql-high-availability-vs-safekit}

O MySQL oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
MySQL replication | Não: manual ou com uma ferramenta externa | 2 servidores | Apenas a base de dados  
MySQL InnoDB Cluster | Sim | 3 servidores | Apenas a base de dados  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o MySQL {#mysql-safekit-limits}

  * **Precisa de réplicas de leitura** para distribuir a carga de leitura: utilize a replicação do MySQL. Com o SafeKit, o servidor secundário é uma cópia standby que o MySQL não abre.
  * **Precisa de mais de dois nós ou de escritas multiprimárias:** utilize o MySQL InnoDB Cluster.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Se utilizar o MySQL Enterprise Edition, verifique os termos de licenciamento da Oracle para o servidor secundário. Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o MySQL é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. Não precisa de configurar os serviços, os checkers e as pastas do MySQL: todo o servidor é protegido tal como está. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do MySQL](/pt-pt/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do MySQL {#mysql-ha-faq}

### O SafeKit funciona com o MySQL Community Edition? {#mysql-community}

Sim. O SafeKit replica os ficheiros das bases de dados, pelo que funciona com o MySQL Community Edition e com o MySQL Enterprise Edition.

### Preciso de um terceiro servidor? {#mysql-no-third-server}

Não. O InnoDB Cluster precisa de, pelo menos, três servidores. O SafeKit precisa de dois servidores, sem testemunha.

### O SafeKit também funciona com o MariaDB? {#mysql-mariadb}

Sim. O mesmo módulo mysql.safe protege o MariaDB. Consulte [Alta disponibilidade do MariaDB](/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### O SafeKit também pode proteger a aplicação que utiliza o MySQL? {#mysql-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no MySQL](#mysql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: MySQL (mysql.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-pt/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

Oracle e MySQL são marcas registadas da Oracle e/ou das suas afiliadas.

{{%  insert-safekit-4-buttons-pt-pt  %}}