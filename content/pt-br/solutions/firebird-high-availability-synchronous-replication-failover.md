---
title: "Firebird: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do Firebird com SafeKit: replicação síncrona e failover automático em 2 nós do servidor e dos bancos de dados no Windows ou Linux, sem SAN."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do Firebird, Como funciona o módulo firebird.safe, O que acontece durante um failover do Firebird, Alta disponibilidade nativa do Firebird e SafeKit, Quando o SafeKit não é a escolha certa para o Firebird, Perguntas frequentes sobre alta disponibilidade do Firebird, Páginas relacionadas"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird: alta disponibilidade sem perda de dados {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o Firebird com um cluster mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Firebird no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Firebird: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-br/safekit-firebird-1024.svg "w:512")

## O que o SafeKit protege em uma implantação do Firebird {#what-safekit-protects-firebird}

O Firebird é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software Firebird. Ele replica as pastas que contêm:

  * seus **arquivos de banco de dados** (`.fdb`),
  * os arquivos de configuração que você altera, por exemplo `databases.conf`, se você adicionar a pasta deles.

Um banco de dados Firebird é um único arquivo que muda a cada gravação. O SafeKit replica cada gravação de forma síncrona, em nível de byte.

A replicação é síncrona e em nível de byte. Uma gravação só é confirmada quando está nos dois servidores, portanto uma transação com commit nunca é perdida (RPO = 0).

Os clientes se conectam ao Firebird por meio de um **endereço IP virtual**. Após um failover, eles se reconectam ao mesmo endereço, sem nenhuma alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Guia de instalação rápida: Firebird (firebird.safe) ></a>

## Como funciona o módulo firebird.safe {#firebird-safe-module}

O módulo **firebird.safe** é uma configuração do SafeKit pronta para uso com o Firebird. Ele existe para Windows e Linux. Você define alguns valores no console web do SafeKit:

| Configuração | Windows | Linux |
|---|---|---|
| Serviços do Firebird iniciados pelo SafeKit (macro SERVICES) | `Firebird Server - DefaultInstance` por padrão. | `firebird` por padrão. Informe o nome do seu serviço systemd se ele for diferente. |
| Inicialização automática no boot | O SafeKit define esses serviços como **Manual**. | O SafeKit **desativa** a inicialização automática desses serviços no boot. |
| Checker de processos | Monitora o `firebird.exe`. | Monitora o `firebird`. |
| Endereço IP virtual | Os clientes e as aplicações se conectam a ele, na porta 3050 por padrão. | Igual ao Windows. |
| Pastas replicadas | Por padrão, a pasta do banco de dados de exemplo do Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Substitua-a pelas pastas dos seus bancos de dados. | `/opt/firebird/examples/empbuild` por padrão. Substitua-a pelas pastas dos seus bancos de dados. |

Para reiniciar outros serviços junto com o Firebird, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: eles iniciam os serviços na ordem da lista SERVICES e os param na ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e registra o erro no log. Você não precisa escrever scripts. Se precisar de uma sequência específica de inicialização ou de desligamento, você pode personalizar `start_prim` e `stop_prim` pelo console web.

### Proteger uma aplicação baseada no Firebird {#firebird-based-application}

Se a sua aplicação usa o Firebird, o SafeKit pode proteger a aplicação inteira, não apenas o banco de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do Firebird. O SafeKit os inicia depois do Firebird, os para antes do Firebird e faz o failover deles junto com o banco de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (arquivos, configuração, documentos) às pastas replicadas, além das pastas do banco de dados Firebird. O SafeKit as replica de forma síncrona, como o banco de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `firebird` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que você escreve para testar a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP. Quando um checker detecta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Essa é uma diferença real em relação às soluções nativas do Firebird. A replicação do Firebird protege apenas o banco de dados e não tem failover automático: os servidores de aplicação, seus serviços e seus arquivos precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do Firebird {#firebird-failover-sequence}

  1. **Operação normal:** o Firebird é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se um processo do Firebird falhar, o SafeKit primeiro reinicia o Firebird no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do Firebird.
  4. **Recuperação:** o Firebird inicia e abre os bancos de dados. Como cada gravação foi replicada de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O Firebird continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização e de recuperação do Firebird.

Para detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Firebird e SafeKit {#native-firebird-high-availability-vs-safekit}

O Firebird oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Firebird replication | Não: manual ou com uma ferramenta externa | 2 servidores | Somente o banco de dados; síncrona ou assíncrona (Firebird 4 e posteriores)  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o Firebird {#firebird-safekit-limits}

  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **O banco de dados é muito grande:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Uma alternativa é a alta disponibilidade no nível da VM com o módulo [hyperv.safe](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o Firebird é instalado apenas uma vez, em uma máquina virtual, e o SafeKit replica a máquina virtual inteira e faz o failover dela. Você não configura os serviços, os checkers e as pastas do Firebird: o servidor inteiro é protegido como está. O failover demora mais, porque toda a máquina virtual é reiniciada.

Veja todos os limites no [guia de instalação rápida do Firebird](/pt-br/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Firebird {#firebird-ha-faq}

### Quais versões do Firebird o SafeKit suporta? {#firebird-versions}

O SafeKit não depende da versão do Firebird. Ele inicia o serviço do Firebird e replica os arquivos de banco de dados. Os valores padrão do módulo são para o Firebird 3.0: altere o nome do serviço e as pastas de acordo com sua versão.

### A replicação do Firebird oferece failover automático? {#firebird-native-failover}

Não. O Firebird 4 e posteriores replicam o banco de dados, mas a troca para a réplica é manual ou precisa de uma ferramenta externa. O SafeKit adiciona o failover automático, o endereço IP virtual e a replicação da aplicação.

### O SafeKit também pode proteger a aplicação que usa o Firebird? {#firebird-application-protection}

Sim. Veja [Proteger uma aplicação baseada no Firebird](#firebird-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Firebird (firebird.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-br/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}