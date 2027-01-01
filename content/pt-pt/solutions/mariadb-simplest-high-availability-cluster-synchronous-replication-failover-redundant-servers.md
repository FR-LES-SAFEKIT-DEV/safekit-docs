---
title: "MariaDB: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Alta disponibilidade do MariaDB com o SafeKit: replicação síncrona e failover automático em 2 nós, sem terceiro nó Galera, sem MaxScale e sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do MariaDB, Como funciona o módulo mysql.safe com o MariaDB, O que acontece durante um failover do MariaDB, Alta disponibilidade nativa do MariaDB e SafeKit, Quando o SafeKit não é a escolha certa para o MariaDB, Perguntas frequentes sobre alta disponibilidade do MariaDB, Páginas relacionadas"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB: alta disponibilidade sem perda de dados {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o MariaDB com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o MariaDB no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para MariaDB: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-mariadb-1024.svg "w:512")

## O que o SafeKit protege numa implementação do MariaDB {#what-safekit-protects-mariadb}

O MariaDB é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software MariaDB. Replica o **diretório de dados do MariaDB**, que contém:

  * as **bases de dados** e os tablespaces InnoDB,
  * o **redo log do InnoDB** e os **binary logs**,
  * em Windows, o ficheiro de configuração `my.ini`, que se encontra na pasta de dados por predefinição.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao MariaDB através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Guia de instalação rápida: MariaDB (mysql.safe) ></a>

## Como funciona o módulo mysql.safe com o MariaDB {#mariadb-safe-module}

O MariaDB utiliza o módulo **mysql.safe**, uma configuração do SafeKit pronta a utilizar com o MySQL e o MariaDB. Existe para Windows e Linux. Basta definir alguns valores na consola web do SafeKit:

| Definição | Windows | Linux |
|---|---|---|
| Serviços do MariaDB iniciados pelo SafeKit (macro SERVICES) | Introduza o nome do seu serviço MariaDB, `MariaDB` por predefinição. | Introduza `mariadb`, o nome do serviço systemd do MariaDB. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. | O SafeKit **desativa** o início automático destes serviços no arranque. |
| Checker de processos | Introduza `mariadbd.exe` (MariaDB 10.5 e posteriores) ou `mysqld.exe`. | Introduza `mariadbd` (MariaDB 10.5 e posteriores) ou `mysqld`. |
| Endereço IP virtual | Os clientes e as aplicações ligam-se a este endereço, por predefinição na porta 3306. | Igual ao Windows. |
| Pastas replicadas | Introduza a pasta de dados, por exemplo `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` por predefinição. |

Para reiniciar outros serviços juntamente com o MariaDB, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no MariaDB {#mariadb-based-application}

Se a sua aplicação utiliza o MariaDB, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do MariaDB. O SafeKit inicia-os depois do MariaDB, para-os antes do MariaDB e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados MariaDB. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `mariadbd` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do MariaDB. A replicação do MariaDB, o MaxScale e o Galera Cluster protegem apenas o MariaDB: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do MariaDB {#mariadb-failover-sequence}

  1. **Funcionamento normal:** o MariaDB é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do MariaDB falhar, o SafeKit começa por reiniciar o MariaDB no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do MariaDB.
  4. **Recuperação:** o MariaDB arranca e o InnoDB efetua a sua recuperação normal após falha (crash recovery) a partir do redo log. Como o redo log foi replicado de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O MariaDB continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação do MariaDB.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do MariaDB e SafeKit {#native-mariadb-high-availability-vs-safekit}

O MariaDB oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
MariaDB replication + MaxScale | Sim, com o MariaDB MaxScale | 2 servidores + MaxScale | Apenas a base de dados  
MariaDB Galera Cluster | Sim | 3 servidores | Apenas a base de dados; multiprimário  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o MariaDB {#mariadb-safekit-limits}

  * **Precisa de réplicas de leitura** para distribuir a carga de leitura: utilize a replicação do MariaDB. Com o SafeKit, o servidor secundário é uma cópia standby que o MariaDB não abre.
  * **Precisa de mais de dois nós ou de escritas multiprimárias:** utilize o MariaDB Galera Cluster.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o MariaDB é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. Não precisa de configurar os serviços, os checkers e as pastas do MariaDB: todo o servidor é protegido tal como está. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do MariaDB](/pt-pt/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do MariaDB {#mariadb-ha-faq}

### Porque é que o MariaDB utiliza o módulo mysql.safe? {#mariadb-mysql-module}

O MariaDB é compatível com o MySQL e é gerido da mesma forma: um serviço, um processo e um diretório de dados. Basta alterar o nome do serviço, o checker e a pasta de dados no módulo.

### Preciso de um terceiro servidor ou do MaxScale? {#mariadb-no-third-server}

Não. O Galera Cluster precisa de, pelo menos, três servidores, e o failover automático com replicação precisa do MaxScale. O SafeKit precisa de dois servidores e fornece ele próprio o endereço IP virtual.

### O SafeKit também pode proteger a aplicação que utiliza o MariaDB? {#mariadb-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no MariaDB](#mariadb-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: MariaDB (mysql.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Firebird](/pt-pt/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}