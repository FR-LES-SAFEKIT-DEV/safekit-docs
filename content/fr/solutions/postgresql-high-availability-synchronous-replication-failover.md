---
title: "Haute disponibilité PostgreSQL sans perte de données"
canonical: "https://safekit.eviden.com/fr/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Haute disponibilité PostgreSQL avec SafeKit : cluster à deux nœuds avec réplication synchrone et basculement automatique sous Windows ou Linux, sans SAN."
category: "solutions"
lang: "fr"
topics: "Haute disponibilité SafeKit : principaux avantages, Comment fonctionne le cluster mirror SafeKit pour PostgreSQL ?, Limitations de la haute disponibilité SafeKit, Comparaison : SafeKit vs autres solutions de clustering, Guide vidéo : configurer un cluster mirror SafeKit, Comment SafeKit met-il en œuvre un cluster de haute disponibilité pour PostgreSQL sans SAN ?, Haute disponibilité native et SafeKit pour PostgreSQL"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 32 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous"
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

# Haute disponibilité PostgreSQL sans perte de données {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit protège PostgreSQL avec un cluster Mirror à deux serveurs utilisant la réplication synchrone et le basculement automatique, sans stockage partagé.

En cas de panne d’un serveur, SafeKit transfère l’adresse IP virtuelle et redémarre PostgreSQL sur l’autre serveur. La solution fonctionne sous Windows et Linux.

</div>

![Haute disponibilité des bases de données avec SafeKit : deux serveurs de bases de données avec réplication synchrone et basculement automatique, applications connectées en dessous](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-fr app="PostgreSQL" guide="/fr/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/fr/safekit-postgresql-1024.svg"  %}}

## Haute disponibilité native et SafeKit pour PostgreSQL {#native-postgresql-high-availability-vs-safekit}

PostgreSQL dispose d’options natives de haute disponibilité. Elles sont le bon choix dans certains cas, par exemple pour obtenir des réplicas lisibles, plus de deux nœuds ou un basculement très court de la base de données. **SafeKit** est plus simple quand vous voulez une seule solution à 2 nœuds qui protège la base de données ou l’application avec ses fichiers, avec toutes les éditions et sans stockage partagé.

Solution | Basculement automatique | Infrastructure minimale | Remarques  
---|---|---|---  
PostgreSQL streaming replication | Non : manuel ou avec un outil externe | 2 serveurs | Base de données uniquement  
Patroni | Oui | 2 serveurs de base de données + cluster etcd à 3 nœuds | Base de données uniquement ; plusieurs composants (Patroni, etcd, proxy)  
SafeKit | Oui | 2 serveurs | Bascule toute l’application : la base de données, les autres services applicatifs et leurs répertoires de données ; toutes les éditions  

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}