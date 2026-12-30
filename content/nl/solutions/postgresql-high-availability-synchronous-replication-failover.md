---
title: "PostgreSQL: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor PostgreSQL met SafeKit: cluster met twee nodes, synchrone replicatie en automatische failover op Windows of Linux, zonder SAN."
category: "solutions"
lang: "nl"
topics: "SafeKit hoge beschikbaarheid: de belangrijkste voordelen, Hoe werkt het SafeKit mirror-cluster voor PostgreSQL?, Beperkingen van de hoge beschikbaarheid van SafeKit, Vergelijking: SafeKit versus andere clusteringoplossingen, Videohandleiding: een SafeKit mirror-cluster configureren, Hoe implementeert SafeKit een cluster met hoge beschikbaarheid voor PostgreSQL zonder SAN?, Native hoge beschikbaarheid voor PostgreSQL en SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder"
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

# PostgreSQL: hoge beschikbaarheid zonder dataverlies {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit beschermt PostgreSQL met een Mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start PostgreSQL opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-nl app="PostgreSQL" guide="/nl/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/nl/safekit-postgresql-1024.svg"  %}}

## Native hoge beschikbaarheid voor PostgreSQL en SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
PostgreSQL streaming replication | Nee: handmatig of met een externe tool | 2 servers | Alleen de database  
Patroni | Ja | 2 databaseservers + etcd-cluster met 3 nodes | Alleen de database; meerdere componenten (Patroni, etcd, proxy)  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}