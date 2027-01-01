---
title: "PostgreSQL: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do PostgreSQL com o SafeKit: replicação síncrona e failover automático em 2 nós da base de dados e da aplicação, sem Patroni, etcd nem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do PostgreSQL, Como funciona o módulo postgresql.safe, O que acontece durante um failover do PostgreSQL, Alta disponibilidade nativa do PostgreSQL e SafeKit, Quando o SafeKit não é a escolha certa para o PostgreSQL, Perguntas frequentes sobre alta disponibilidade do PostgreSQL, Páginas relacionadas"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL: alta disponibilidade sem perda de dados {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o PostgreSQL com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o PostgreSQL no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para PostgreSQL: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-postgresql-1024.svg "w:512")

## O que o SafeKit protege numa implementação do PostgreSQL {#safekit-mirror-ha-cluster}

O PostgreSQL é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software PostgreSQL. Replica o **diretório de dados** do cluster de bases de dados (`PGDATA`), que contém:

  * as **bases de dados**,
  * o **write-ahead log** (WAL, `pg_wal`),
  * os ficheiros de configuração armazenados no diretório de dados (`postgresql.conf`, `pg_hba.conf`).

Se utilizar tablespaces fora do diretório de dados, adicione as respetivas pastas às pastas replicadas.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao PostgreSQL através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Guia de instalação rápida: PostgreSQL (postgresql.safe) ></a>

## Como funciona o módulo postgresql.safe {#postgresql-safe-module}

O módulo **postgresql.safe** é uma configuração do SafeKit pronta a utilizar com o PostgreSQL. Existe para Windows e Linux. Basta definir alguns valores na consola web do SafeKit:

| Definição | Windows | Linux |
|---|---|---|
| Serviços do PostgreSQL iniciados pelo SafeKit (macro SERVICES) | `postgresql-9.5` por predefinição. Introduza o nome do seu serviço, por exemplo `postgresql-x64-16`. | `postgresql` por predefinição. Introduza o nome do seu serviço systemd, se for diferente. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. | O SafeKit **desativa** o início automático destes serviços no arranque. |
| Checker de processos | Monitoriza o `pg_ctl.exe`. | Monitoriza o estado do serviço systemd `postgresql`. |
| Endereço IP virtual | Os clientes e as aplicações ligam-se a este endereço, por predefinição na porta 5432. | Igual ao Windows. |
| Pastas replicadas | O diretório de dados, definido na macro POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` por predefinição; altere-o de acordo com a sua versão). `pg_stat_tmp` e `postmaster.pid` não são replicados. | `/var/lib/pgsql/data` por predefinição (família Red Hat). `pg_stat_tmp` não é replicado. Em Debian e Ubuntu, introduza `/var/lib/postgresql/<version>/main` e adicione `/etc/postgresql/<version>/main`, que contém a configuração. |
| Paragem forçada | Se o serviço não parar, o `stop_prim` elimina o ficheiro `postmaster.pid` e para os processos `postgres` restantes. | Paragem normal do serviço. |

Para reiniciar outros serviços juntamente com o PostgreSQL, por exemplo o pgBouncer, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no PostgreSQL {#postgresql-based-application}

Se a sua aplicação utiliza o PostgreSQL, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do PostgreSQL. O SafeKit inicia-os depois do PostgreSQL, para-os antes do PostgreSQL e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados PostgreSQL. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `pg_ctl.exe` (Windows) ou do serviço `postgresql` (Linux) do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do PostgreSQL. A streaming replication e o Patroni protegem apenas o PostgreSQL: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do PostgreSQL {#safekit-mirror-cluster}

  1. **Funcionamento normal:** o PostgreSQL é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do PostgreSQL falhar, o SafeKit começa por reiniciar o PostgreSQL no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do PostgreSQL.
  4. **Recuperação:** o PostgreSQL arranca e reproduz o write-ahead log, como após uma falha de energia. Como o WAL foi replicado de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O PostgreSQL continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação do PostgreSQL.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do PostgreSQL e SafeKit {#native-postgresql-high-availability-vs-safekit}

O PostgreSQL oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
PostgreSQL streaming replication | Não: manual ou com uma ferramenta externa | 2 servidores | Apenas a base de dados  
Patroni | Sim | 2 servidores de base de dados + cluster etcd de 3 nós | Apenas a base de dados; vários componentes (Patroni, etcd, proxy)  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o PostgreSQL {#safekit-ha-limitations}

  * **Precisa de um standby legível** (hot standby) para relatórios: utilize a streaming replication do PostgreSQL. Com o SafeKit, o servidor secundário é uma cópia standby que o PostgreSQL não abre.
  * **Precisa de mais de dois nós:** utilize a streaming replication com o Patroni.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o PostgreSQL é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. Não precisa de configurar os serviços, os checkers e as pastas do PostgreSQL: todo o servidor é protegido tal como está. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do PostgreSQL](/pt-pt/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do PostgreSQL {#postgresql-ha-faq}

### Que versões do PostgreSQL são suportadas pelo SafeKit? {#postgresql-versions}

O SafeKit não depende da versão do PostgreSQL. Inicia o serviço do PostgreSQL e replica o respetivo diretório de dados. Basta introduzir o nome do serviço e o diretório de dados da sua versão.

### Preciso do Patroni, do etcd ou de um proxy? {#postgresql-no-patroni}

Não. O SafeKit fornece o failover, a replicação e o endereço IP virtual com dois servidores. Não há cluster etcd, terceiro nó nem proxy de ligação para instalar.

### Posso proteger vários clusters PostgreSQL nos mesmos servidores? {#postgresql-several-clusters}

Sim. Indique o serviço de cada cluster na lista SERVICES e adicione o diretório de dados de cada cluster às pastas replicadas.

### O SafeKit também pode proteger a aplicação que utiliza o PostgreSQL? {#postgresql-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no PostgreSQL](#postgresql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: PostgreSQL (postgresql.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-pt/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}