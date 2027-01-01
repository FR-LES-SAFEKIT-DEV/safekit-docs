---
title: "Firebird: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do Firebird com o SafeKit: replicação síncrona e failover automático em 2 nós do servidor e das bases de dados, em Windows ou Linux, sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do Firebird, Como funciona o módulo firebird.safe, O que acontece durante um failover do Firebird, Alta disponibilidade nativa do Firebird e SafeKit, Quando o SafeKit não é a escolha certa para o Firebird, Perguntas frequentes sobre alta disponibilidade do Firebird, Páginas relacionadas"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird: alta disponibilidade sem perda de dados {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

O SafeKit protege o Firebird com um cluster mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Firebird no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![Cluster mirror SafeKit para Firebird: IP virtual, failover automático, failback automático e replicação em tempo real](/images/pt-pt/safekit-firebird-1024.svg "w:512")

## O que o SafeKit protege numa implementação do Firebird {#what-safekit-protects-firebird}

O Firebird é instalado nos dois servidores, da mesma forma. O SafeKit não replica o software Firebird. Replica as pastas que contêm:

  * os seus **ficheiros de base de dados** (`.fdb`),
  * os ficheiros de configuração que alterar, por exemplo `databases.conf`, se adicionar a respetiva pasta.

Uma base de dados Firebird é um único ficheiro que muda a cada escrita. O SafeKit replica cada escrita de forma síncrona, ao nível do byte.

A replicação é síncrona e ao nível do byte. Uma escrita só é confirmada quando está nos dois servidores, pelo que uma transação com commit nunca é perdida (RPO = 0).

Os clientes ligam-se ao Firebird através de um **endereço IP virtual**. Após um failover, voltam a ligar-se ao mesmo endereço, sem qualquer alteração do lado do cliente.

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Guia de instalação rápida: Firebird (firebird.safe) ></a>

## Como funciona o módulo firebird.safe {#firebird-safe-module}

O módulo **firebird.safe** é uma configuração do SafeKit pronta a utilizar com o Firebird. Existe para Windows e Linux. Basta definir alguns valores na consola web do SafeKit:

| Definição | Windows | Linux |
|---|---|---|
| Serviços do Firebird iniciados pelo SafeKit (macro SERVICES) | `Firebird Server - DefaultInstance` por predefinição. | `firebird` por predefinição. Introduza o nome do seu serviço systemd, se for diferente. |
| Início automático no arranque | O SafeKit define estes serviços como **Manual**. | O SafeKit **desativa** o início automático destes serviços no arranque. |
| Checker de processos | Monitoriza o `firebird.exe`. | Monitoriza o `firebird`. |
| Endereço IP virtual | Os clientes e as aplicações ligam-se a este endereço, por predefinição na porta 3050. | Igual ao Windows. |
| Pastas replicadas | Por predefinição, a pasta da base de dados de exemplo do Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Substitua-a pelas pastas das suas bases de dados. | `/opt/firebird/examples/empbuild` por predefinição. Substitua-a pelas pastas das suas bases de dados. |

Para reiniciar outros serviços juntamente com o Firebird, adicione-os à lista SERVICES.

Os scripts `start_prim` e `stop_prim` do módulo são genéricos: iniciam os serviços pela ordem da lista SERVICES e param-nos pela ordem inversa. Se um serviço não iniciar, o SafeKit para o módulo e regista o erro. Não precisa de escrever scripts. Se precisar de uma sequência específica de arranque ou de encerramento, pode personalizar `start_prim` e `stop_prim` a partir da consola web.

### Proteger uma aplicação baseada no Firebird {#firebird-based-application}

Se a sua aplicação utiliza o Firebird, o SafeKit pode proteger toda a aplicação, e não apenas a base de dados:

  * **Serviços da aplicação:** adicione os serviços da sua aplicação à lista SERVICES, depois dos serviços do Firebird. O SafeKit inicia-os depois do Firebird, para-os antes do Firebird e faz o failover dos mesmos juntamente com a base de dados.
  * **Pastas da aplicação:** adicione as pastas da sua aplicação (ficheiros, configuração, documentos) às pastas replicadas, além das pastas da base de dados Firebird. O SafeKit replica-as de forma síncrona, tal como a base de dados.
  * **Checkers da aplicação:** adicione um checker de processos para cada processo da sua aplicação, como o checker `firebird` do módulo. Para um teste mais completo, adicione um checker TCP na porta da sua aplicação ou um checker personalizado: um script que escreve para testar a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP. Quando um checker deteta uma falha, o SafeKit reinicia a aplicação no mesmo servidor ou faz o failover para o outro servidor.

Esta é uma diferença real em relação às soluções nativas do Firebird. A replicação do Firebird protege apenas a base de dados e não tem failover automático: os servidores aplicacionais, os respetivos serviços e ficheiros precisam de outra solução de alta disponibilidade.

## O que acontece durante um failover do Firebird {#firebird-failover-sequence}

  1. **Funcionamento normal:** o Firebird é executado no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nas pastas replicadas.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se um processo do Firebird falhar, o SafeKit começa por reiniciar o Firebird no mesmo servidor.
  3. **Failover:** o servidor secundário assume o endereço IP virtual e inicia os serviços do Firebird.
  4. **Recuperação:** o Firebird arranca e abre as bases de dados. Como cada escrita foi replicada de forma síncrona, todas as transações com commit estão presentes.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. O Firebird continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque e de recuperação do Firebird.

Para mais detalhes sobre replicação, heartbeats e proteção contra split-brain, consulte a [arquitetura de cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Alta disponibilidade nativa do Firebird e SafeKit {#native-firebird-high-availability-vs-safekit}

O Firebird oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Firebird replication | Não: manual ou com uma ferramenta externa | 2 servidores | Apenas a base de dados; síncrona ou assíncrona (Firebird 4 e posteriores)  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

## Quando o SafeKit não é a escolha certa para o Firebird {#firebird-safekit-limits}

  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **A base de dados é muito grande:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Uma alternativa é a alta disponibilidade ao nível da VM com o módulo [hyperv.safe](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) ou [kvm.safe](/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): o Firebird é instalado apenas uma vez, numa máquina virtual, e o SafeKit replica toda a máquina virtual e faz o failover da mesma. Não precisa de configurar os serviços, os checkers e as pastas do Firebird: todo o servidor é protegido tal como está. O failover demora mais tempo, porque toda a máquina virtual é reiniciada.

Consulte todos os limites no [guia de instalação rápida do Firebird](/pt-pt/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Firebird {#firebird-ha-faq}

### Que versões do Firebird são suportadas pelo SafeKit? {#firebird-versions}

O SafeKit não depende da versão do Firebird. Inicia o serviço do Firebird e replica os ficheiros de base de dados. Os valores predefinidos do módulo destinam-se ao Firebird 3.0: altere o nome do serviço e as pastas de acordo com a sua versão.

### A replicação do Firebird oferece failover automático? {#firebird-native-failover}

Não. O Firebird 4 e as versões posteriores replicam a base de dados, mas a mudança para a réplica é manual ou exige uma ferramenta externa. O SafeKit acrescenta o failover automático, o endereço IP virtual e a replicação da aplicação.

### O SafeKit também pode proteger a aplicação que utiliza o Firebird? {#firebird-application-protection}

Sim. Consulte [Proteger uma aplicação baseada no Firebird](#firebird-based-application).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Firebird (firebird.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do MariaDB](/pt-pt/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}