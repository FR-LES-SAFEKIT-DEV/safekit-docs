---
title: "SQL Server: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidade do SQL Server com SafeKit: cluster de dois nós com replicação síncrona e failover automático, para todas as edições, sem SAN."
category: "solutions"
lang: "pt-br"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Microsoft SQL Server?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como o SafeKit implementa um cluster de alta disponibilidade para Microsoft SQL Server sem SAN?, Alta disponibilidade nativa do SQL Server e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-sqlserver-high-availability-vs-safekit"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server: alta disponibilidade sem perda de dados {#sql-server-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

O SafeKit protege o Microsoft SQL Server com um cluster Mirror de dois servidores usando replicação síncrona e failover automático, sem armazenamento compartilhado.

Se um servidor falhar, o SafeKit transfere o endereço IP virtual e reinicia o SQL Server no outro servidor. A solução funciona com todas as edições do SQL Server.

</div>

![Alta disponibilidade de bancos de dados com SafeKit: dois servidores de banco de dados com replicação síncrona e failover automático, aplicações conectadas abaixo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-pt-br app="Microsoft SQL Server" guide="/pt-br/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/" img="/images/pt-br/safekit-sql-server-6-1024.svg"  %}}

## Alta disponibilidade nativa do SQL Server e SafeKit {#native-sqlserver-high-availability-vs-safekit}

O SQL Server oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
SQL Server Always On availability groups | Sim | 2 servidores + testemunha de quórum | Enterprise Edition (grupos de disponibilidade básicos na Standard Edition: um banco de dados por grupo)  
SQL Server Always On failover cluster instances | Sim | 2 servidores + testemunha de quórum | Armazenamento compartilhado  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: o banco de dados, outros serviços da aplicação e suas pastas de dados; todas as edições  

Saiba mais: [SafeKit, uma alternativa ao Always On para SQL Server Express e Standard](</pt-br/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

Microsoft e SQL Server são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}