---
title: "MariaDB: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Alta disponibilidade do MariaDB com SafeKit: replicação síncrona e failover automático em 2 nós, sem terceiro nó Galera, sem MaxScale e sem SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do MariaDB, Como funciona o módulo mysql.safe para o MariaDB, O que acontece durante um failover do MariaDB, Alta disponibilidade nativa do MariaDB e SafeKit, Quando o SafeKit não é a escolha certa para o MariaDB, Perguntas frequentes sobre alta disponibilidade do MariaDB, Páginas relacionadas"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB: alta disponibilidade sem perda de dados {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o MariaDB com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o MariaDB no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para MariaDB: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-mariadb-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do MariaDB {#what-safekit-protects-mariadb}

O MariaDB é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software MariaDB. Ele replica o **diretório de dados do MariaDB**, que contém:

  * os **bancos de dados** e os tablespaces do InnoDB,
  * o **redo log do InnoDB** e os **logs binários**,
  * no Windows, o arquivo de configuração `my.ini`, que fica na pasta de dados por padrão.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao MariaDB por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Guia de instalação rápida: MariaDB (mysql.safe) ></a>

## Como funciona o módulo mysql.safe para o MariaDB {#mariadb-safe-module}

O MariaDB usa o módulo **mysql.safe**, uma configuração do SafeKit pronta para uso com o MySQL e o MariaDB. Ele existe para Windows e Linux. Você define alguns valores no console web do SafeKit:

| Configuração | Windows | Linux |
|---|---|---|
| Serviços do MariaDB iniciados pelo SafeKit (macro SERVICES) | Informe o nome do seu serviço do MariaDB, `MariaDB` por padrão. | Informe `mariadb`, o nome do serviço systemd do MariaDB. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. | O SafeKit **desativa** a inicialização automática desses serviços no boot. |
| Checker de processos | Informe `mariadbd.exe` (MariaDB 10.5 e posteriores) ou `mysqld.exe`. | Informe `mariadbd` (MariaDB 10.5 e posteriores) ou `mysqld`. |
| Endereço IP virtual | Os clientes e as aplicações se conectam a ele, na porta 3306 por padrão. | Igual ao Windows. |
| Pastas replicadas | Informe a pasta de dados, por exemplo `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` por padrão. |

Para reiniciar outros serviços junto com o MariaDB, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no MariaDB {#mariadb-based-application}

Se a sua aplicação usa o MariaDB, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do MariaDB. O SafeKit os inicia depois do MariaDB, os para antes do MariaDB e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados MariaDB. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `mariadbd` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do MariaDB. A replicação do MariaDB, o MaxScale e o Galera Cluster protegem apenas o MariaDB: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do MariaDB {#mariadb-failover-sequence}

  1. **Operação normal:** o MariaDB é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do MariaDB falhar, o SafeKit primeiro reinicia o MariaDB no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do MariaDB.
  4. **Recuperação:** o MariaDB inicia e o InnoDB executa sua recuperação normal após falha (crash recovery) a partir do redo log. Como o redo log foi replicado de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O MariaDB continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação do MariaDB.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do MariaDB e SafeKit {#native-mariadb-high-availability-vs-safekit}

O MariaDB oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
MariaDB replication + MaxScale | Sim, com o MariaDB MaxScale | 2 servidores + MaxScale | Somente o banco de dados  
MariaDB Galera Cluster | Sim | 3 servidores | Somente o banco de dados; multiprimário  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o MariaDB {#mariadb-safekit-limits}

  * **Você precisa de réplicas de leitura** para distribuir a carga de leitura: use a replicação do MariaDB. Com o SafeKit, o servidor secundário é uma cópia standby que o MariaDB não abre.
  * **Você precisa de mais de dois nós ou de gravações multiprimário:** use o MariaDB Galera Cluster.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o MariaDB é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. Você não configura os serviços, os checkers e as pastas do MariaDB: o servidor inteiro é protegido como está. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do MariaDB](/pt-br/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do MariaDB {#mariadb-ha-faq}

### Por que o MariaDB usa o módulo mysql.safe? {#mariadb-mysql-module}

O MariaDB é compatível com o MySQL e é gerenciado da mesma forma: um serviço, um processo e um diretório de dados. Você só altera no módulo o nome do serviço, o checker e a pasta de dados.

### Preciso de um terceiro servidor ou do MaxScale? {#mariadb-no-third-server}

Não. O Galera Cluster precisa de pelo menos três servidores, e o failover automático com replicação precisa do MaxScale. O SafeKit precisa de dois servidores e fornece ele mesmo o endereço IP virtual.

### O SafeKit também pode proteger a aplicação que usa o MariaDB? {#mariadb-application-protection}

Sim. Veja [Proteger uma aplicação baseada no MariaDB](#mariadb-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: MariaDB (mysql.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Firebird](/pt-br/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}