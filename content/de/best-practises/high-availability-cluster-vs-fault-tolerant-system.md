---
title: "SafeKit vs. Stratus: HA-Cluster oder fehlertoleranter Server?"
canonical: "https://safekit.eviden.com/de/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun und ztC: HA-Cluster oder Fehlertoleranz? Vergleichen Sie RTO, Softwarefehler, Upgrades, Standorte und Kosten."
category: "best-practises"
lang: "de"
topics: "Kurze Antwort: SafeKit vs. Stratus, Inhaltsverzeichnis, Was ist der Unterschied zwischen Hochverfügbarkeit und Fehlertoleranz?, Die fehlertolerante Produktlinie Stratus, Vor- und Nachteile: SafeKit vs. Stratus vs. VMware FT, Wann sollte man sich für Stratus und wann für SafeKit entscheiden?, FAQ: SafeKit im Vergleich zu Stratus und Fehlertoleranz, Quellen"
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
schemaFaq: [{"question": "Ist SafeKit eine Alternative zu Stratus everRun?", "answer": "**Ja, für Anwendungen, die neu gestartet werden können.** Beide laufen auf zwei Standardservern. everRun schützt ganze virtuelle Maschinen auf seinem eigenen KVM-basierten Host, mit einem HA-Level und einem fehlertoleranten (FT) Level. SafeKit läuft auf Ihren bestehenden Windows- oder Linux-Servern, VMs oder Cloud-Instanzen und schützt entweder die Anwendung oder die VM, mit Echtzeit-Replikation und automatischem Failover in etwa einer Minute."}, {"question": "Schützt die Fehlertoleranz vor Softwarefehlern?", "answer": "**Nicht gegen Ausfälle innerhalb des geschützten Systems.** Ein fehlertoleranter Server oder eine VM führt das Betriebssystem und die Anwendung als einzelnes Image aus. Es maskiert Hardwarefehler, aber ein Absturz oder eine Blockierung der Anwendung oder des Gastbetriebssystems tritt in diesem einzelnen Image auf. SafeKit erkennt Anwendungsfehler mit Prüfungen und startet die Anwendung lokal oder auf dem anderen Server in einem separaten Betriebssystem neu."}, {"question": "Wie lange ist die Wiederherstellungszeit von SafeKit im Vergleich zu Stratus?", "answer": "Bei einem Hardwarefehler hat ein fehlertolerantes System eine Wiederherstellungszeit (RTO) von null: Die Anwendung läuft weiter. SafeKit startet die Anwendung auf dem anderen Server in etwa einer Minute neu. Beide verlieren keine bestätigten Daten (RPO = 0): SafeKit verwendet synchrone Replikation."}, {"question": "Können Stratus oder SafeKit über zwei Standorte hinweg betrieben werden?", "answer": "**Ja, beides, innerhalb von Metro-Entfernungen.** Stratus dokumentiert everRun SplitSite mit einem obligatorischen Quorum-Dienst und einer maximalen Round-Trip-Latenz von 10 ms für HA-VMs und 2 ms für FT-VMs. SafeKit betreibt seine beiden Knoten in zwei Computerräumen oder an zwei Standorten über ein LAN mit geringer Latenz oder Stretched VLAN. Stratus ftServer und ztC Endurance sind Einzelsysteme, die sich an einem Ort befinden."}, {"question": "Benötigt SafeKit spezielle Hardware?", "answer": "**Nein.** SafeKit ist eine Software, die auf physischen Standardservern, virtuellen Maschinen oder Cloud-Instanzen mit Windows oder Linux installiert wird, ohne gemeinsam genutzten Speicher und ohne dedizierten Hypervisor."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 55 expressions"
---

# SafeKit vs. Stratus: HA-Cluster oder fehlertoleranter Server? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun und ztC: HA-Cluster oder Fehlertoleranz? Vergleichen Sie RTO, Softwarefehler, Upgrades, Standorte und Kosten.

</div>

![Hochverfügbarkeitscluster mit Failover zwischen zwei Servern im Vergleich zu einem fehlertoleranten System, das im Lockstep-Verfahren läuft](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Kurze Antwort: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** verkauft fehlertolerante Plattformen (ztC Endurance, ftServer, ztC Edge) und Fehlertoleranz-Software (everRun). Sie halten einen Server oder eine virtuelle Maschine bei Hardwarefehlern ohne **Neustart am Laufen (RTO = 0)**.

**SafeKit** ist eine Hochverfügbarkeitssoftware für Windows und Linux. Sie repliziert Daten synchron zwischen zwei Standardservern und **startet die Anwendung auf dem anderen Server in etwa einer Minute neu**, ohne Datenverlust (RPO = 0).

Wählen Sie ein fehlertolerantes System, wenn keinerlei Unterbrechungen akzeptabel sind und das Hauptrisiko in der Hardware liegt. Wählen Sie SafeKit, wenn Sie auch Schutz vor **Anwendungs- und Betriebssystemfehlern**, **Server-zu-Server-Upgrades**, **zwei Rechenzentren oder Standorten** sowie **Standardhardware, VMs oder Cloud** benötigen.

{{%  insert-safekit-4-buttons-de  %}}

## Inhaltsverzeichnis {#table-of-contents}

  * [Was ist der Unterschied zwischen Hochverfügbarkeit und Fehlertoleranz?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [Die fehlertolerante Produktlinie Stratus](#stratus-product-line)
  * [Vor- und Nachteile: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Wann sollte man sich für Stratus und wann für SafeKit entscheiden?](#when-to-choose-stratus-or-safekit)
  * [FAQ: SafeKit im Vergleich zu Stratus und Fehlertoleranz](#faq-safekit-vs-stratus)
  * [Quellen](#sources)
  * [🔍 SafeKit entdecken](#hub)

## Was ist der Unterschied zwischen Hochverfügbarkeit und Fehlertoleranz? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit-Hochverfügbarkeitscluster im Vergleich zu einem fehlertoleranten System: Anwendungsneustart versus unterbrechungsfreie Hardware-Failover](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### Was ist Hochverfügbarkeit? {#what-is-high-availability}

Ein **Hochverfügbarkeitscluster (HA-Cluster)** verwendet zwei Server. Wenn ein Hardware- oder Softwarefehler auftritt, wird die kritische Anwendung auf dem anderen Server **neu gestartet**. Die kurze Unterbrechung ist die Zeit, die benötigt wird, um den Fehler zu erkennen und die Anwendung neu zu starten.

Es gibt zwei Arten von HA-Clustern:

  * **Hardware-Cluster** basieren auf gemeinsam genutzten Festplatten, was Abhängigkeiten zwischen den Servern und dem gemeinsam genutzten Festplatten-Array schafft.
  * **Software-Cluster** wie SafeKit basieren auf **Echtzeit-Datenreplikation** und sind hardwareunabhängig: Sie laufen auf physischen Servern, virtuellen Maschinen oder in der Cloud.

### Was ist Fehlertoleranz? {#what-is-fault-tolerance}

Ein **fehlertolerantes (FT) System** dupliziert die Hardware oder die virtuelle Maschine und hält beide Kopien synchron. Wenn eine Komponente ausfällt, wird die redundante Kopie **ohne Neustart** des Betriebssystems oder der Anwendung fortgesetzt.

Die Fehlertoleranz wird auf drei Arten implementiert:

  * **Fehlertolerante Hardware**: Redundante Komponenten, die als einzelner Server dargestellt werden (Stratus ztC Endurance, Stratus ftServer).
  * **Fehlertolerante Software auf zwei Servern**: Eine dedizierte Virtualisierungsschicht hält eine VM über zwei physische Maschinen hinweg synchron (Stratus everRun FT-Ebene).
  * **Hypervisor-Funktion**: Eine sekundäre Kopie einer VM folgt der primären VM auf einem anderen Host (VMware vSphere Fault Tolerance).

In allen drei Fällen werden das Betriebssystem und die Anwendung als **einzelnes Image** ausgeführt. Die Fehlertoleranz maskiert Hardwarefehler, aber ein Absturz oder eine Blockierung der Anwendung oder des Gastbetriebssystems tritt in diesem einzelnen Image auf und wird nicht maskiert.

## Die fehlertolerante Produktlinie Stratus {#stratus-product-line}

Stratus Produkte werden jetzt von Penguin Solutions vertrieben. Die aktuelle Produktpalette, wie vom Anbieter beschrieben:

Produkt | Typ | Hauptmerkmale (Herstellerdokumentation)  
---|---|---  
**Stratus ztC Endurance** | Fehlertolerante Hardware | Vier Paare redundanter, im laufenden Betrieb austauschbarer Module (Rechenleistung, Speicher, E/A, Stromversorgung), die als ein einziges System fungieren. Unterstützt Windows Server (mit optionalem Hyper-V), Red Hat Enterprise Linux, Oracle Linux und VMware vSphere. Beworbene Verfügbarkeit von 99,99999 %, vorbehaltlich autorisierter Teile, eines aktiven Supportvertrags und empfohlener Updates.  
**Stratus ftServer** | Fehlertolerante Hardware | Hardwarebasierte Fehlertoleranz ohne einzelne Fehlerquelle, beworben mit einer Verfügbarkeit von über 99,999 %.  
**Stratus everRun** | Software auf zwei Standardservern | Schützt virtuelle Maschinen auf einem KVM-basierten Host, der auf zwei physischen Maschinen installiert ist. Zwei Ebenen pro VM: **HA** (einige Fehler erfordern einen automatischen Neustart der VM, für Anwendungen, die Unterbrechungen von einigen Minuten tolerieren) und **FT** (keine Ausfallzeit bei einem Hardwarefehler). SplitSite Option für zwei Standorte.  
**Stratus ztC Edge** | Edge-Plattform | Robuste Edge-Computing-Plattform mit integrierter Virtualisierung und automatisiertem Schutz für OT-Standorte.  
  
Das Produkt, das SafeKit am ähnlichsten ist, ist **everRun**: Beide verwenden zwei Standardserver. Der Unterschied liegt im Schutzniveau: everRun schützt **virtuelle Maschinen** auf seinem eigenen Virtualisierungshost, während SafeKit eine **Anwendung oder eine VM** auf Ihren bestehenden Windows- oder Linux-Servern, VMs oder Cloud-Instanzen schützt.

## Vor- und Nachteile: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Vergleich von SafeKit, fehlertoleranten Produkten Stratus und VMware vSphere Fault Tolerance**

Kriterien | SafeKit (Software-HA-Cluster) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Jeder Standard-Physischserver, jede VM oder Cloud-Instanz | Fehlertolerante Hardware Stratus | Zwei Standard-x86-Server mit dem everRun Host | ESXi-Hosts mit vMotion-kompatiblen CPUs und einem 10-Gbit-Logging-Netzwerk  
Betriebssysteme | Windows und Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Gast-VMs auf dem KVM-basierten everRun-Host | Gast-VMs auf vSphere  
Was ist geschützt? | Die Anwendung (oder eine ganze VM mit Hyper-V oder KVM) | Der gesamte Server | Ganze VMs | Ganze VMs  
Hardwarefehler | Die Anwendung wurde auf dem anderen Server neu gestartet | Keine Unterbrechung | FT-Ebene: keine Unterbrechung. HA-Ebene: Einige Fehler erfordern einen Neustart der VM | Keine Unterbrechung  
Anwendungs- oder Betriebssystemfehler | Von Prüfprogrammen erkannt; Anwendung lokal oder auf dem anderen Server in einem separaten Betriebssystem neu gestartet | Deckt Hardwarefehler ab; eine Anwendung oder ein Betriebssystem stürzt im Single-System-Image ab und muss neu gestartet werden | Die FT-Ebene deckt Hardwarefehler ab; ein Anwendungs- oder Gast-Betriebssystemabsturz tritt im einzelnen VM-Image auf und erfordert einen Neustart | Behebt Hostfehler; ein Absturz der Anwendung oder des Gastbetriebssystems tritt im einzelnen VM-Image auf und erfordert einen Neustart  
Wiederherstellungszeit (RTO) | Etwa 1 Minute | 0 bei Hardwarefehler | 0 (FT) oder ein Neustart der VM (HA) | 0 bei Host-Ausfall  
Datenverlust (RPO) | 0 (synchrone Replikation) | 0 | 0 | 0  
Upgrades von Betriebssystemen und Anwendungen | Server für Server; die Versionen N und N+1 können koexistieren | Einzelbild: Ein Update, das einen Neustart erfordert, unterbricht die Anwendung | Einzelnes VM-Image | Einzelnes VM-Image  
Zwei Zimmer oder zwei Standorte | Ja, in einem LAN mit geringer Latenz oder Stretched VLAN | Einzelnes Chassis: redundante Komponenten in einem System und an einem Standort | Ja mit SplitSite: Quorum erforderlich, ≤10 ms RTT (HA-VMs), ≤2 ms RTT (FT-VMs) | Metro-Cluster-Fehlertoleranzoption in vSphere 8 (siehe Anbieterdokumentation)  
Größenbeschränkungen | Einige TB und weniger als etwa 1 Million replizierter Dateien pro Mirror-Modul ; bis zu 32 Mirror-Modulen pro Cluster | Pro-Plattform-Modell | Pro everRun-System | Bis zu 2 vCPUs pro FT-VM (vSphere Standard/Enterprise), bis zu 8 (Enterprise Plus, VVF)  
Kostenmodell | Unbefristete Softwarelizenz pro Server für Server, die Sie bereits besitzen | Dedizierte Hardware und Supportvertrag | Softwarelizenz und Support für zwei Server | In vSphere Editionen enthalten; erfordert vSphere Lizenz  
  
**Zusammenfassend** lässt sich sagen, dass fehlertolerante Systeme **bei Hardwarefehlern keine Unterbrechungen** verursachen. SafeKit bietet **einen Neustart in einer Minute**, deckt aber auch **Softwarefehler**, **Rolling Upgrades** und **zwei Standorte** auf **Standardservern** ohne **Shared Storage** ab.

## Wann sollte man sich für Stratus und wann für SafeKit entscheiden? {#when-to-choose-stratus-or-safekit}

### Wann ein fehlertolerantes System die bessere Wahl ist {#when-to-choose-fault-tolerance}

  * **Keine Unterbrechung ist akzeptabel**, nicht einmal für eine Minute: zum Beispiel ein Prozess, der beim Neustart seinen Zustand oder seine Verbindungen verliert.
  * Die Anwendung **kann nicht sauber neu gestartet werden** oder es kann kein Skript für einen automatischen Neustart erstellt werden.
  * Sie benötigen **eine Box** an einem abgelegenen oder industriellen Standort mit Hot-Swap-fähigen Komponenten, die von lokalem Personal gewartet werden.
  * **Hardwareausfälle** sind das Hauptrisiko, und die Software ist stabil.

### Wann SafeKit die bessere Wahl ist {#when-to-choose-safekit}

  * Die Anwendung **wird in wenigen Sekunden oder Minuten neu gestartet**, und eine RTO von etwa einer Minute ist akzeptabel.
  * Sie benötigen Schutz vor **Anwendungs- und Betriebssystemfehlern**, den häufigsten Ursachen für Ausfallzeiten.
  * Sie möchten **Server für Server patchen und aktualisieren**, ohne dass das gesamte System ausfällt.
  * Die beiden Knoten müssen sich in **zwei Computerräumen oder an zwei Standorten** befinden.
  * Sie möchten **Standardserver, VMs oder Cloud-Instanzen**, Windows oder Linux, ohne dedizierte Hardware oder einen dedizierten Hypervisor verwenden.
  * Sie sind ein **Softwareanbieter**, der [Ihrer Anwendung eine einfache Hochverfügbarkeitsoption](</de/use-cases/application-clustering-software/>) hinzufügen möchte.

Weitere Informationen zu Wiederherstellungszielen finden Sie unter [RPO und RTO](</de/best-practises/what-is-rpo-and-rto-with-examples/>), [VM-HA vs. Anwendungs-HA](</de/best-practises/vm-ha-vs-application-ha/>) und [Edge-Hochverfügbarkeit](</de/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## FAQ: SafeKit im Vergleich zu Stratus und Fehlertoleranz {#faq-safekit-vs-stratus}

### Ist SafeKit eine Alternative zu Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Ja, für Anwendungen, die neu gestartet werden können.** Beide laufen auf zwei Standardservern. everRun schützt ganze virtuelle Maschinen auf seinem eigenen KVM-basierten Host, mit einem HA-Level und einem fehlertoleranten (FT) Level. SafeKit läuft auf Ihren bestehenden Windows- oder Linux-Servern, VMs oder Cloud-Instanzen und schützt entweder die Anwendung oder die VM, mit Echtzeit-Replikation und automatischem Failover in etwa einer Minute.

### Schützt die Fehlertoleranz vor Softwarefehlern? {#does-fault-tolerance-protect-against-software-failures}

**Nicht gegen Ausfälle innerhalb des geschützten Systems.** Ein fehlertoleranter Server oder eine VM führt das Betriebssystem und die Anwendung als einzelnes Image aus. Es maskiert Hardwarefehler, aber ein Absturz oder eine Blockierung der Anwendung oder des Gastbetriebssystems tritt in diesem einzelnen Image auf. SafeKit erkennt Anwendungsfehler mit Prüfungen und startet die Anwendung lokal oder auf dem anderen Server in einem separaten Betriebssystem neu.

### Wie lange ist die Wiederherstellungszeit von SafeKit im Vergleich zu Stratus? {#recovery-time-safekit-vs-stratus}

Bei einem Hardwarefehler hat ein fehlertolerantes System eine Wiederherstellungszeit (RTO) von null: Die Anwendung läuft weiter. SafeKit startet die Anwendung auf dem anderen Server in etwa einer Minute neu. Beide verlieren keine bestätigten Daten (RPO = 0): SafeKit verwendet synchrone Replikation.

### Können Stratus oder SafeKit über zwei Standorte hinweg betrieben werden? {#two-sites-stratus-safekit}

**Ja, beides, innerhalb von Metro-Entfernungen.** Stratus dokumentiert everRun SplitSite mit einem obligatorischen Quorum-Dienst und einer maximalen Round-Trip-Latenz von 10 ms für HA-VMs und 2 ms für FT-VMs. SafeKit betreibt seine beiden Knoten in zwei Computerräumen oder an zwei Standorten über ein LAN mit geringer Latenz oder Stretched VLAN. Stratus ftServer und ztC Endurance sind Einzelsysteme, die sich an einem Ort befinden.

### Benötigt SafeKit spezielle Hardware? {#does-safekit-require-specific-hardware}

**Nein.** SafeKit ist eine Software, die auf physischen Standardservern, virtuellen Maschinen oder Cloud-Instanzen mit Windows oder Linux installiert wird, ohne gemeinsam genutzten Speicher und ohne dedizierten Hypervisor.

## Quellen {#sources}

Informationen zu Produkten von Drittanbietern stammen aus der öffentlichen Dokumentation der jeweiligen Anbieter und wurden am 28. Dezember 2026 überprüft:

  * Penguin Solutions: [Fehlertolerante Computerplattformen (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun-Dokumentation: [Betriebsarten](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [Hochverfügbarkeitsbetrieb](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [Erstellen einer SplitSite-Konfiguration](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [Anforderungen, Einschränkungen und Lizenzierung von vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite und ztC sind Marken von Penguin Solutions. VMware und vSphere sind Marken von Broadcom. Alle anderen Marken sind Eigentum ihrer jeweiligen Inhaber.


{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}
