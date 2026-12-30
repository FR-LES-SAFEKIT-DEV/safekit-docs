---
title: "Oracle: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do Oracle com SafeKit: cluster de dois nós com replicação síncrona e failover automático no Windows ou Linux, sem SAN."
category: "solutions"
lang: "pt-br"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Oracle?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como o SafeKit implementa um cluster de alta disponibilidade para Oracle sem SAN?, Alta disponibilidade nativa do Oracle e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-oracle-high-availability-vs-safekit"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: alta disponibilidade sem perda de dados {#oracle-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

O SafeKit protege o Oracle com um cluster Mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Oracle no outro servidor. A solução funciona no Windows e no Linux.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-pt-br app="Oracle" guide="/pt-br/quick-install/safekit-quick-installation-guide-with-oracle/" img="/images/pt-br/safekit-oracle-1024.svg"  %}}

## Alta disponibilidade nativa do Oracle e SafeKit {#native-oracle-high-availability-vs-safekit}

O Oracle oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Oracle Data Guard | Sim, com um observador (Fast-Start Failover) | 2 servidores + observador | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sim | 2 servidores + armazenamento compartilhado | Armazenamento compartilhado; opção da Enterprise Edition  
Oracle Standard Edition High Availability | Sim | 2 servidores + armazenamento compartilhado | Armazenamento compartilhado (Oracle ASM); Standard Edition 2  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

Oracle e MySQL são marcas registradas da Oracle e/ou de suas afiliadas.

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}