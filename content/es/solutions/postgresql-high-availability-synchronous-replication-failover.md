---
title: "Alta disponibilidad de PostgreSQL sin pérdida de datos"
canonical: "https://safekit.eviden.com/es/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Alta disponibilidad de PostgreSQL con SafeKit: clúster de dos nodos con replicación síncrona y conmutación por error automática en Windows o Linux, sin SAN."
category: "solutions"
lang: "es"
topics: "Alta disponibilidad SafeKit: ventajas principales, ¿Cómo funciona el clúster mirror de SafeKit para PostgreSQL?, Limitaciones de la alta disponibilidad de SafeKit, Comparación: SafeKit frente a otras soluciones de clustering, Guía en vídeo: configurar un clúster mirror SafeKit, ¿Cómo implementa SafeKit un clúster de alta disponibilidad para PostgreSQL sin SAN?, Alta disponibilidad nativa de PostgreSQL y SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}]
schemaApplications: ["PostgreSQL"]
---

# Alta disponibilidad de PostgreSQL sin pérdida de datos {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit protege PostgreSQL con un clúster Mirror de dos servidores mediante replicación síncrona y conmutación por error automática, sin almacenamiento compartido.

Si falla un servidor, SafeKit transfiere la dirección IP virtual y reinicia PostgreSQL en el otro servidor. La solución funciona en Windows y Linux.

</div>

![Alta disponibilidad de bases de datos con SafeKit: dos servidores de bases de datos con replicación síncrona y conmutación automática, aplicaciones conectadas debajo](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-es app="PostgreSQL" guide="/es/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/es/safekit-postgresql-1024.svg"  %}}

## Alta disponibilidad nativa de PostgreSQL y SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL ofrece opciones nativas de alta disponibilidad. Son la opción adecuada en algunos casos, por ejemplo para obtener réplicas legibles, más de dos nodos o una conmutación muy rápida de la base de datos. **SafeKit** es más sencillo cuando se quiere una única solución de 2 nodos que proteja la base de datos o la aplicación junto con sus archivos, con cualquier edición y sin almacenamiento compartido.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
PostgreSQL streaming replication | No: manual o con una herramienta externa | 2 servidores | Solo la base de datos  
Patroni | Sí | 2 servidores de base de datos + clúster etcd de 3 nodos | Solo la base de datos; varios componentes (Patroni, etcd, proxy)  
SafeKit | Sí | 2 servidores | Conmuta toda la aplicación: la base de datos, otros servicios de la aplicación y sus carpetas de datos; todas las ediciones  

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}