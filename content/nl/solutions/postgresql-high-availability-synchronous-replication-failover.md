---
title: "PostgreSQL: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor PostgreSQL met SafeKit: cluster met twee nodes, synchrone replicatie en automatische failover op Windows of Linux, zonder SAN."
category: "solutions"
lang: "nl"
topics: "SafeKit hoge beschikbaarheid: de belangrijkste voordelen, Hoe werkt het SafeKit mirror-cluster voor PostgreSQL?, Beperkingen SafeKit High Availability, Vergelijking: SafeKit versus andere clusteringoplossingen, Videohandleiding: een SafeKit mirror-cluster configureren, Hoe implementeert SafeKit een cluster met hoge beschikbaarheid voor PostgreSQL zonder SAN?"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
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
schemaApplications: ["PostgreSQL"]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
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

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}