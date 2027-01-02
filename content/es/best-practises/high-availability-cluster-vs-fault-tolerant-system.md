---
title: "Alta disponibilidad vs. tolerancia a fallos: diferencias"
canonical: "https://safekit.eviden.com/es/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "En qué se diferencian los clústeres HA y los servidores tolerantes a fallos en coste, recuperación y fallos de software, con Stratus y vSphere FT."
category: "best-practises"
lang: "es"
topics: "¿Cuál es la diferencia entre alta disponibilidad y tolerancia a fallos?, Ventajas y desventajas de la alta disponibilidad y la tolerancia a fallos, Preguntas frecuentes: clúster HA o sistema tolerante a fallos"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 51 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "Clúster de alta disponibilidad con conmutación entre dos servidores frente a un sistema tolerante a fallos que funciona sincronizado"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "¿Puede un clúster HA por software sustituir a Stratus ftServer o a VMware vSphere Fault Tolerance?", "answer": "**Depende de su riesgo principal.** Un servidor tolerante a fallos como Stratus ftServer, al igual que VMware vSphere Fault Tolerance para una máquina virtual, está diseñado para enmascarar los fallos de hardware o de host sin reiniciar la aplicación (RTO = 0). Stratus ztC Edge y everRun permiten elegir, para cada máquina virtual, entre un modo de alta disponibilidad, con reinicio en el otro nodo, y un modo tolerante a fallos, sin interrupción. Un clúster HA por software como SafeKit reinicia la aplicación en un segundo servidor estándar en aproximadamente un minuto, sin pérdida de datos gracias a la replicación síncrona. También cubre los fallos de software y permite actualizar los servidores uno tras otro."}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# Alta disponibilidad vs. tolerancia a fallos: diferencias {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

Clúster HA frente a sistema tolerante a fallos: compare costes, recuperación y protección ante fallos de software, y vea cómo funciona SafeKit en servidores estándar.

</div>

![Clúster de alta disponibilidad con conmutación entre dos servidores frente a un sistema tolerante a fallos que funciona sincronizado](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![Clúster de alta disponibilidad SafeKit frente a un sistema tolerante a fallos: reinicio de la aplicación o conmutación de hardware sin interrupción](/images/es/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## ¿Cuál es la diferencia entre alta disponibilidad y tolerancia a fallos? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### Descripción general {#overview}

Este artículo explora los pros y los contras de un clúster de alta disponibilidad frente a un sistema tolerante a fallos, analizando las limitaciones del hardware, los fallos del software, RTO y RPO.

Las siguientes tablas comparativas explican en detalle la diferencia entre un sistema tolerante a fallos y el software de alta disponibilidad SafeKit.

Entre los sistemas tolerantes a fallos se encuentran los servidores tolerantes a fallos como Stratus ftServer, cuyos componentes de hardware redundantes funcionan en sincronía (lockstep) dentro de un único sistema. Stratus ztC Edge, una plataforma de dos nodos para sitios edge e industriales, y Stratus everRun, su equivalente de software para servidores x86 estándar, protegen máquinas virtuales en modo de alta disponibilidad, en el que la VM se reinicia en el otro nodo, o en modo tolerante a fallos, en el que la VM continúa en el otro nodo sin interrupción. VMware vSphere Fault Tolerance aplica el mismo principio a una máquina virtual: una VM secundaria se ejecuta en otro host y se mantiene sincronizada de forma continua con la VM principal. SafeKit es un clúster de alta disponibilidad por software que funciona en dos servidores estándar.

### ¿Qué es la alta disponibilidad? {#what-is-high-availability}

Un clúster de alta disponibilidad se basa en dos servidores. La aplicación crítica se reinicia en caso de fallos de hardware o software. Hay 2 tipos de clústeres: clústeres de hardware y clústeres de software.

Los clústeres de hardware se basan en discos compartidos, lo que genera dependencias entre los servidores y sus conexiones a las matrices de discos compartidos.

Los clústeres de software como SafeKit se basan en la replicación de datos en tiempo real y son independientes del hardware: se pueden implementar en servidores físicos o virtuales o en la nube.

### ¿Qué es la tolerancia a fallos? {#what-is-fault-tolerance}

Un sistema tolerante a fallos se basa en hardware especializado o en un hipervisor especializado para detectar un fallo de hardware y cambiar instantáneamente a un componente de hardware redundante sin reiniciar la aplicación.

Los sistemas tolerantes a fallos solo se ocupan de los fallos de hardware y no de los fallos de software, que son, con diferencia, la causa más común de inactividad del sistema.

## Ventajas y desventajas de la alta disponibilidad y la tolerancia a fallos {#pros-and-cons-of-high-availability-and-fault-tolerance}

Cuando se protegen aplicaciones críticas contra fallos, existen dos enfoques principales: **el clustering de software** y **los sistemas tolerantes a fallos**. Cada enfoque ofrece diferentes compensaciones en términos de coste, flexibilidad, tiempo de recuperación y requisitos de hardware. Comprender estas diferencias ayuda a elegir la solución adecuada para sus necesidades específicas.

**Comparación entre el clustering de software y los sistemas tolerantes a fallos**

Criterios | Clúster de alta disponibilidad de software | Sistema tolerante a fallos  
---|---|---  
Producto | [SafeKit en Windows y Linux](</es/>) | Productos tolerantes a fallos  
Hardware/hipervisor | No se necesita un servidor dedicado ni un hipervisor dedicado. Funciona con el hipervisor estándar y gratuito de Windows, Hyper-V, incluido en el kernel Windows para servidores y PC. Funciona con el hipervisor estándar y gratuito KVM (máquina virtual basada en kernel) integrado en el kernel principal Linux. Cada [servidor puede ser el servidor de conmutación por error del otro para múltiples aplicaciones](</es/architectures/active-active-cluster-real-time-replication/>). | Hardware dedicado o hipervisor dedicado. El servidor secundario está dedicado a la ejecución de la misma aplicación sincronizada a nivel de instrucción.  
Fallo de software | Soportado: la aplicación se reinicia en el otro servidor, en otro entorno de sistema operativo. | No compatible: la misma excepción de software se produce en ambos servidores al mismo tiempo, en el mismo sistema operativo.  
Actualización/reparación fluida de la aplicación y el sistema operativo | Sí. Es posible realizar una actualización/corrección fluida de la aplicación y el sistema operativo servidor por servidor. Las versiones N y N+1 pueden coexistir. | No, la misma aplicación y la misma imagen del sistema operativo en ambos servidores.  
RTO/RPO | Con SafeKit, el tiempo de recuperación es de aproximadamente 1 minuto: es el tiempo necesario para detectar el fallo y reiniciar la aplicación. Véase [RTO](</es/best-practises/what-is-rpo-and-rto-with-examples/>). Con SafeKit, no hay pérdida de datos porque la replicación es síncrona. Véase [RPO](</es/best-practises/what-is-rpo-and-rto-with-examples/>). | El tiempo de recuperación (RTO) de un sistema tolerante a fallos es cero. La aplicación no se reinicia en caso de fallo y continúa su ejecución en el servidor secundario. La pérdida de datos (RPO) también es cero.  
Flexibilidad | Puede ejecutarse en cualquier tipo de servidor con sistemas operativos Windows y Linux estándar | Depende del hardware o de los hipervisores específicos  
Adecuado para | [Editores de software que deseen añadir una sencilla opción de alta disponibilidad a su aplicación](</es/use-cases/application-clustering-software/>) | Entorno en el que el fallo del hardware es la principal preocupación  
  
**En resumen**, la alta disponibilidad de software con SafeKit proporciona una solución rentable y flexible que se ejecuta en hardware estándar y admite actualizaciones continuas, con un tiempo de inactividad casi nulo (RTO ~1 minuto) y cero pérdida de datos. Los sistemas tolerantes a fallos ofrecen una conmutación por error instantánea (RTO = 0), pero requieren hardware dedicado y carecen de flexibilidad para actualizaciones de software independientes.

## Preguntas frecuentes: clúster HA o sistema tolerante a fallos {#faq-ha-cluster-vs-fault-tolerant-server}

### ¿Puede un clúster HA por software sustituir a Stratus ftServer o a VMware vSphere Fault Tolerance? {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**Depende de su riesgo principal.** Un servidor tolerante a fallos como Stratus ftServer, al igual que VMware vSphere Fault Tolerance para una máquina virtual, está diseñado para enmascarar los fallos de hardware o de host sin reiniciar la aplicación (RTO = 0). Stratus ztC Edge y everRun permiten elegir, para cada máquina virtual, entre un modo de alta disponibilidad, con reinicio en el otro nodo, y un modo tolerante a fallos, sin interrupción. Un clúster HA por software como SafeKit reinicia la aplicación en un segundo servidor estándar en aproximadamente un minuto, sin pérdida de datos gracias a la replicación síncrona. También cubre los fallos de software y permite actualizar los servidores uno tras otro.

Stratus, ftServer, ztC Edge y everRun son marcas comerciales de sus respectivos propietarios. VMware y vSphere son marcas comerciales de Broadcom Inc.


{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}