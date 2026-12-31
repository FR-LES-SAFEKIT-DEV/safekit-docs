---
title: "Actief-actief cluster met realtime replicatie"
canonical: "https://safekit.eviden.com/nl/architectures/active-active-cluster-real-time-replication/"
description: "Active-active SafeKit-cluster: twee servers maken een back-up van elkaar met verschillende mirror-modules, synchrone replicatie en wederzijdse failover."
category: "architectures"
lang: "nl"
topics: "Hoe werkt een actief-actief cluster met realtime replicatie?"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "Actief-actiefcluster met SafeKit: twee servers draaien elk hun eigen applicatie, met realtime replicatie en wederzijdse failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Actief-actief cluster met realtime replicatie {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

Actief-actief SafeKit-cluster: twee servers vormen elkaars back-up met meerdere mirror-modules, synchrone replicatie en wederzijdse failover op Windows en Linux.

</div>

![Actief-actiefcluster met SafeKit: twee servers draaien elk hun eigen applicatie, met realtime replicatie en wederzijdse failover](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## Hoe werkt een actief-actief cluster met realtime replicatie? {#how-the-active-active-cluster-with-real-time-replication-works}

### Actief-actief-cluster met realtime-replicatie {#active--active-cluster-with-real-time-replication}

Twee servers voeren applicaties uit en fungeren als back-up voor elkaar. Dit wordt wederzijdse failover genoemd: elke server is de back-up van de andere server. Elke applicatie gebruikt zijn eigen gerepliceerde bestandsmappen.


![SafeKit actief-actiefcluster met realtime replicatie](/images/en/safekit-mirror-mirror-300-1.png "w:300")


Als één server uitvalt in een actief-actief cluster, worden alle toepassingen uitgevoerd op de resterende server. Wanneer de uitgevallen server opnieuw wordt opgestart, keert elke toepassing terug naar de standaard primaire server.

### Hoe werkt het? {#how-it-works}

Om een actief-actief cluster met SafeKit te configureren, implementeert u eenvoudigweg twee mirror-modules met realtime replicatie. Elke mirror-module heeft zijn eigen configuratie: een virtueel IP-adres, realtime gerepliceerde mappen en herstartscripts.

Opmerkingen:

  * Beide applicaties (Appli1 en Appli2) moeten op elke server worden geïnstalleerd voor applicatie-failover.
  * Deze architectuur is niet beperkt tot twee toepassingen. U kunt tot 25 applicatiemodules op dezelfde twee servers implementeren.
  * Elke mirror-module heeft een eigen virtueel IP-adres, eigen gerepliceerde bestandsmappen en eigen herstelscripts.


### Waarom is een actief-actief cluster bijzonder geschikt voor virtuele machines en containers? {#why-active-active-suits-virtual-machines-and-containers}

Een actief-actief cluster is bijzonder geschikt voor applicaties die draaien in Hyper-V- of KVM-virtuele machines, of in Docker- of Podman-containers. Na een failover draaien alle applicaties op dezelfde server. Omdat elke applicatie geïsoleerd is in haar eigen virtuele machine of container, kunnen de applicaties elkaar niet hinderen: geen conflicten in poorten, bestanden, bibliotheken, versies of systeeminstellingen.

SafeKit-oplossingen voor deze omgevingen:

  * [Hoge beschikbaarheid voor Hyper-V](</nl/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Hoge beschikbaarheid voor KVM](</nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Hoge beschikbaarheid voor Docker](</nl/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Hoge beschikbaarheid voor Podman](</nl/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### Voorbeeld van een actief-actief cluster {#example-of-an-active-active-cluster}

De [Hyper-V](</nl/solutions/hyper-v-replication-automatic-failover-load-balancing/>) of [KVM](</nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)-oplossing is een voorbeeld van een actief-actief cluster. Deze oplossing biedt replicatie, automatische failover en load balancing van virtuele machines. In dit cluster repliceren N mirror-modules N virtuele machines tussen twee fysieke servers.

In deze configuratie repliceert elke mirror-module een volledige virtuele machine en start deze opnieuw op als er een storing optreedt.

Dit type module heeft geen virtueel IP-adres nodig. Wanneer de virtuele machine opnieuw wordt opgestart op de andere server, wordt het eigen IP-adres automatisch mee verplaatst.

In deze architectuur wordt de bedrijfskritische toepassing binnen een virtuele machine geïnstalleerd.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}