---
title: "SQL Server: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade de SQL Server com SafeKit: cluster de dois nós com replicação síncrona e failover automático, para todas as edições, sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Microsoft SQL Server?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como implementa o SafeKit um cluster de alta disponibilidade para Microsoft SQL Server sem SAN?, Alta disponibilidade nativa do SQL Server e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-sqlserver-high-availability-vs-safekit"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server: alta disponibilidade sem perda de dados {#sql-server-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

O SafeKit protege o Microsoft SQL Server com um cluster Mirror de dois servidores que utiliza replicação síncrona e failover automático, sem armazenamento partilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o SQL Server no outro servidor. A solução funciona com todas as edições do SQL Server.

</div>

![Alta disponibilidade de bases de dados com SafeKit: dois servidores de bases de dados com replicação síncrona e failover automático, aplicações ligadas em baixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-pt-pt app="Microsoft SQL Server" guide="/pt-pt/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/" img="/images/pt-pt/safekit-sql-server-6-1024.svg"  %}}

## Alta disponibilidade nativa do SQL Server e SafeKit {#native-sqlserver-high-availability-vs-safekit}

O SQL Server oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
SQL Server Always On availability groups | Sim | 2 servidores + testemunha de quórum | Enterprise Edition (grupos de disponibilidade básicos na Standard Edition: uma base de dados por grupo)  
SQL Server Always On failover cluster instances | Sim | 2 servidores + testemunha de quórum | Armazenamento partilhado  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: a base de dados, outros serviços da aplicação e as respetivas pastas de dados; todas as edições  

Saiba mais: [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](</pt-pt/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

Microsoft e SQL Server são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}