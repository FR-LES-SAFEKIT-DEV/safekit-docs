---
title: "Oracle: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do Oracle com SafeKit: replicação síncrona e failover automático em 2 nós para qualquer edição, incluindo SE2, sem RAC, Data Guard ou SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do Oracle, Como funciona o módulo oracle.safe, O que acontece durante um failover do Oracle, Alta disponibilidade nativa do Oracle e SafeKit, Quando o SafeKit não é a escolha certa para o Oracle, Perguntas frequentes sobre alta disponibilidade do Oracle, Páginas relacionadas"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: alta disponibilidade sem perda de dados {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o Oracle com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Oracle no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Oracle: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-oracle-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do Oracle {#what-safekit-protects-oracle}

O Oracle é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software Oracle. Ele replica apenas as pastas que mudam enquanto o banco de dados está em execução:

  * os **datafiles** do seu banco de dados,
  * os **control files**,
  * os **online redo logs**, e os redo logs arquivados se você usar o modo ARCHIVELOG.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao Oracle por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Guia de instalação rápida: Oracle (oracle.safe) ></a>

## Como funciona o módulo oracle.safe {#oracle-safe-module}

O módulo **oracle.safe** é uma configuração do SafeKit pronta para uso com o Oracle. Ele existe para Windows e Linux. Você define alguns valores no console web do SafeKit:

| Configuração | Windows | Linux |
|---|---|---|
| Serviços do Oracle iniciados pelo SafeKit (macro SERVICES) | `OracleService` por padrão. Informe o nome do serviço da sua instância, por exemplo `OracleServiceORCL`. Você pode adicionar o serviço do listener à lista. | `oracle` por padrão. Informe o nome do seu serviço systemd do Oracle, geralmente `dbora`, que inicia o listener e os bancos de dados com `dbstart` e `dbshut`. Se ele não existir, crie-o antes de configurar o módulo. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. | O SafeKit **desativa** a inicialização automática desses serviços no boot. |
| Checker de processos | Monitora o `oracle.exe`. Para monitorar apenas uma instância, adicione o SID dela ao checker. | Monitora os processos em segundo plano do Oracle (`ora_*`). Para monitorar apenas uma instância, adicione o SID dela ao checker. |
| Checker do listener | Opcional (`tnslsnr.exe`), desativado por padrão. | Opcional (`tnslsnr`), desativado por padrão. |
| Endereço IP virtual | Usado pelo listener do Oracle Net (SQL\*Net). Aponte o `tnsnames.ora` ou suas strings de conexão para ele. | Igual ao Windows. |
| Pastas replicadas | Vazias por padrão: você informa as pastas dos datafiles, control files e redo logs. | Igual ao Windows. |

Para reiniciar outros serviços junto com o Oracle, por exemplo o listener, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no Oracle {#oracle-based-application}

Se a sua aplicação usa o Oracle, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do Oracle. O SafeKit os inicia depois do Oracle, os para antes do Oracle e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados Oracle. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `oracle.exe` (Windows) ou `ora_*` (Linux) do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do Oracle. O Data Guard e o RAC protegem apenas o banco de dados: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do Oracle {#oracle-failover-sequence}

  1. **Operação normal:** o Oracle é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nos datafiles, control files e redo logs.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do Oracle falhar, o SafeKit primeiro reinicia o Oracle no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do Oracle.
  4. **Recuperação:** o Oracle abre o banco de dados e executa sua recuperação normal após falha (crash recovery) a partir dos redo logs. Como os redo logs foram replicados de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O Oracle continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação após falha do Oracle.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Oracle e SafeKit {#native-oracle-high-availability-vs-safekit}

O Oracle oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Oracle Data Guard | Sim, com um observador (Fast-Start Failover) | 2 servidores + observador | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sim | 2 servidores + armazenamento compartilhado | Armazenamento compartilhado; opção da Enterprise Edition  
Oracle Standard Edition High Availability | Sim | 2 servidores + armazenamento compartilhado | Armazenamento compartilhado (Oracle ASM); Standard Edition 2  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o Oracle {#oracle-safekit-limits}

  * **Você precisa de um banco de dados standby legível** para relatórios ou backups: use o Oracle Active Data Guard. Com o SafeKit, o servidor secundário é uma cópia standby que o Oracle não abre.
  * **Você precisa de mais de dois nós ou de balanceamento de carga do banco de dados:** use o Oracle RAC.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona, por exemplo o Data Guard.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.
  * **O banco de dados está armazenado no Oracle ASM:** o SafeKit não oferece suporte ao Oracle ASM. Ele replica pastas de arquivos, portanto o banco de dados deve estar armazenado em um sistema de arquivos.

Verifique os termos de licenciamento do Oracle para o servidor secundário. Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/) ou [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): o Oracle é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do Oracle](/pt-br/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Oracle {#oracle-ha-faq}

### O SafeKit funciona com o Oracle Standard Edition 2? {#oracle-se2}

Sim. O SafeKit replica os arquivos do banco de dados, portanto funciona com todas as edições do Oracle. Você não precisa da Enterprise Edition, exigida pelo Data Guard.

### Posso proteger várias instâncias do Oracle nos mesmos servidores? {#oracle-several-instances}

Sim. Liste os serviços de cada instância na macro SERVICES, adicione um checker para cada SID e adicione as pastas de cada banco de dados às pastas replicadas.

### Preciso alterar minha aplicação? {#oracle-application-changes}

Não. A aplicação se conecta ao endereço IP virtual em vez do endereço de um servidor. O banco de dados permanece em suas pastas habituais.

### O SafeKit também pode proteger a aplicação que usa o Oracle? {#oracle-application-protection}

Sim. Veja [Proteger uma aplicação baseada no Oracle](#oracle-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Oracle (oracle.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

Oracle e MySQL são marcas registradas da Oracle e/ou de suas afiliadas.

{{%  insert-safekit-4-buttons-pt-br  %}}