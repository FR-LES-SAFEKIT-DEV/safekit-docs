---
title: "SafeKit vs. Stratus: ¿clúster HA o servidor tolerante a fallos?"
canonical: "https://safekit.eviden.com/es/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun y ztC: ¿clúster HA o tolerancia a fallos? Compare RTO, fallos de software, actualizaciones, sitios y costes."
category: "best-practises"
lang: "es"
topics: "Respuesta rápida: SafeKit vs. Stratus, Índice, ¿Cuál es la diferencia entre alta disponibilidad y tolerancia a fallos?, La línea de productos tolerantes a fallos Stratus, Ventajas y desventajas: SafeKit vs. Stratus vs. VMware FT, Cuándo elegir Stratus y cuándo elegir SafeKit, Preguntas frecuentes: SafeKit frente a Stratus y tolerancia a fallos, Fuentes"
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
schemaFaq: [{"question": "¿Es SafeKit una alternativa a Stratus everRun?", "answer": "**Sí, para aplicaciones que pueden reiniciarse.** Ambas se ejecutan en dos servidores estándar. everRun protege máquinas virtuales completas en su propio host basado en KVM, con un nivel de alta disponibilidad (HA) y un nivel de tolerancia a fallos (FT). SafeKit se ejecuta en sus servidores, máquinas virtuales o instancias en la nube existentes Windows o Linux y protege la aplicación o la máquina virtual, con replicación en tiempo real y conmutación por error automática en aproximadamente un minuto."}, {"question": "¿La tolerancia a fallos protege contra los fallos de software?", "answer": "**No contra fallos dentro del sistema protegido.** Un servidor o máquina virtual tolerante a fallos ejecuta el sistema operativo y la aplicación como una única imagen. Enmascara los fallos de hardware, pero un bloqueo o cuelgue de la aplicación o del sistema operativo invitado se produce en esa única imagen. SafeKit detecta los fallos de la aplicación con verificadores y reinicia la aplicación, localmente o en el otro servidor, en un sistema operativo separado."}, {"question": "¿Cuál es el tiempo de recuperación de SafeKit en comparación con Stratus?", "answer": "En caso de fallo de hardware, un sistema tolerante a fallos tiene un tiempo de recuperación (RTO) de cero: la aplicación sigue funcionando. SafeKit reinicia la aplicación en el otro servidor en aproximadamente un minuto. Ambos no pierden datos confirmados (RPO = 0): SafeKit utiliza la replicación síncrona."}, {"question": "¿Pueden Stratus o SafeKit ejecutarse en dos sitios?", "answer": "**Sí, ambos, dentro de distancias metropolitanas.** Stratus documenta everRun SplitSite con un servicio de quórum obligatorio y una latencia máxima de ida y vuelta de 10 ms para máquinas virtuales de alta disponibilidad (HA) y 2 ms para máquinas virtuales de tolerancia a fallos (FT). SafeKit ejecuta sus dos nodos en dos salas de ordenadores o dos sitios en una LAN de baja latencia o una VLAN extendida. Stratus ftServer y ztC Endurance son sistemas únicos ubicados en un solo lugar."}, {"question": "¿ SafeKit requiere hardware específico?", "answer": "**No.** SafeKit es un software que se instala en servidores físicos estándar, máquinas virtuales o instancias en la nube que ejecutan Windows o Linux, sin almacenamiento compartido ni hipervisor dedicado."}]
translation: "translate_md 2026-12-28.9 | glossary 2026-12-28.2 | Translation LLM | 52 expressions"
---

# SafeKit vs. Stratus: ¿clúster de alta disponibilidad o servidor tolerante a fallos? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit vs. Stratus ftServer, everRun y ztC: ¿clúster de alta disponibilidad o tolerancia a fallos? Compare RTO, los fallos de software, las actualizaciones, los sitios y el coste.

</div>

![Clúster de alta disponibilidad con conmutación por error entre dos servidores frente a un sistema tolerante a fallos que se ejecuta en modo lockstep](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## Respuesta rápida: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** vende plataformas tolerantes a fallos (ztC Endurance, ftServer, ztC Edge) y software de tolerancia a fallos (everRun). Mantienen un servidor o una máquina virtual en funcionamiento a través de fallos de hardware **sin reinicio (RTO = 0)**.

**SafeKit** es un software de alta disponibilidad para Windows y Linux. Replica los datos de forma síncrona entre dos servidores estándar y **reinicia la aplicación en el otro servidor en aproximadamente un minuto**, sin pérdida de datos (RPO = 0).

Elija un sistema tolerante a fallos cuando no se acepte ninguna interrupción y el riesgo principal sea el hardware. Elija SafeKit cuando también necesite protección contra **fallos de aplicaciones y del sistema operativo**, **actualizaciones servidor por servidor**, **dos salas de ordenadores o sitios**, y **hardware estándar, máquinas virtuales o la nube**.

{{%  insert-safekit-4-buttons-es  %}}

## Índice {#table-of-contents}

  * [¿Cuál es la diferencia entre alta disponibilidad y tolerancia a fallos?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [La línea de productos tolerantes a fallos Stratus](#stratus-product-line)
  * [Ventajas y desventajas: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Cuándo elegir Stratus y cuándo elegir SafeKit](#when-to-choose-stratus-or-safekit)
  * [Preguntas frecuentes: SafeKit frente a Stratus y tolerancia a fallos](#faq-safekit-vs-stratus)
  * [Fuentes](#sources)
  * [🔍 Explore SafeKit](#hub)

## ¿Cuál es la diferencia entre alta disponibilidad y tolerancia a fallos? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![Clúster de alta disponibilidad de SafeKit en comparación con un sistema tolerante a fallos: reinicio de la aplicación frente a conmutación por error ininterrumpida del hardware](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### ¿Qué es la alta disponibilidad? {#what-is-high-availability}

Un **clúster de alta disponibilidad (HA)** utiliza dos servidores. Cuando se produce un fallo de hardware o software, la aplicación crítica se **reinicia** en el otro servidor. La breve interrupción es el tiempo necesario para detectar el fallo y reiniciar la aplicación.

Existen dos tipos de clústeres de alta disponibilidad:

  * **Los clústeres de hardware** se basan en discos compartidos, lo que crea dependencias entre los servidores y la matriz de discos compartidos.
  * **Los clústeres de software** como SafeKit se basan en **la replicación de datos en tiempo real** y son independientes del hardware: se ejecutan en servidores físicos, máquinas virtuales o en la nube.

### ¿Qué es la tolerancia a fallos? {#what-is-fault-tolerance}

Un **sistema tolerante a fallos (FT)** duplica el hardware o la máquina virtual y mantiene ambas copias sincronizadas. Cuando un componente falla, la copia redundante continúa **sin reiniciar** el sistema operativo o la aplicación.

La tolerancia a fallos se implementa de tres maneras:

  * **Hardware tolerante a fallos**: componentes redundantes presentados como un único servidor (Stratus ztC Endurance, Stratus ftServer).
  * **Software de tolerancia a fallos en dos servidores**: una capa de virtualización dedicada mantiene una máquina virtual sincronizada entre dos máquinas físicas (nivel Stratus everRun FT).
  * **Función del hipervisor**: una copia secundaria de una máquina virtual sigue a la máquina virtual principal en otro host (Tolerancia a fallos VMware vSphere).

En los tres casos, el sistema operativo y la aplicación se ejecutan como **una sola imagen**. La tolerancia a fallos enmascara los fallos de hardware, pero un bloqueo o congelación de la aplicación o del sistema operativo invitado ocurre en esa única imagen y no se enmascara.

## La línea de productos tolerantes a fallos Stratus {#stratus-product-line}

Los productos Stratus ahora son vendidos por Penguin Solutions. La línea actual, según la descripción del proveedor:

Producto | Tipo | Características principales (documentación del proveedor)  
---|---|---  
**Stratus ztC Endurance** | Hardware tolerante a fallos | Cuatro pares de módulos redundantes y reemplazables en caliente (cómputo, almacenamiento, E/S, alimentación) que actúan como un único sistema. Es compatible con Windows Server (con Hyper-V opcional), Red Hat Enterprise Linux, Oracle Linux y VMware vSphere. Anunciado con una disponibilidad del 99,99999 %, sujeta a piezas autorizadas, un contrato de soporte activo y actualizaciones recomendadas.  
**Stratus ftServer** | Hardware tolerante a fallos | Tolerancia a fallos basada en hardware sin un único punto de fallo, anunciada con una disponibilidad superior al 99,999 %.  
**Stratus everRun** | Software en dos servidores estándar | Protege las máquinas virtuales en un host basado en KVM instalado en dos máquinas físicas. Dos niveles por VM: **HA** (algunas fallas requieren un reinicio automático de la VM, para aplicaciones que toleran interrupciones de unos minutos) y **FT** (sin tiempo de inactividad en caso de falla de hardware). Opción SplitSite para dos sitios.  
**Stratus ztC Edge** | Plataforma perimetral | Plataforma robusta de computación perimetral con virtualización integrada y protección automatizada para sitios de tecnología operativa (OT).  
  
El producto más parecido a SafeKit es **everRun**: ambos utilizan dos servidores estándar. La diferencia radica en el nivel de protección: everRun protege **las máquinas virtuales** en su propio host de virtualización, mientras que SafeKit protege una **aplicación o una máquina virtual** en sus servidores, máquinas virtuales o instancias en la nube existentes Windows o Linux.

## Ventajas y desventajas: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**Comparación de SafeKit, los productos tolerantes a fallos Stratus y la tolerancia a fallos VMware vSphere**

Criterios | SafeKit (clúster de software de alta disponibilidad) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
Hardware | Cualquier servidor físico, máquina virtual o instancia en la nube estándar | Hardware tolerante a fallos Stratus | Dos servidores x86 estándar con el host everRun | Hosts ESXi con CPU compatibles con vMotion y una red de registro de 10 Gbit  
Sistemas operativos | Windows y Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | Máquinas virtuales invitadas en el host basado en KVM everRun | Máquinas virtuales invitadas en vSphere  
Qué está protegido | La aplicación (o una máquina virtual completa con Hyper-V o KVM) | Todo el servidor | Máquinas virtuales completas | Máquinas virtuales completas  
Fallo de hardware | La aplicación se reinició en el otro servidor | Sin interrupciones | Nivel FT: sin interrupción. Nivel HA: algunas fallas requieren un reinicio de la máquina virtual | Sin interrupciones  
Fallo de la aplicación o del sistema operativo | Detectado por los verificadores; la aplicación se reinició localmente o en el otro servidor, en un sistema operativo independiente | Cubre fallos de hardware; se produce un fallo de la aplicación o del sistema operativo en la imagen del sistema único y es necesario reiniciarlo | El nivel FT cubre fallos de hardware; se produce un fallo de la aplicación o del sistema operativo invitado en la imagen de la máquina virtual única y es necesario reiniciarla | Cubre los fallos del host; se produce un fallo de la aplicación o del sistema operativo invitado en la imagen de una sola máquina virtual y es necesario reiniciarla  
Tiempo de recuperación (RTO) | Aproximadamente 1 minuto | 0 en caso de fallo de hardware | 0 (FT) o un reinicio de la máquina virtual (HA) | 0 en caso de fallo del host  
Pérdida de datos (RPO) | 0 (replicación síncrona) | 0 | 0 | 0  
Actualizaciones del sistema operativo y de las aplicaciones | Servidor por servidor; las versiones N y N+1 pueden coexistir | Imagen única: una actualización que requiere un reinicio interrumpe la aplicación | Imagen de máquina virtual única | Imagen de máquina virtual única  
Dos habitaciones o dos sitios | Sí, en una LAN de baja latencia o en una VLAN extendida | Chasis único: componentes redundantes en un solo sistema y en una sola ubicación | Sí, con SplitSite: quórum requerido, ≤10 ms RTT (máquinas virtuales HA), ≤2 ms RTT (máquinas virtuales FT) | Opción de tolerancia a fallos de clúster de Metro en vSphere 8 (consulte la documentación del proveedor)  
Límites de tamaño | Unos pocos TB y menos de 1 millón de archivos replicados por módulo mirror ; hasta 32 módulos mirror por clúster | Modelo por plataforma | Por sistema everRun | Hasta 2 vCPU por máquina virtual FT (vSphere Standard/Enterprise), hasta 8 (Enterprise Plus, VVF)  
Modelo de costes | Licencia de software perpetua por servidor, para los servidores que ya tienes | Hardware dedicado y contrato de soporte | Licencia de software y soporte en dos servidores | Incluido en las ediciones vSphere ; requiere licencias vSphere  
  
**En resumen**, los sistemas tolerantes a fallos **no presentan interrupciones en caso de fallos de hardware**. SafeKit permite **un reinicio en un minuto**, pero también cubre **fallos de software**, **actualizaciones continuas** y **dos sitios**, en **servidores estándar** **sin almacenamiento compartido**.

## Cuándo elegir Stratus y cuándo elegir SafeKit {#when-to-choose-stratus-or-safekit}

### Cuándo un sistema tolerante a fallos es la mejor opción {#when-to-choose-fault-tolerance}

  * **No se acepta ninguna interrupción**, ni siquiera de un minuto: por ejemplo, un proceso que pierde su estado o sus conexiones al reiniciarse.
  * La aplicación **no puede reiniciarse correctamente** o no se puede programar para que se reinicie automáticamente.
  * Se necesita **una única caja** en un lugar remoto o industrial, con piezas intercambiables en caliente y con servicio técnico local.
  * **El fallo del hardware** es el principal riesgo y el software es estable.

### Cuándo SafeKit es la mejor opción {#when-to-choose-safekit}

  * La aplicación **se reinicia en unos segundos o minutos**, y un RTO de aproximadamente un minuto es aceptable.
  * Necesita protección contra **fallos en las aplicaciones y en el sistema operativo**, las causas más comunes de tiempo de inactividad.
  * Se desea aplicar **parches y actualizar servidor por servidor**, sin tiempo de inactividad planificado de todo el sistema.
  * Los dos nodos deben estar en **dos salas de ordenadores o en dos sitios**.
  * Puede utilizar **servidores estándar, máquinas virtuales o instancias en la nube**, Windows o Linux, sin necesidad de hardware ni hipervisor dedicados.
  * Usted es un **proveedor de software** que desea añadir una sencilla [opción de alta disponibilidad a su aplicación](</es/use-cases/application-clustering-software/>).

Para obtener más información sobre los objetivos de recuperación, consulte [RPO y RTO](</es/best-practises/what-is-rpo-and-rto-with-examples/>), [HA de VM frente a HA de aplicación](</es/best-practises/vm-ha-vs-application-ha/>) y [alta disponibilidad de Edge](</es/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## Preguntas frecuentes: SafeKit frente a Stratus y tolerancia a fallos {#faq-safekit-vs-stratus}

### ¿Es SafeKit una alternativa a Stratus everRun? {#is-safekit-an-alternative-to-stratus-everrun}

**Sí, para aplicaciones que pueden reiniciarse.** Ambas se ejecutan en dos servidores estándar. everRun protege máquinas virtuales completas en su propio host basado en KVM, con un nivel de alta disponibilidad (HA) y un nivel de tolerancia a fallos (FT). SafeKit se ejecuta en sus servidores, máquinas virtuales o instancias en la nube existentes Windows o Linux y protege la aplicación o la máquina virtual, con replicación en tiempo real y conmutación por error automática en aproximadamente un minuto.

### ¿La tolerancia a fallos protege contra los fallos de software? {#does-fault-tolerance-protect-against-software-failures}

**No contra fallos dentro del sistema protegido.** Un servidor o máquina virtual tolerante a fallos ejecuta el sistema operativo y la aplicación como una única imagen. Enmascara los fallos de hardware, pero un bloqueo o cuelgue de la aplicación o del sistema operativo invitado se produce en esa única imagen. SafeKit detecta los fallos de la aplicación con verificadores y reinicia la aplicación, localmente o en el otro servidor, en un sistema operativo separado.

### ¿Cuál es el tiempo de recuperación de SafeKit en comparación con Stratus? {#recovery-time-safekit-vs-stratus}

En caso de fallo de hardware, un sistema tolerante a fallos tiene un tiempo de recuperación (RTO) de cero: la aplicación sigue funcionando. SafeKit reinicia la aplicación en el otro servidor en aproximadamente un minuto. Ambos no pierden datos confirmados (RPO = 0): SafeKit utiliza la replicación síncrona.

### ¿Pueden Stratus o SafeKit ejecutarse en dos sitios? {#two-sites-stratus-safekit}

**Sí, ambos, dentro de distancias metropolitanas.** Stratus documenta everRun SplitSite con un servicio de quórum obligatorio y una latencia máxima de ida y vuelta de 10 ms para máquinas virtuales de alta disponibilidad (HA) y 2 ms para máquinas virtuales de tolerancia a fallos (FT). SafeKit ejecuta sus dos nodos en dos salas de ordenadores o dos sitios en una LAN de baja latencia o una VLAN extendida. Stratus ftServer y ztC Endurance son sistemas únicos ubicados en un solo lugar.

### ¿ SafeKit requiere hardware específico? {#does-safekit-require-specific-hardware}

**No.** SafeKit es un software que se instala en servidores físicos estándar, máquinas virtuales o instancias en la nube que ejecutan Windows o Linux, sin almacenamiento compartido ni hipervisor dedicado.

## Fuentes {#sources}

La información sobre productos de terceros procede de la documentación pública de sus proveedores, comprobada el 28 de diciembre de 2026:

  * Penguin Solutions: [Plataformas informáticas tolerantes a fallos (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Documentación de Stratus everRun: [modos de funcionamiento](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [funcionamiento de alta disponibilidad](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [creación de una configuración SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [requisitos, límites y licencias de vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite y ztC son marcas comerciales de Penguin Solutions. VMware y vSphere son marcas comerciales de Broadcom. Todas las demás marcas comerciales son propiedad de sus respectivos dueños.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}
