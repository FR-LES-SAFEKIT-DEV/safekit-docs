---
title: "N-1-redundantie: één back-up voor N servers"
canonical: "https://safekit.eviden.com/nl/architectures/n-1-redundancy/"
description: "N-1-redundantie met SafeKit: N applicaties op N+1 servers delen één back-upserver, met realtime replicatie en automatische failover, zonder SAN."
category: "architectures"
lang: "nl"
topics: "Hoge beschikbaarheid met gegevensreplicatie en applicatie-failover van N servers naar 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 52 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "N-1-redundantie met SafeKit: drie primaire servers repliceren hun applicaties naar één back-upserver"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# N-1-redundantie: één back-up voor N servers {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

N-1-redundantie met SafeKit: N applicaties op N+1 servers delen één back-upserver, met realtime replicatie en automatische failover, zonder SAN.

</div>

![N-1-redundantie met SafeKit: drie primaire servers repliceren hun applicaties naar één back-upserver](/images/en/safekit-n-1-redundancy.webp)

</div>

## Hoge beschikbaarheid met gegevensreplicatie en applicatie-failover van N servers naar 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### N-1-redundantie {#n-1-redundancy}


![N-1-redundantiecluster met SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### Hoe werkt N-1-redundantie? {#how-the-n-1-redundancy-works}

SafeKit biedt een eenvoudig N-1-redundantiecluster: N applicaties draaien op N primaire servers en een enkele back-upserver neemt het over in geval van een storing. In een SafeKit N-1-redundantiecluster werkt elke applicatie op zijn eigen gerepliceerde mappen.

In tegenstelling tot een [actief-actief cluster](</nl/architectures/active-active-cluster-real-time-replication/>) hoeft de back-upserver bij het uitvallen van een primaire server geen dubbele werklast te verwerken.

Hierbij wordt ervan uitgegaan dat slechts één primaire server tegelijkertijd uitvalt in het N-1-redundantiecluster. De oplossing kan ook meerdere primaire serverstoringen tegelijkertijd afhandelen. In dit geval voert de enige back-upserver de gecombineerde werklast van alle uitgevallen servers uit.

### Hoe implementeert u N-1-redundantie? {#how-to-implement-n-1-redundancy}

Om een SafeKit N-1-redundantiecluster te configureren, hoeft u alleen maar N mirror-modules op N+1 servers te implementeren.

Opmerkingen:

  * Alle applicaties (Appli1, Appli2, Appli3) moeten op de back-upserver worden geïnstalleerd voor applicatie-failover.
  * Elke mirror-module heeft zijn eigen virtuele IP-adres, zijn eigen gerepliceerde bestandsmappen en zijn eigen herstelscripts.



### Waarom is N-1-redundantie bijzonder geschikt voor virtuele machines en containers? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

N-1-redundantie is bijzonder geschikt voor applicaties die draaien in Hyper-V- of KVM-virtuele machines, of in Docker- of Podman-containers. Na een failover draaien applicaties van verschillende primaire servers op dezelfde back-upserver. Omdat elke applicatie geïsoleerd is in haar eigen virtuele machine of container, kunnen de applicaties elkaar niet hinderen: geen conflicten in poorten, bestanden, bibliotheken, versies of systeeminstellingen.

SafeKit-oplossingen voor deze omgevingen:

  * [Hoge beschikbaarheid voor Hyper-V](</nl/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Hoge beschikbaarheid voor KVM](</nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Hoge beschikbaarheid voor Docker](</nl/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Hoge beschikbaarheid voor Podman](</nl/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}