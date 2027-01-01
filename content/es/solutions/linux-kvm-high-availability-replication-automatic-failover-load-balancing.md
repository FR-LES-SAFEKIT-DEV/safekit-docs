---
title: "Clúster de failover Linux KVM sin disco compartido"
canonical: "https://safekit.eviden.com/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidad de KVM con SafeKit: replicación síncrona y conmutación por error automática de VM Linux KVM en 2 servidores, sin SAN, Ceph ni DRBD."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de KVM, Cómo funciona el módulo kvm.safe, Qué ocurre durante una conmutación por error de KVM, Alta disponibilidad nativa de KVM y SafeKit, Comparativa de las soluciones de HA de VM del mercado, Cuándo SafeKit no es la opción adecuada para KVM, Preguntas frecuentes sobre la alta disponibilidad de KVM, Páginas relacionadas"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidad de máquinas virtuales con SafeKit: máquinas virtuales replicadas entre dos hosts de hipervisor y reiniciadas en el segundo tras un fallo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Clúster de failover Linux KVM sin disco compartido {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad de KVM sin SAN: SafeKit replica las máquinas virtuales Linux en tiempo real entre dos servidores y las reinicia automáticamente en caso de fallo.

</div>

![Alta disponibilidad de máquinas virtuales con SafeKit: máquinas virtuales replicadas entre dos hosts de hipervisor y reiniciadas en el segundo tras un fallo](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Clúster de alta disponibilidad KVM de SafeKit: replicación de VM en tiempo real y conmutación por error automática](/images/es/safekit-kvm-repli-720-720.svg "w:512")

## Qué protege SafeKit en una implementación de KVM {#safekit-kvm-ha-cluster}

KVM y libvirt están instalados en ambos servidores Linux. SafeKit replica la carpeta de cada máquina virtual (VM), que contiene:

  * los **discos virtuales** de la VM (archivos de imagen `.qcow2` o raw),
  * opcionalmente, los **metadatos de las instantáneas** (snapshots) libvirt de la VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

La definición de la VM (el archivo XML de libvirt) no se replica. Usted define la VM en ambos servidores con `virsh define`, a partir del mismo archivo XML. Cuando cambie la configuración de la VM en un servidor, aplíquela también en el otro servidor.

La replicación es síncrona y a nivel de byte. Una escritura en el disco virtual solo se confirma cuando está en ambos servidores, por lo que no se pierde ningún dato escrito por la VM (RPO = 0).

La VM conserva su propia dirección IP. Tras una conmutación por error, se reinicia en el otro servidor con la misma dirección IP: no se configura ninguna dirección IP virtual. Ambos servidores deben estar en la misma LAN o VLAN.

Cada VM se ejecuta en su propio módulo SafeKit (hasta 32 VM). Usted elige el servidor primario de cada VM, por lo que ambos servidores pueden ejecutar VM (activo-activo).

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Guía de instalación rápida: KVM (kvm.safe) ></a>

## Cómo funciona el módulo kvm.safe {#kvm-safe-module}

El módulo **kvm.safe** es una configuración de SafeKit lista para usar con KVM en Linux. Usted define dos valores en la consola web de SafeKit, `VM_PATH` y `VM_NAME`:

| Parámetro | Valor en kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` por defecto: la raíz de las carpetas replicadas. |
| `VM_NAME` | `vm1` por defecto: el nombre libvirt de la VM. SafeKit replica la carpeta `VM_PATH/VM_NAME`. |
| Inicio | `start_prim` ejecuta `virsh start` y comprueba que la VM alcanza el estado `running`. Si no es así, SafeKit registra el error y detiene el módulo. |
| Parada | `stop_prim` ejecuta `virsh shutdown`: el sistema operativo invitado se apaga correctamente. Una parada forzada ejecuta `virsh destroy --graceful`. |
| Checker de VM | Un checker personalizado (`vmcheck`) lee el estado de la VM con `virsh domstate` cada 5 segundos. Si la VM no está en ejecución, SafeKit la reinicia en el mismo servidor. Tras 3 reinicios en 24 horas, la VM se conmuta al otro servidor. Con la acción `stopstart`, se conmuta de inmediato. |
| Inicio en el arranque | Desactive el inicio automático libvirt de la VM en ambos servidores (`virsh autostart <VM> --disable`): es SafeKit quien inicia la VM. |
| Instantáneas | Para replicar las instantáneas libvirt de la VM, active la segunda carpeta replicada del módulo (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Antes de configurar el módulo, coloque cada VM en su propia carpeta: por ejemplo, mueva `vm1.qcow2` a `/var/lib/libvirt/images/vm1/` y cambie la ruta del disco con `virsh edit`. Configure la caché del disco como `none` (`cache='none'`) para garantizar la integridad de los datos tras una caída.

Los scripts `start_prim` y `stop_prim` son genéricos para cualquier VM KVM. No es necesario escribir scripts. Si necesita una secuencia específica, puede personalizarlos desde la consola web.

### Proteger las aplicaciones que se ejecutan en la VM {#kvm-applications-in-the-vm}

Con la alta disponibilidad a nivel de VM, SafeKit reinicia toda la VM: el sistema operativo, las aplicaciones y sus datos. No es necesario conocer las aplicaciones.

El checker de VM detecta que la VM está detenida o se ha caído. No ve una aplicación que falla dentro de una VM en ejecución. Para detectarla:

  * **Checker TCP:** añada un checker TCP en la dirección IP de la VM y el puerto de la aplicación.
  * **Checker personalizado:** añada un script que pruebe la aplicación, por ejemplo con una consulta SQL o una petición HTTP.

Cuando un checker detecta un fallo, SafeKit reinicia la VM en el mismo servidor o la conmuta al otro servidor.

## Qué ocurre durante una conmutación por error de KVM {#safekit-kvm-ha-how-it-works}

  1. **Funcionamiento normal:** la VM se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en sus discos virtuales hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si la VM se detiene o se cae, SafeKit primero la reinicia en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario inicia la VM con `virsh start`, a partir de su copia actualizada de los discos virtuales.
  4. **Recuperación:** el sistema operativo invitado arranca como tras un corte de corriente. Los sistemas de archivos y las bases de datos de la VM realizan su recuperación normal tras una caída. Como cada escritura se replicó de forma síncrona, no se pierde ningún dato confirmado.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. La VM sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque de la VM.

Desde la consola web, también puede mover una VM al otro servidor para un mantenimiento planificado. SafeKit apaga correctamente la VM y la inicia en el otro servidor. No es una migración en vivo: la VM se reinicia.

## Alta disponibilidad nativa de KVM y SafeKit {#safekit-kvm-ha-comparison}

Linux ofrece varias pilas de alta disponibilidad para KVM. Son la opción adecuada para clústeres grandes, con muchos hosts y migración en vivo. **SafeKit** es más sencillo cuando se quiere un clúster KVM de 2 servidores sin almacenamiento compartido, sin almacenamiento distribuido y sin dispositivo de quórum.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
Pacemaker + DRBD | Sí | 2 servidores + fencing (STONITH), a menudo un dispositivo de quórum | Varios componentes que configurar: Corosync, Pacemaker, DRBD, recurso libvirt  
Proxmox VE HA + Ceph | Sí | 3 servidores | Almacenamiento distribuido (Ceph)  
Proxmox VE HA + replicación ZFS | Sí | 3 servidores (o 2 + un QDevice externo) | Replicación asíncrona, con un intervalo de un minuto o más: los datos escritos desde la última replicación pueden perderse  
SafeKit | Sí | 2 servidores | Replicación síncrona de archivos y conmutación de VM en un solo producto; sin dispositivo de quórum

{{%  insert-safekit-comparison-vm-ha-es  %}}

## Cuándo SafeKit no es la opción adecuada para KVM {#safekit-ha-limitations}

  * **Necesita más de dos hosts o migración en vivo entre muchos hosts:** utilice un clúster KVM con almacenamiento compartido o distribuido, como Proxmox VE con Ceph.
  * **La aplicación no admite un reinicio de la VM:** una conmutación por error de SafeKit reinicia la VM. Para una conmutación más corta, proteja la propia aplicación con un módulo a nivel de aplicación, por ejemplo el módulo [PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/) o [MySQL](/es/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **Los discos virtuales no son archivos:** SafeKit replica carpetas de archivos. Los discos de VM almacenados en volúmenes lógicos LVM, Ceph RBD o LUN iSCSI deben convertirse primero en archivos de imagen.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona.
  * **Las VM son muy grandes:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Consulte todas las limitaciones en la [guía de instalación rápida de KVM](/es/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de KVM {#kvm-ha-faq}

### ¿Necesito almacenamiento compartido, Ceph o DRBD? {#kvm-no-shared-storage}

No. SafeKit replica los archivos de la VM entre los discos locales de los dos servidores. No hay SAN, ni almacenamiento distribuido, ni una capa de replicación independiente que gestionar.

### ¿Pueden ambos servidores ejecutar VM al mismo tiempo? {#kvm-active-active}

Sí. Implemente un módulo kvm.safe para cada VM y elija su servidor primario. Por ejemplo, la VM 1 se ejecuta en el servidor 1 y la VM 2 en el servidor 2. Cada VM se replica en el otro servidor y se conmuta de forma independiente.

### ¿Conserva la VM su dirección IP tras una conmutación por error? {#kvm-ip-address}

Sí. La VM se reinicia en el otro servidor con la misma dirección IP. Ambos servidores deben estar en la misma LAN o VLAN.

### ¿Qué sistemas operativos invitados se admiten? {#kvm-guest-os}

SafeKit no depende del sistema operativo invitado. Replica los discos virtuales e inicia la VM con libvirt, por lo que las VM Linux y Windows se protegen de la misma manera.

### ¿Puedo proteger la aplicación que se ejecuta dentro de la VM? {#kvm-application-protection}

Sí. Consulte [Proteger las aplicaciones que se ejecutan en la VM](#kvm-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: KVM (kvm.safe)](/es/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Alta disponibilidad de Hyper-V](/es/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad a nivel de VM o a nivel de aplicación: ¿cuál elegir?](/es/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

{{%  insert-safekit-4-buttons-es  %}}