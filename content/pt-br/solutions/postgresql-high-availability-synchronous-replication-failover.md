---
title: "PostgreSQL: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do PostgreSQL com SafeKit: replicação síncrona e failover automático em 2 nós do banco de dados e da aplicação, sem Patroni, etcd ou SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do PostgreSQL, Como funciona o módulo postgresql.safe, O que acontece durante um failover do PostgreSQL, Alta disponibilidade nativa do PostgreSQL e SafeKit, Quando o SafeKit não é a escolha certa para o PostgreSQL, Perguntas frequentes sobre alta disponibilidade do PostgreSQL, Páginas relacionadas"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo"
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

O SafeKit protege o PostgreSQL com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o PostgreSQL no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para PostgreSQL: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-postgresql-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do PostgreSQL {#safekit-mirror-ha-cluster}

O PostgreSQL é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software PostgreSQL. Ele replica o **diretório de dados** do cluster de banco de dados (`PGDATA`), que contém:

  * os **bancos de dados**,
  * o **write-ahead log** (WAL, `pg_wal`),
  * os arquivos de configuração armazenados no diretório de dados (`postgresql.conf`, `pg_hba.conf`).

Se você usar tablespaces fora do diretório de dados, adicione as pastas deles às pastas replicadas.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao PostgreSQL por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Guia de instalação rápida: PostgreSQL (postgresql.safe) ></a>

## Como funciona o módulo postgresql.safe {#postgresql-safe-module}

O módulo **postgresql.safe** é uma configuração do SafeKit pronta para uso com o PostgreSQL. Ele existe para Windows e Linux. Você define alguns valores no console web do SafeKit:

| Configuração | Windows | Linux |
|---|---|---|
| Serviços do PostgreSQL iniciados pelo SafeKit (macro SERVICES) | `postgresql-9.5` por padrão. Informe o nome do seu serviço, por exemplo `postgresql-x64-16`. | `postgresql` por padrão. Informe o nome do seu serviço systemd se ele for diferente. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. | O SafeKit **desativa** a inicialização automática desses serviços no boot. |
| Checker de processos | Monitora o `pg_ctl.exe`. | Monitora o estado do serviço systemd `postgresql`. |
| Endereço IP virtual | Os clientes e as aplicações se conectam a ele, na porta 5432 por padrão. | Igual ao Windows. |
| Pastas replicadas | O diretório de dados, definido na macro POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` por padrão; altere-o de acordo com sua versão). `pg_stat_tmp` e `postmaster.pid` não são replicados. | `/var/lib/pgsql/data` por padrão (família Red Hat). `pg_stat_tmp` não é replicado. No Debian e no Ubuntu, informe `/var/lib/postgresql/<version>/main` e adicione `/etc/postgresql/<version>/main`, que contém a configuração. |
| Parada forçada | Se o serviço não parar, o `stop_prim` remove o arquivo `postmaster.pid` e para os processos `postgres` restantes. | Parada padrão do serviço. |

Para reiniciar outros serviços junto com o PostgreSQL, por exemplo o pgBouncer, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no PostgreSQL {#postgresql-based-application}

Se a sua aplicação usa o PostgreSQL, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do PostgreSQL. O SafeKit os inicia depois do PostgreSQL, os para antes do PostgreSQL e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados PostgreSQL. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `pg_ctl.exe` (Windows) ou o checker do serviço `postgresql` (Linux) do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do PostgreSQL. A streaming replication e o Patroni protegem apenas o PostgreSQL: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do PostgreSQL {#safekit-mirror-cluster}

  1. **Operação normal:** o PostgreSQL é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do PostgreSQL falhar, o SafeKit primeiro reinicia o PostgreSQL no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do PostgreSQL.
  4. **Recuperação:** o PostgreSQL inicia e reproduz o write-ahead log, como após uma queda de energia. Como o WAL foi replicado de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O PostgreSQL continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação do PostgreSQL.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do PostgreSQL e SafeKit {#native-postgresql-high-availability-vs-safekit}

O PostgreSQL oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
PostgreSQL streaming replication | Não: manual ou com uma ferramenta externa | 2 servidores | Somente o banco de dados  
Patroni | Sim | 2 servidores de banco de dados + cluster etcd de 3 nós | Somente o banco de dados; vários componentes (Patroni, etcd, proxy)  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o PostgreSQL {#safekit-ha-limitations}

  * **Você precisa de um standby legível** (hot standby) para relatórios: use a streaming replication do PostgreSQL. Com o SafeKit, o servidor secundário é uma cópia standby que o PostgreSQL não abre.
  * **Você precisa de mais de dois nós:** use a streaming replication com o Patroni.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o PostgreSQL é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. Você não configura os serviços, os checkers e as pastas do PostgreSQL: o servidor inteiro é protegido como está. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do PostgreSQL](/pt-br/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do PostgreSQL {#postgresql-ha-faq}

### Quais versões do PostgreSQL o SafeKit suporta? {#postgresql-versions}

O SafeKit não depende da versão do PostgreSQL. Ele inicia o serviço do PostgreSQL e replica o diretório de dados dele. Você informa o nome do serviço e o diretório de dados da sua versão.

### Preciso do Patroni, do etcd ou de um proxy? {#postgresql-no-patroni}

Não. O SafeKit fornece o failover, a replicação e o endereço IP virtual com dois servidores. Não há cluster etcd, terceiro nó nem proxy de conexão para instalar.

### Posso proteger vários clusters do PostgreSQL nos mesmos servidores? {#postgresql-several-clusters}

Sim. Informe o serviço de cada cluster na lista SERVICES e adicione o diretório de dados de cada cluster às pastas replicadas.

### O SafeKit também pode proteger a aplicação que usa o PostgreSQL? {#postgresql-application-protection}

Sim. Veja [Proteger uma aplicação baseada no PostgreSQL](#postgresql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: PostgreSQL (postgresql.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-br/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}