---
title: "Siemens Siveillance Suite: Redundanz mit automatischem Failover"
canonical: "https://safekit.eviden.com/de/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Hochverfügbarkeit für die Siemens Siveillance Suite: SafeKit repliziert Hyper-V-VMs zwischen zwei aktiven Servern mit automatischem Failover."
category: "solutions"
lang: "de"
topics: "SafeKit: Hyper-V-Cluster mit 2 Knoten ohne SAN, Wie funktioniert der SafeKit-Hyper-V-Cluster?, Einschränkungen SafeKit Hochverfügbarkeit, Vergleich: SafeKit und natives Hyper-V-Clustering, Videoanleitung: einen SafeKit-Hyper-V-Cluster konfigurieren, Wie implementiert SafeKit einen Hochverfügbarkeitscluster für Siemens Siveillance ohne SAN?, SafeKit eine anerkannte Lösung auf dem Sicherheitsmarkt"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Mit SafeKit geschützter Videoüberwachungsraum: Videowand und Kameras an zwei redundante Server mit Echtzeitreplikation angeschlossen"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Siemens Siveillance Suite: Redundanz mit automatischem Failover {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Hochverfügbarkeit für die Siemens Siveillance Suite: SafeKit repliziert Hyper-V-VMs zwischen zwei aktiven Servern mit automatischem Failover.

Entdecken Sie unten die Lösung und die Konfigurationsdetails.

</div>

![Mit SafeKit geschützter Videoüberwachungsraum: Videowand und Kameras an zwei redundante Server mit Echtzeitreplikation angeschlossen](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-de app="Siemens Siveillance"  %}}
 

### Anmerkungen {#notes}

  * Verwenden Sie für Siveillance VMS und die Aufzeichnungsserver den integrierten Failover-Mechanismus und nicht SafeKit. Rekorder können auf Host-Ebene auf beiden physischen Servern oder in 2 virtuellen Maschinen auf beiden physischen Servern ausgeführt werden (nicht von SafeKit repliziert).
  * Eine weitere Lösung für **💡 [Siemens Siveillance VMS](</de/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** existiert auf Anwendungsebene, die in jeder Infrastruktur (physische Server, jeder Hypervisor einschließlich **VMware**...) funktionieren kann.



{{%  insert-safekit-siemens-license-de app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}