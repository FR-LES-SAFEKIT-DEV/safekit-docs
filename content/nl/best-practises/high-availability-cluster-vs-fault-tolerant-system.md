---
title: "SafeKit versus Stratus: HA-cluster of fouttolerante server?"
canonical: "https://safekit.eviden.com/nl/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit versus Stratus ftServer, everRun en ztC: HA-cluster of fouttolerantie? Vergelijk RTO, softwarefouten, upgrades, locaties en kosten."
category: "best-practises"
lang: "nl"
topics: "Snel antwoord: SafeKit versus Stratus, Inhoudsopgave, Wat is het verschil tussen hoge beschikbaarheid en fouttolerantie?, De fouttolerante productlijn Stratus, Voor- en nadelen: SafeKit vs. Stratus vs. VMware FT, Wanneer kiest u voor Stratus en wanneer voor SafeKit, Veelgestelde vragen: SafeKit versus Stratus en fouttolerantie, Bronnen"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit een alternatief voor Stratus everRun?", "answer": "**Ja, voor toepassingen die opnieuw kunnen worden opgestart.** Beide draaien op twee standaardservers. everRun beschermt complete virtuele machines op zijn eigen KVM-gebaseerde host, met een HA-niveau en een fouttolerante (FT) niveau. SafeKit draait op uw bestaande Windows- of Linux-servers, VM's of cloudinstanties en beschermt ofwel de toepassing of de VM, met realtime replicatie en automatische failover in ongeveer één minuut."}, {"question": "Beschermt fouttolerantie tegen softwarefouten?", "answer": "**Niet tegen storingen binnen het beveiligde systeem.** Een fouttolerante server of VM draait het besturingssysteem en de toepassing als één image. Het maskeert hardwarestoringen, maar een crash of vastloper van de toepassing of van het gastbesturingssysteem vindt plaats in die ene image. SafeKit detecteert toepassingsstoringen met checkers en start de toepassing opnieuw op, lokaal of op de andere server, in een afzonderlijk besturingssysteem."}, {"question": "Wat is de hersteltijd van SafeKit in vergelijking met Stratus?", "answer": "Bij een hardwarestoring heeft een fouttolerant systeem een hersteltijd (RTO) van nul: de toepassing blijft draaien. SafeKit start de toepassing op de andere server in ongeveer één minuut opnieuw op. Beide verliezen geen vastgelegde gegevens (RPO = 0): SafeKit maakt gebruik van synchrone replicatie."}, {"question": "Kan Stratus of SafeKit op twee locaties draaien?", "answer": "**Ja, beide, binnen metropoolafstanden.** Stratus documenteert everRun SplitSite met een verplichte quorumservice en een maximale round-trip latentie van 10 ms voor HA-VM's en 2 ms voor FT-VM's. SafeKit draait zijn twee nodes in twee computerruimtes of twee sites op een LAN met lage latentie of stretched VLAN. Stratus ftServer en ztC Endurance zijn unisystemen die op één locatie staan."}, {"question": "Vereist SafeKit specifieke hardware?", "answer": "**Nee.** SafeKit is software die wordt geïnstalleerd op standaard fysieke servers, virtuele machines of cloud-instanties met Windows of Linux, zonder gedeelde opslag en zonder speciale hypervisor."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 53 expressions"
---

# SafeKit versus Stratus: HA-cluster of fouttolerante server? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit versus Stratus ftServer, everRun en ztC: HA-cluster of fouttolerantie? Vergelijk RTO, softwarefouten, upgrades, locaties en kosten.

</div>

![High-availabilitycluster met failover tussen twee servers versus een fouttolerant systeem dat in lockstep draait](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Snel antwoord: SafeKit versus Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** verkoopt fouttolerante platforms (ztC Endurance, ftServer, ztC Edge) en fouttolerante software (everRun). Ze zorgen ervoor dat een server of een virtuele machine blijft draaien bij hardwarestoringen **zonder opnieuw op te starten (RTO = 0)**.

**SafeKit** is software voor hoge beschikbaarheid voor Windows en Linux. Het repliceert gegevens synchroon tussen twee standaardservers en **herstart de toepassing op de andere server in ongeveer één minuut**, zonder gegevensverlies (RPO = 0).

Kies een fouttolerant systeem wanneer geen enkele onderbreking acceptabel is en het grootste risico hardware is. Kies SafeKit wanneer u ook bescherming nodig heeft tegen **storingen in applicaties en besturingssystemen**, **server-voor-server upgrades**, **twee computerruimtes of locaties**, en **standaard hardware, VM's of de cloud**.

{{%  insert-safekit-4-buttons-nl  %}}

## Inhoudsopgave {#table-of-contents}

  * [Wat is het verschil tussen hoge beschikbaarheid en fouttolerantie?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [De fouttolerante productlijn Stratus](#stratus-product-line)
  * [Voor- en nadelen: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Wanneer kiest u voor Stratus en wanneer voor SafeKit](#when-to-choose-stratus-or-safekit)
  * [Veelgestelde vragen: SafeKit versus Stratus en fouttolerantie](#faq-safekit-vs-stratus)
  * [Bronnen](#sources)
  * [🔍 Ontdek SafeKit](#hub)

## Wat is het verschil tussen hoge beschikbaarheid en fouttolerantie? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit-cluster met hoge beschikbaarheid vergeleken met een fouttolerant systeem: applicatiestart versus ononderbroken hardwarefailover](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### Wat is hoge beschikbaarheid? {#what-is-high-availability}

Een **high-availability (HA)-cluster** maakt gebruik van twee servers. Wanneer er een hardware- of softwarefout optreedt, wordt de kritieke toepassing **opnieuw gestart** op de andere server. De korte onderbreking is de tijd die nodig is om de storing te detecteren en de toepassing opnieuw te starten.

Er zijn twee soorten HA-clusters:

  * **Hardwareclusters** zijn afhankelijk van gedeelde schijven, wat afhankelijkheden creëert tussen de servers en de gedeelde schijfarray.
  * **Softwareclusters** zoals SafeKit zijn afhankelijk van **realtime gegevensreplicatie** en zijn hardware-agnostisch: ze draaien op fysieke servers, virtuele machines of in de cloud.

### Wat is fouttolerantie? {#what-is-fault-tolerance}

Een **fouttolerant (FT) systeem** dupliceert de hardware of de virtuele machine en houdt beide kopieën gesynchroniseerd. Wanneer een component uitvalt, gaat de redundante kopie door **zonder het besturingssysteem of de toepassing opnieuw te starten**.

Fouttolerantie wordt op drie manieren geïmplementeerd:

  * **Fouttolerante hardware**: redundante componenten die worden gepresenteerd als één server (Stratus ztC Endurance, Stratus ftServer).
  * **Fouttolerante software op twee servers**: een speciale virtualisatielaag houdt een VM gesynchroniseerd over twee fysieke machines (Stratus everRun FT-niveau).
  * **Hypervisorfunctie**: een secundaire kopie van een VM volgt de primaire VM op een andere host (VMware vSphere Fault Tolerance).

In alle drie de gevallen worden het besturingssysteem en de toepassing uitgevoerd als **één enkele image**. Fouttolerantie maskeert hardwarestoringen, maar een crash of vastloper van de toepassing of van het gastbesturingssysteem vindt plaats in die ene image en wordt niet gemaskeerd.

## De fouttolerante productlijn Stratus {#stratus-product-line}

Stratus producten worden nu verkocht door Penguin Solutions. Het huidige productassortiment, zoals beschreven door de leverancier:

Product | Type | Belangrijkste kenmerken (leveranciersdocumentatie)  
---|---|---  
**Stratus ztC Endurance** | Fouttolerante hardware | Vier paar redundante, hot-swappable modules (rekenkracht, opslag, I/O, stroom) die fungeren als één systeem. Ondersteunt Windows Server (met optionele Hyper-V), Red Hat Enterprise Linux, Oracle Linux en VMware vSphere. Geadverteerd met 99,99999% beschikbaarheid, onder voorbehoud van geautoriseerde onderdelen, een actief ondersteuningscontract en aanbevolen updates.  
**Stratus ftServer** | Fouttolerante hardware | Hardwarematige fouttolerantie zonder single point of failure, geadverteerd met een beschikbaarheid van meer dan 99,999%.  
**Stratus everRun** | Software op twee standaardservers | Beschermt virtuele machines op een KVM-gebaseerde host die op twee fysieke machines is geïnstalleerd. Twee niveaus per VM: **HA** (sommige storingen vereisen een automatische herstart van de VM, voor toepassingen die onderbrekingen van enkele minuten tolereren) en **FT** (geen downtime bij een hardwarestoring). SplitSite optie voor twee sites.  
**Stratus ztC Edge** | Edgeplatform | Robuust edgecomputingplatform met ingebouwde virtualisatie en geautomatiseerde beveiliging voor OT-locaties.  
  
Het product dat het meest op SafeKit lijkt, is **everRun**: beide gebruiken twee standaardservers. Het verschil zit in het beschermingsniveau: everRun beschermt **virtuele machines** op zijn eigen virtualisatiehost, terwijl SafeKit een **toepassing of een VM** beschermt op uw bestaande Windows- of Linux-servers, VM's of cloudinstanties.

## Voor- en nadelen: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Vergelijking van SafeKit, de fouttolerante producten Stratus en VMware vSphere Fault Tolerance**

Criteria | SafeKit (software HA-cluster) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Elke standaard fysieke server, VM of cloudinstantie | Fouttolerante hardware Stratus | Twee standaard x86-servers met de everRun host | ESXi-hosts met vMotion-compatibele CPU's en een 10 Gbit-lognetwerk  
Besturingssystemen | Windows en Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Gast-VM's op de KVM-gebaseerde host everRun | Gast-VM's op vSphere  
Wat is beschermd? | De toepassing (of een volledige VM met Hyper-V of KVM) | De hele server | Volledige VM's | Volledige VM's  
Hardwarestoring | De toepassing is opnieuw gestart op de andere server | Geen onderbreking | FT-niveau: geen onderbreking. HA-niveau: sommige storingen vereisen een herstart van de VM | Geen onderbreking  
Toepassings- of besturingssysteemfout | Gedetecteerd door checkers; toepassing opnieuw gestart lokaal of op de andere server, in een afzonderlijk besturingssysteem | Dekt hardwarestoringen; een applicatie- of besturingssysteemcrash treedt op in de single system image en vereist een herstart | Het FT-niveau dekt hardwarestoringen; een applicatie of gast-OS crasht in de afzonderlijke VM-image en moet opnieuw worden opgestart | Dekt hoststoringen af; een toepassing of gast-OS crasht in de afzonderlijke VM-image en moet opnieuw worden opgestart  
Hersteltijd (RTO) | Ongeveer 1 minuut | 0 bij hardwarestoring | 0 (FT) of een VM-herstart (HA) | 0 bij hostfout  
Gegevensverlies (RPO) | 0 (synchrone replicatie) | 0 | 0 | 0  
Upgrades van besturingssysteem en applicatie | Server per server; versies N en N+1 kunnen naast elkaar bestaan | Enkele afbeelding: een update die een herstart vereist, onderbreekt de toepassing | Enkele VM-image | Enkele VM-image  
Twee kamers of twee plaatsen | Ja, op een LAN met lage latentie of stretched VLAN | Enkel chassis: redundante componenten in één systeem en op één locatie | Ja, met SplitSite: quorum vereist, ≤10 ms RTT (HA-VM's), ≤2 ms RTT (FT-VM's) | De optie Metro Cluster Fault Tolerance in vSphere 8 (zie de documentatie van de leverancier)  
Groottebeperkingen | Enkele TB's en minder dan ongeveer 1 miljoen gerepliceerde bestanden per mirror-module ; tot 32 mirror-modules per cluster | Per platformmodel | Per everRun-systeem | Tot 2 vCPU's per FT VM (vSphere Standard/Enterprise), tot 8 (Enterprise Plus, VVF)  
Kostenmodel | Perpetuele softwarelicentie per server, op servers die u al heeft | Toegewijde hardware en ondersteuningscontract | Softwarelicentie en ondersteuning op twee servers | Inbegrepen in vSphere-edities; vereist vSphere licentieverlening  
  
**Kortom**, fouttolerante systemen geven **nul onderbreking bij hardwarefouten**. SafeKit geeft **een herstart van één minuut**, maar dekt ook **softwarefouten**, **rolling upgrades** en **twee sites**, op **standaardservers** **zonder gedeelde opslag**.

## Wanneer kiest u voor Stratus en wanneer voor SafeKit {#when-to-choose-stratus-or-safekit}

### Wanneer een fouttolerant systeem de betere keuze is {#when-to-choose-fault-tolerance}

  * **Geen enkele onderbreking is acceptabel**, zelfs geen minuut: bijvoorbeeld een proces dat zijn status of verbindingen verliest bij het opnieuw opstarten.
  * De toepassing **kan niet netjes opnieuw worden opgestart** of er kan geen script worden gemaakt voor een automatische herstart.
  * U wilt **één kast** op een afgelegen of industriële locatie, met onderdelen die zonder onderbreking van de werking kunnen worden vervangen en die worden onderhouden door lokaal personeel.
  * **Hardwarestoringen** zijn het grootste risico en de software is stabiel.

### Wanneer SafeKit de betere keuze is {#when-to-choose-safekit}

  * De toepassing **wordt binnen enkele seconden of minuten opnieuw opgestart** en een RTO van ongeveer één minuut is acceptabel.
  * U hebt bescherming nodig tegen **storingen in toepassingen en besturingssystemen**, de meest voorkomende oorzaken van downtime.
  * U wilt **server voor server patchen en upgraden**, zonder geplande downtime van het hele systeem.
  * De twee nodes moeten zich in **twee computerruimtes of op twee locaties** bevinden.
  * U wilt **standaardservers, VM's of cloudinstanties** gebruiken, Windows of Linux, zonder speciale hardware of een speciale hypervisor.
  * U bent een **softwareleverancier** die een eenvoudige [optie voor hoge beschikbaarheid aan uw toepassing](</nl/use-cases/application-clustering-software/>) wilt toevoegen.

Zie [RPO en RTO](</nl/best-practises/what-is-rpo-and-rto-with-examples/>), [VM-HA versus applicatie-HA](</nl/best-practises/vm-ha-vs-application-ha/>) en [hoge beschikbaarheid van Edge](</nl/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>) voor meer informatie over hersteldoelstellingen.

## Veelgestelde vragen: SafeKit versus Stratus en fouttolerantie {#faq-safekit-vs-stratus}

### Is SafeKit een alternatief voor Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Ja, voor toepassingen die opnieuw kunnen worden opgestart.** Beide draaien op twee standaardservers. everRun beschermt complete virtuele machines op zijn eigen KVM-gebaseerde host, met een HA-niveau en een fouttolerante (FT) niveau. SafeKit draait op uw bestaande Windows- of Linux-servers, VM's of cloudinstanties en beschermt ofwel de toepassing of de VM, met realtime replicatie en automatische failover in ongeveer één minuut.

### Beschermt fouttolerantie tegen softwarefouten? {#does-fault-tolerance-protect-against-software-failures}

**Niet tegen storingen binnen het beveiligde systeem.** Een fouttolerante server of VM draait het besturingssysteem en de toepassing als één image. Het maskeert hardwarestoringen, maar een crash of vastloper van de toepassing of van het gastbesturingssysteem vindt plaats in die ene image. SafeKit detecteert toepassingsstoringen met checkers en start de toepassing opnieuw op, lokaal of op de andere server, in een afzonderlijk besturingssysteem.

### Wat is de hersteltijd van SafeKit in vergelijking met Stratus? {#recovery-time-safekit-vs-stratus}

Bij een hardwarestoring heeft een fouttolerant systeem een hersteltijd (RTO) van nul: de toepassing blijft draaien. SafeKit start de toepassing op de andere server in ongeveer één minuut opnieuw op. Beide verliezen geen vastgelegde gegevens (RPO = 0): SafeKit maakt gebruik van synchrone replicatie.

### Kan Stratus of SafeKit op twee locaties draaien? {#two-sites-stratus-safekit}

**Ja, beide, binnen metropoolafstanden.** Stratus documenteert everRun SplitSite met een verplichte quorumservice en een maximale round-trip latentie van 10 ms voor HA-VM's en 2 ms voor FT-VM's. SafeKit draait zijn twee nodes in twee computerruimtes of twee sites op een LAN met lage latentie of stretched VLAN. Stratus ftServer en ztC Endurance zijn unisystemen die op één locatie staan.

### Vereist SafeKit specifieke hardware? {#does-safekit-require-specific-hardware}

**Nee.** SafeKit is software die wordt geïnstalleerd op standaard fysieke servers, virtuele machines of cloud-instanties met Windows of Linux, zonder gedeelde opslag en zonder speciale hypervisor.

## Bronnen {#sources}

Informatie over producten van derden is afkomstig uit de openbare documentatie van de leveranciers, gecontroleerd op 28 december 2026:

  * Penguin Solutions: [Fouttolerante computerplatforms (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun-documentatie: [Bedrijfsmodi](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Hoge beschikbaarheid](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Een SplitSite-configuratie maken](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [Vereisten, beperkingen en licenties voor vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite en ztC zijn handelsmerken van Penguin Solutions. VMware en vSphere zijn handelsmerken van Broadcom. Alle andere handelsmerken zijn eigendom van hun respectievelijke eigenaren.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}
