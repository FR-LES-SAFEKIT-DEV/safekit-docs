---
title: "Oracle: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade de Oracle com SafeKit: cluster de dois nós com replicação síncrona e failover automático em Windows ou Linux, sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Oracle?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como implementa o SafeKit um cluster de alta disponibilidade para Oracle sem SAN?, Alta disponibilidade nativa do Oracle e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-oracle-high-availability-vs-safekit"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: alta disponibilidade sem perda de dados {#oracle-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

O SafeKit protege o Oracle com um cluster Mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o Oracle no outro servidor. A solução funciona em Windows e Linux.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-pt-pt app="Oracle" guide="/pt-pt/quick-install/safekit-quick-installation-guide-with-oracle/" img="/images/pt-pt/safekit-oracle-1024.svg"  %}}

## Alta disponibilidade nativa do Oracle e SafeKit {#native-oracle-high-availability-vs-safekit}

O Oracle oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Oracle Data Guard | Sim, com um observador (Fast-Start Failover) | 2 servidores + observador | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Sim | 2 servidores + armazenamento partilhado | Armazenamento partilhado; opção da Enterprise Edition  
Oracle Standard Edition High Availability | Sim | 2 servidores + armazenamento partilhado | Armazenamento partilhado (Oracle ASM); Standard Edition 2  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

Oracle e MySQL são marcas registadas da Oracle e/ou das suas afiliadas.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}