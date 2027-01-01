---
title: "MySQL: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do MySQL com SafeKit: replicação síncrona e failover automático em 2 nós para Community ou Enterprise, sem InnoDB Cluster ou SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do MySQL, Como funciona o módulo mysql.safe, O que acontece durante um failover do MySQL, Alta disponibilidade nativa do MySQL e SafeKit, Quando o SafeKit não é a escolha certa para o MySQL, Perguntas frequentes sobre alta disponibilidade do MySQL, Páginas relacionadas"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# MySQL: alta disponibilidade sem perda de dados {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o MySQL com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o MySQL no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para MySQL: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-mysql-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do MySQL {#what-safekit-protects-mysql}

O MySQL é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software MySQL. Ele replica o **diretório de dados do MySQL**, que contém:

  * os **bancos de dados** e os tablespaces do InnoDB,
  * os **redo logs do InnoDB** e os **logs binários**,
  * no Windows, o arquivo de configuração `my.ini`, que fica na mesma pasta por padrão.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao MySQL por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Guia de instalação rápida: MySQL (mysql.safe) ></a>

## Como funciona o módulo mysql.safe {#mysql-safe-module}

O módulo **mysql.safe** é uma configuração do SafeKit pronta para uso com o MySQL. Ele existe para Windows e Linux. Você define alguns valores no console web do SafeKit:

| Configuração | Windows | Linux |
|---|---|---|
| Serviços do MySQL iniciados pelo SafeKit (macro SERVICES) | `mysql` por padrão. Informe o nome do seu serviço, por exemplo `MySQL80`. | `mysqld` por padrão (família Red Hat). No Debian e no Ubuntu, o serviço é `mysql`. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. | O SafeKit **desativa** a inicialização automática desses serviços no boot. |
| Checker de processos | Monitora o `mysqld.exe`. | Monitora o `mysqld`. |
| Endereço IP virtual | Os clientes e as aplicações se conectam a ele, na porta 3306 por padrão. | Igual ao Windows. |
| Pastas replicadas | `C:\ProgramData\MySQL\MySQL Server 5.7` por padrão. Altere-a de acordo com sua versão, por exemplo `MySQL Server 8.0`. | `/var/lib/mysql` por padrão. |

Para reiniciar outros serviços junto com o MySQL, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no MySQL {#mysql-based-application}

Se a sua aplicação usa o MySQL, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do MySQL. O SafeKit os inicia depois do MySQL, os para antes do MySQL e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados MySQL. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `mysqld` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do MySQL. A replicação do MySQL e o InnoDB Cluster protegem apenas o MySQL: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do MySQL {#mysql-failover-sequence}

  1. **Operação normal:** o MySQL é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do MySQL falhar, o SafeKit primeiro reinicia o MySQL no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do MySQL.
  4. **Recuperação:** o MySQL inicia e o InnoDB executa sua recuperação normal após falha (crash recovery) a partir dos redo logs. Como os redo logs foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O MySQL continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação do MySQL.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do MySQL e SafeKit {#native-mysql-high-availability-vs-safekit}

O MySQL oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
MySQL replication | Não: manual ou com uma ferramenta externa | 2 servidores | Somente o banco de dados  
MySQL InnoDB Cluster | Sim | 3 servidores | Somente o banco de dados  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o MySQL {#mysql-safekit-limits}

  * **Você precisa de réplicas de leitura** para distribuir a carga de leitura: use a replicação do MySQL. Com o SafeKit, o servidor secundário é uma cópia standby que o MySQL não abre.
  * **Você precisa de mais de dois nós ou de gravações multiprimário:** use o MySQL InnoDB Cluster.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Se você usa o MySQL Enterprise Edition, verifique os termos de licenciamento da Oracle para o servidor secundário. Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o MySQL é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. Você não configura os serviços, os checkers e as pastas do MySQL: o servidor inteiro é protegido como está. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do MySQL](/pt-br/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do MySQL {#mysql-ha-faq}

### O SafeKit funciona com o MySQL Community Edition? {#mysql-community}

Sim. O SafeKit replica os arquivos dos bancos de dados, portanto funciona com o MySQL Community Edition e com o MySQL Enterprise Edition.

### Preciso de um terceiro servidor? {#mysql-no-third-server}

Não. O InnoDB Cluster precisa de pelo menos três servidores. O SafeKit precisa de dois servidores, sem testemunha.

### O SafeKit também funciona com o MariaDB? {#mysql-mariadb}

Sim. O mesmo módulo mysql.safe protege o MariaDB. Veja [Alta disponibilidade do MariaDB](/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### O SafeKit também pode proteger a aplicação que usa o MySQL? {#mysql-application-protection}

Sim. Veja [Proteger uma aplicação baseada no MySQL](#mysql-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: MySQL (mysql.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Firebird](/pt-br/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

Oracle e MySQL são marcas registradas da Oracle e/ou de suas afiliadas.

{{%  insert-safekit-4-buttons-pt-br  %}}