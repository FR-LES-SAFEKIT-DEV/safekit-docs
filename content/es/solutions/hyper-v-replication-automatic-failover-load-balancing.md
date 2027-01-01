---
title: "Clúster de failover Hyper-V sin disco compartido"
canonical: "https://safekit.eviden.com/es/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidad de Hyper-V con SafeKit: replicación síncrona y conmutación automática de VM en 2 servidores, sin SAN, testigo ni Active Directory."
category: "solutions"
lang: "es"
topics: "Qué protege SafeKit en una implementación de Hyper-V, Cómo funciona el módulo hyperv.safe, Qué ocurre durante una conmutación por error de Hyper-V, Alta disponibilidad nativa de Hyper-V y SafeKit, Comparativa de las soluciones de HA de VM del mercado, Cuándo SafeKit no es la opción adecuada para Hyper-V, Preguntas frecuentes sobre la alta disponibilidad de Hyper-V, Páginas relacionadas"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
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
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Clúster de failover Hyper-V sin disco compartido {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidad de Hyper-V sin SAN: SafeKit replica las máquinas virtuales en tiempo real entre dos servidores y las reinicia automáticamente en caso de fallo.

</div>

![Alta disponibilidad de máquinas virtuales con SafeKit: máquinas virtuales replicadas entre dos hosts de hipervisor y reiniciadas en el segundo tras un fallo](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Clúster de alta disponibilidad Hyper-V de SafeKit: replicación de VM en tiempo real y conmutación por error automática](/images/es/safekit-vm-repli-720-720.svg "w:512")

## Qué protege SafeKit en una implementación de Hyper-V {#safekit-hyperv-ha-cluster}

El rol de Hyper-V está instalado en ambos servidores Windows. SafeKit replica la carpeta de cada máquina virtual (VM). Esta carpeta debe contener **todos los archivos de la VM**:

  * la **configuración de la VM** (`.vmcx`, `.vmrs`),
  * los **discos duros virtuales** (`.vhdx`),
  * los **puntos de control de producción** de la VM.

La VM se crea en un solo servidor. En el otro servidor, solo se crea su carpeta vacía. En la conmutación por error, SafeKit registra la VM en Hyper-V en el otro servidor a partir de la configuración replicada y, a continuación, la inicia.

La replicación es síncrona y a nivel de byte, con los permisos NTFS de los archivos. Una escritura en el disco virtual solo se confirma cuando está en ambos servidores, por lo que no se pierde ningún dato escrito por la VM (RPO = 0).

La VM conserva su propia dirección IP. Tras una conmutación por error, se reinicia en el otro servidor con la misma dirección IP: no se configura ninguna dirección IP virtual. Ambos servidores deben estar en la misma LAN o VLAN, con los mismos nombres de conmutadores virtuales.

Cada VM se ejecuta en su propio módulo SafeKit (hasta 32 VM). Usted elige el servidor primario de cada VM, por lo que ambos servidores pueden ejecutar VM (activo-activo).

<a class="btn-quick-install" href="/es/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Guía de instalación rápida: Hyper-V (hyperv.safe) ></a>

## Cómo funciona el módulo hyperv.safe {#hyperv-safe-module}

El módulo **hyperv.safe** es una configuración de SafeKit lista para usar con Hyper-V en Windows. Usted define algunos valores en la consola web de SafeKit:

| Parámetro | Valor en hyperv.safe |
|---|---|
| `VM_PATH` | La raíz de las carpetas replicadas, por ejemplo `D:\Repli-Hyper-V`. |
| `VM_NAME` | El nombre Hyper-V de la VM, por ejemplo `VM1`. SafeKit replica la carpeta `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` y `FORCE_STOP` | `stop` por defecto: el sistema operativo invitado se apaga. `save` guarda el estado de la VM y `off` la apaga de forma inmediata. |
| Inicio | `start_prim` inicia el servicio de administración de Hyper-V, registra la VM si aún no se conoce en este servidor y la inicia. Si un inicio normal falla, elimina el estado guardado e inicia de nuevo la VM. |
| Inicio en el arranque | SafeKit establece la **Automatic Start Action** de la VM en **Nothing**: es SafeKit quien inicia la VM, no el host Hyper-V. |
| Checker de VM | Un checker personalizado (`vmcheck.ps1`) utiliza el **Hyper-V Heartbeat Service** de la VM. Si la VM deja de responder (bloqueada, caída o detenida), SafeKit la reinicia en el mismo servidor. Tras 3 reinicios en 24 horas, la VM se conmuta al otro servidor. Con la acción `stopstart`, se conmuta de inmediato. El checker espera 50 segundos a que arranque la VM (`-InitialGrace 10`, en pasos de 5 segundos). |
| VM existente | Si los archivos de una VM están en varias carpetas, exporte la VM a una sola carpeta e impórtela de nuevo. El script `preparevm.ps1` del módulo lo hace por usted. |

La carpeta replicada debe estar en un volumen **NTFS**: ReFS no se admite. Utilice solo **puntos de control de producción**: los puntos de control estándar no se admiten.

Los scripts del módulo son genéricos para cualquier VM Hyper-V. No es necesario escribir scripts. Si necesita una secuencia específica, puede personalizarlos desde la consola web.

### Proteger las aplicaciones que se ejecutan en la VM {#hyperv-applications-in-the-vm}

Con la alta disponibilidad a nivel de VM, SafeKit reinicia toda la VM: el sistema operativo, las aplicaciones y sus datos. No es necesario conocer las aplicaciones.

El checker de VM detecta que la VM está detenida, caída o bloqueada. No ve una aplicación que falla dentro de una VM en ejecución. Para detectarla:

  * **Checker TCP:** añada un checker TCP en la dirección IP de la VM y el puerto de la aplicación.
  * **Checker personalizado:** añada un script que pruebe la aplicación, por ejemplo con una consulta SQL o una petición HTTP.

Cuando un checker detecta un fallo, SafeKit reinicia la VM en el mismo servidor o la conmuta al otro servidor.

## Qué ocurre durante una conmutación por error de Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **Funcionamiento normal:** la VM se ejecuta en el servidor primario. SafeKit replica en tiempo real cada escritura en los archivos de la VM hacia el servidor secundario.
  2. **Fallo:** si el servidor primario se detiene, el servidor secundario lo detecta (30 segundos por defecto). Si la VM deja de responder al heartbeat de Hyper-V, SafeKit primero la reinicia en el mismo servidor.
  3. **Conmutación por error:** el servidor secundario registra la VM en Hyper-V, si es necesario, y la inicia a partir de su copia actualizada de los archivos de la VM.
  4. **Recuperación:** el sistema operativo invitado arranca como tras un corte de corriente. Los sistemas de archivos y las bases de datos de la VM realizan su recuperación normal tras una caída. Como cada escritura se replicó de forma síncrona, no se pierde ningún dato confirmado.
  5. **Failback:** cuando el primer servidor vuelve, SafeKit resincroniza en segundo plano solo los datos modificados. La VM sigue funcionando durante este tiempo.

El tiempo de conmutación por error es el tiempo de detección más el tiempo de arranque de la VM.

Desde la consola web, también puede mover una VM al otro servidor para un mantenimiento planificado. SafeKit apaga correctamente la VM y la inicia en el otro servidor. No es una migración en vivo: la VM se reinicia.

## Alta disponibilidad nativa de Hyper-V y SafeKit {#safekit-hyperv-ha-comparison}

Windows Server ofrece opciones nativas de alta disponibilidad para Hyper-V. Son la opción adecuada para clústeres grandes, con muchos hosts y migración en vivo. **SafeKit** es más sencillo cuando se quiere un clúster Hyper-V de 2 servidores sin almacenamiento compartido, sin testigo de quórum y sin Active Directory.

Solución | Conmutación automática | Infraestructura mínima | Observaciones  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering en un SAN | Sí | 2 servidores + almacenamiento compartido + testigo de quórum | Active Directory normalmente necesario (clústeres de grupo de trabajo admitidos para Hyper-V desde Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Sí | 2 servidores + testigo de quórum | Edición Datacenter de Windows Server  
Hyper-V Replica | No: conmutación manual | 2 servidores | Replicación asíncrona, cada 30 segundos, 5 o 15 minutos: los datos recientes pueden perderse  
SafeKit | Sí | 2 servidores | Replicación síncrona de archivos y conmutación de VM en un solo producto; sin testigo, sin Active Directory; Hyper-V en Windows Server o Windows 11

{{%  insert-safekit-comparison-vm-ha-es  %}}

## Cuándo SafeKit no es la opción adecuada para Hyper-V {#safekit-ha-limitations}

  * **Necesita más de dos hosts o migración en vivo entre muchos hosts:** utilice Windows Server Failover Clustering con almacenamiento compartido o Storage Spaces Direct.
  * **La aplicación no admite un reinicio de la VM:** una conmutación por error de SafeKit reinicia la VM. Para una conmutación más corta, proteja la propia aplicación con un módulo a nivel de aplicación, por ejemplo el módulo [SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **Los archivos de la VM están en ReFS o usan puntos de control estándar:** muévalos a un volumen NTFS y utilice puntos de control de producción.
  * **Los dos sitios están muy alejados:** la replicación síncrona requiere una latencia baja, normalmente un tiempo de ida y vuelta inferior a 5 ms. Con una latencia alta, utilice una replicación asíncrona, como Hyper-V Replica.
  * **Las VM son muy grandes:** tras un fallo, la resincronización tarda unas 3 horas por TB en una red de 1 Gb/s y alrededor de 1 hora por TB a 10 Gb/s.

Consulte todas las limitaciones en la [guía de instalación rápida de Hyper-V](/es/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## Preguntas frecuentes sobre la alta disponibilidad de Hyper-V {#hyperv-ha-faq}

### ¿Necesito Active Directory, un SAN o un testigo de quórum? {#hyperv-no-ad-san-witness}

No. SafeKit no utiliza Windows Server Failover Clustering. Los dos servidores pueden estar en un grupo de trabajo, solo con discos locales. Un checker split-brain sustituye al testigo de quórum.

### ¿Pueden ambos servidores ejecutar VM al mismo tiempo? {#hyperv-active-active}

Sí. Implemente un módulo hyperv.safe para cada VM y elija su servidor primario. Por ejemplo, la VM 1 se ejecuta en el servidor 1 y la VM 2 en el servidor 2. Cada VM se replica en el otro servidor y se conmuta de forma independiente.

### ¿Conserva la VM su dirección IP tras una conmutación por error? {#hyperv-ip-address}

Sí. La VM se reinicia en el otro servidor con la misma dirección IP. Ambos servidores deben estar en la misma LAN o VLAN, y los conmutadores virtuales que usa la VM deben tener los mismos nombres en ambos servidores.

### ¿Qué supervisa el checker de VM? {#hyperv-heartbeat-checker}

Utiliza el Hyper-V Heartbeat Service, un servicio de integración que se ejecuta en la VM. Si la VM no responde al heartbeat, SafeKit la reinicia. Para un mantenimiento, suspenda el checker antes de detener la VM o de restaurar un punto de control.

### ¿Qué sistemas operativos invitados se admiten? {#hyperv-guest-os}

SafeKit no depende del sistema operativo invitado. Replica los archivos de la VM e inicia la VM con Hyper-V, por lo que las VM Windows y Linux se protegen de la misma manera. El checker de VM utiliza el Hyper-V Heartbeat Service: mantenga habilitados los servicios de integración de Hyper-V en la VM. Están integrados en Windows y en los kernels de Linux recientes.

### ¿Puedo proteger la aplicación que se ejecuta dentro de la VM? {#hyperv-application-protection}

Sí. Consulte [Proteger las aplicaciones que se ejecutan en la VM](#hyperv-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guía de instalación rápida: Hyper-V (hyperv.safe)](/es/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Alta disponibilidad de KVM](/es/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Arquitectura del clúster mirror: replicación en tiempo real y conmutación por error](/es/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidad a nivel de VM o a nivel de aplicación: ¿cuál elegir?](/es/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidad de SQL Server](/es/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de Oracle](/es/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidad de PostgreSQL](/es/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas las soluciones de alta disponibilidad de SafeKit](/es/solutions/)

Microsoft, Windows Server y Hyper-V son marcas del grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-es  %}}