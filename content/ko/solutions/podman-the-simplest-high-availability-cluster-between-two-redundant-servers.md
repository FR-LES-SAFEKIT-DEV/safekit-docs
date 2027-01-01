---
title: "데이터 손실 없는 Podman 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "SafeKit을 이용한 Podman 고가용성: 동기 복제, 페일오버, 서버 2대에서의 액티브/액티브를 제공하는 Kubernetes의 간단한 대안입니다."
category: "solutions"
lang: "ko"
topics: "SAN이 필요 없는 SafeKit mirror 클러스터와 Podman의 작동 방식, Podman 배포에서 SafeKit이 보호하는 대상, Podman용 mirror.safe 모듈을 구성하는 방법, Podman용 SafeKit mirror 클러스터는 어떻게 작동합니까?, 비교: SafeKit과 컨테이너 오케스트레이터(Kubernetes/Docker Swarm/Nomad), 비교: SAN이 필요 없는 SafeKit 클러스터와 기존 Podman HA, 비교: SafeKit과 오픈 소스 Linux HA(Pacemaker/Corosync/DRBD), SafeKit이 Podman에 적합하지 않은 경우, FAQ: SafeKit은 Podman의 고가용성을 어떻게 구현합니까?, 관련 페이지"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# 데이터 손실 없는 Podman 고가용성 {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit을 이용한 Podman 고가용성: 동기 복제, 페일오버, 서버 2대에서의 액티브/액티브를 제공하는 Kubernetes의 간단한 대안입니다.

</div>

![SafeKit 컨테이너 고가용성: 두 서버 간 컨테이너를 실시간 복제하고 자동 장애 조치 수행](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Podman 액티브/액티브 클러스터: 컨테이너 1은 서버 1에서, 컨테이너 2는 서버 2에서 기본으로 실행되며 각각 다른 서버로 실시간 복제됩니다](/images/ko/safekit-podman-active-active-720-720.svg "w:512")

**SafeKit의 SAN 불필요 아키텍처를 사용한 Podman 컨테이너의 고가용성.**

동일한 2노드 클러스터에서 여러 컨테이너를 실행할 수 있습니다. **mirror.safe** 모듈을 서로 다른 이름으로 여러 번 배포하여 컨테이너 또는 컨테이너 그룹마다 모듈 하나를 사용합니다. 각 모듈에는 자체 가상 IP 주소, 복제 디렉터리 및 재시작 스크립트가 있습니다.

각 모듈은 해당 컨테이너의 데이터를 실시간으로 복제하고 독립적으로 페일오버합니다. 컨테이너 1은 서버 1에서, 컨테이너 2는 서버 2에서 실행할 수 있습니다. 두 서버가 모두 활성 상태이며 부하를 분담합니다. 이것이 **액티브/액티브 클러스터**입니다. 한 서버에 장애가 발생하면 다른 서버가 모든 컨테이너를 실행합니다.

SafeKit 웹 콘솔에서 부하를 분산하기 위해 각 모듈을 한 서버에서 다른 서버로 이동할 수 있습니다. 페일오버 후 한 서버가 모든 컨테이너를 단독으로 실행할 수 있도록 각 서버의 용량을 산정하십시오. 하나의 클러스터에서 최대 32개의 mirror 모듈을 실행할 수 있습니다.

이는 서버가 2대인 사이트를 위한 **Kubernetes**의 간단한 대안입니다. 명확한 제한이 있습니다. 부하 분산은 정적이며(각 컨테이너를 실행할 서버를 사용자가 결정), 클러스터는 2노드뿐이고, 컨테이너의 자동 스케줄링이나 자동 확장은 없습니다. 그 대신 배포와 운영이 훨씬 간단합니다. 컨트롤 플레인, 3노드 etcd 쿼럼, Ingress 또는 분산 스토리지 계층을 관리할 필요가 없습니다. 서버 2대에서 Kubernetes가 필요한 경우 [단 2개 노드로 구현하는 Kubernetes K3s 고가용성](</ko/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>)을 참조하십시오.

## SAN이 필요 없는 SafeKit mirror 클러스터와 Podman의 작동 방식 {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit은 컨테이너를 위한 간단한 고가용성 솔루션입니다. 로컬 또는 엣지 워크로드에 **Kubernetes**가 너무 무겁거나 복잡하다고 생각하는 조직을 위해 설계되었습니다.

**SafeKit**은 Linux에서 **Podman용 2노드 고가용성 클러스터**를 하나의 소프트웨어로 제공합니다. 직접 구축해야 하는 복잡한 Linux HA 스택, 즉 노드 멤버십을 위한 **Corosync**, 리소스 관리를 위한 **Pacemaker**, 블록 수준 복제를 위한 **DRBD**를 대체합니다.

SafeKit은 실시간 동기식 복제와 **자동으로 전환되는 가상 IP 주소**를 사용합니다. 그 결과 **SAN이 필요 없는 클러스터**가 구성되며, 값비싼 공유 스토리지가 필요하지 않습니다. 클라이언트는 투명하게 재연결되고, 페일오버는 빠르고 자동으로 이루어지며, **데이터 손실이 없습니다(RPO=0)**.

  * ✅ **Kubernetes 대안:** Kubernetes 네트워킹(Ingress, 로드 밸런서)과 오케스트레이션 없이 컨테이너의 고가용성을 제공합니다.
  * ✅ **간단한 아키텍처:** 하나의 소프트웨어가 Corosync, Pacemaker, DRBD를 대체합니다.
  * ✅ **공유 스토리지 불필요:** 로컬 디스크와 바이트 수준 복제를 사용하는 SAN 불필요 아키텍처입니다.
  * ✅ **가상 IP(VIP) 자동 페일오버:** 페일오버 후 클라이언트가 투명하게 재연결됩니다.
  * ✅ **동기식 복제:** 두 노드 간 데이터 손실이 없습니다(RPO=0).
  * ✅ **자동 페일오버 및 페일백:** 수동 스크립트 없이 애플리케이션이 다른 노드에서 빠르게 재시작됩니다.



<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Podman용 HA 빠른 설치 가이드 ></a>

## Podman 배포에서 SafeKit이 보호하는 대상 {#what-safekit-protects-podman}

Podman은 두 서버에 모두 설치됩니다. Podman에는 데몬이 없습니다. 각 컨테이너는 일반 프로세스로 실행되므로 페일오버할 엔진 서비스가 없습니다. SafeKit은 컨테이너의 **영구 데이터**만 복제합니다.

  * **Podman 볼륨**(root가 실행하는 컨테이너의 경우 `/var/lib/containers/storage/volumes/<volume>/_data`),
  * 컨테이너에 마운트된 **호스트 폴더**(바인드 마운트),
  * 선택적으로, 복제 폴더에 보관하는 경우 **Quadlet 파일**, Compose 파일 또는 구성 파일.

컨테이너 스토리지 전체(`/var/lib/containers/storage`)를 복제하지 마십시오. 이 스토리지에는 각 서버의 이미지와 상태가 들어 있습니다.

컨테이너 **이미지**는 복제되지 않습니다. 두 서버에서 각각 또는 같은 레지스트리에서 같은 태그로 이미지를 가져옵니다. 두 서버에서 컨테이너를 시작하지 않고 생성합니다. 예를 들어 `podman create`를 사용합니다.

클라이언트는 **가상 IP 주소**를 통해 애플리케이션에 연결합니다. 페일오버 후 클라이언트는 다른 서버의 같은 주소로 다시 연결합니다.

## Podman용 mirror.safe 모듈을 구성하는 방법 {#podman-mirror-safe-configuration}

Podman은 SafeKit과 함께 제공되는 범용 **mirror.safe** 모듈을 사용합니다. SafeKit 웹 콘솔에서 몇 가지 값을 설정합니다.

| 설정 | Podman용 값 |
|---|---|
| 가상 IP 주소 | 클라이언트가 사용하는 주소입니다. 컨테이너가 가상 IP 주소에서 응답하도록 컨테이너의 포트를 호스트의 모든 주소에 게시합니다(기본값 `-p 8080:80`). |
| 복제 폴더 | Podman 볼륨의 `_data` 폴더(`podman volume inspect <volume>`로 경로 확인)와 바인드 마운트된 호스트 폴더입니다. |
| `start_prim` 스크립트 | 컨테이너를 시작합니다. 예: `podman start <container>`, `podman pod start <pod>` 또는 Quadlet으로 정의한 컨테이너의 경우 `systemctl start <container>.service`. |
| `stop_prim` 스크립트 | 컨테이너를 중지합니다. 예: `podman stop <container>`, `podman pod stop <pod>` 또는 `systemctl stop <container>.service`. |
| 부팅 시 시작 | 컨테이너가 부팅 시 시작되면 안 됩니다. 컨테이너는 SafeKit이 기본 서버에서만 시작합니다. Quadlet을 사용하는 경우 컨테이너를 부팅 타깃에 추가하지 마십시오. |
| SELinux | SELinux가 바인드 마운트된 폴더에 대한 액세스를 차단하면 `--security-opt label=disable`로 컨테이너를 시작하거나, 두 서버에서 `:Z` 옵션으로 폴더의 레이블을 다시 지정합니다. |

SafeKit은 기본 서버에서 `start_prim`을 실행하고, 페일오버 또는 스위치오버 전에 `stop_prim`을 실행합니다. 이 스크립트에는 어떤 명령이든 넣을 수 있습니다. 예를 들어 여러 컨테이너나 포드를 정해진 순서로 시작할 수 있습니다.

**루트리스 컨테이너:** 사용자의 볼륨은 `~/.local/share/containers/storage/volumes/`에 있습니다. 이 폴더들을 복제하고 `start_prim`에서 해당 사용자로 컨테이너를 시작합니다. 예: `runuser -l <user> -c "podman start <container>"`.

### 컨테이너에서 실행되는 애플리케이션 보호 {#podman-application-checkers}

  * **애플리케이션당 모듈 하나:** 한 애플리케이션의 컨테이너 또는 포드(예: 웹 서버와 해당 데이터베이스)를 볼륨과 함께 같은 모듈에 넣습니다. SafeKit은 이 컨테이너들을 함께 시작하고 중지하며 함께 페일오버합니다.
  * **애플리케이션 체커:** 가상 IP 주소와 애플리케이션 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 HTTP 요청이나 SQL 쿼리 등으로 애플리케이션을 테스트하거나, `podman ps`로 컨테이너가 실행 중인지 확인하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 서버에서 컨테이너를 다시 시작하거나 다른 서버로 페일오버합니다.

## Podman용 SafeKit mirror 클러스터는 어떻게 작동합니까? {#safekit-mirror-cluster}

  1. **정상 작동:** 컨테이너는 기본 서버에서 실행됩니다. SafeKit은 컨테이너의 볼륨과 폴더에 대한 모든 쓰기를 보조 서버에 실시간으로 동기식 복제합니다(RPO = 0).
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). 체커가 애플리케이션 장애를 감지하면 SafeKit은 먼저 같은 서버에서 컨테이너를 다시 시작합니다.
  3. **페일오버:** 보조 서버가 가상 IP 주소를 인계받고 `start_prim`을 실행합니다. 컨테이너는 최신 상태의 볼륨에서 시작됩니다.
  4. **복구:** 컨테이너의 애플리케이션은 정전 후와 같이 시작됩니다. 모든 쓰기가 동기식으로 복제되었으므로 커밋된 데이터는 손실되지 않습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 컨테이너는 계속 실행됩니다.

페일오버 시간은 감지 시간에 컨테이너 시작 시간을 더한 값입니다.

복제, 하트비트 및 스플릿 브레인 방지에 대한 자세한 내용은 [mirror 클러스터 아키텍처](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)를 참조하십시오.

## 비교: SafeKit과 컨테이너 오케스트레이터(Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

기준 | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
HA를 위한 최소 노드 수 | 2 | 컨트롤 플레인 노드 3개(etcd 쿼럼) | 매니저 3개(Raft 쿼럼) | 서버 3대(Raft 쿼럼)  
영구 데이터 복제 | 내장: 동기 복제 | 별도 스토리지 계층: SAN/NAS 또는 분산 스토리지(CSI) | 외부 스토리지(볼륨 플러그인 또는 CSI) | 외부 스토리지(CSI 플러그인)  
부하 분산 | 정적: 각 컨테이너의 서버를 사용자가 선택 | 자동 스케줄링 및 확장 | 복제된 서비스의 자동 스케줄링 | 자동 스케줄링  
배포 및 운영 | 간단함: 단일 제품과 웹 콘솔 | 복잡함: 컨트롤 플레인, 네트워크, 스토리지 관리 필요 | Kubernetes보다 간단함 | Kubernetes보다 간단함  

Kubernetes는 The Linux Foundation의 등록 상표입니다. Docker 및 Docker Swarm은 Docker, Inc.의 상표입니다. HashiCorp 및 Nomad는 HashiCorp, Inc.의 상표입니다. DRBD는 LINBIT의 등록 상표입니다.

## 비교: SAN이 필요 없는 SafeKit 클러스터와 기존 Podman HA {#safekit-podman-comparison}

기능 | 기존 HA(Kubernetes / 공유 스토리지) | SafeKit(SAN 불필요 mirror)  
---|---|---  
스토리지 아키텍처 | 값비싼 **SAN 또는 NAS**(공유 디스크) 필요 | 비공유(shared-nothing): 로컬 디스크만 사용  
복제 유형 | 대부분 블록 수준(구성이 복잡함) | 바이트 수준 파일 복제(투명함)  
데이터 일관성 | 외부 스토리지의 안정성에 따라 달라짐 | 동기식 복제(RPO=0)  
네트워크 설정 | 복잡함(로드 밸런서, Ingress 등) | 가상 IP(VIP) 자동 페일오버  
필요한 기술 | 전문가(Kubernetes 및 클러스터링 전문가) | 간단함: 특별한 기술 불필요  
페일백 | 수동 또는 복잡한 재동기화 | 변경된 데이터의 자동 재동기화  
  
## 비교: SafeKit과 오픈 소스 Linux HA(Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

기능 | Linux HA 스택(Pacemaker + Corosync + DRBD) | SafeKit(SAN 불필요 mirror)  
---|---|---  
아키텍처 | 모듈형: 3개 이상의 개별 도구와 커널 모듈을 관리해야 합니다. | 올인원: 복제와 페일오버를 위한 하나의 소프트웨어입니다.  
복제 수준 | 블록 수준(DRBD): 전체 파티션 또는 디스크 볼륨을 복제합니다. | 바이트 수준(SafeKit): 파일 내부의 변경된 데이터만 복제합니다.  
구성 | 복잡함: 순서 제약 조건(가상 IP, 마운트), 복구 스크립트, 쿼럼/펜싱 규칙을 프로그래밍하려면 명령줄 전문 지식이 필요합니다. | 간단함: 웹 콘솔과 바로 사용할 수 있는 애플리케이션 모듈.  
펜싱(STONITH) | 데이터 손상을 방지하기 위해 필수: STONITH(Shoot The Other Node In The Head)는 펜스 장치를 통해 장애가 발생한 서버의 전원을 끄거나 재부팅합니다. 예를 들어 서버 관리 보드(IPMI/iDRAC/iLO), SBD를 사용하는 워치독 또는 클라우드 API가 있습니다. | 소프트웨어 기반: [추가 하드웨어 없이 스플릿 브레인을 해결합니다.](</ko/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
페일백 | 수동이며 기술적임: 재동기화 중 데이터 불일치 또는 스플릿 브레인의 위험이 있습니다. | 자동이며 투명함: 백그라운드 재동기화와 안전한 페일백.  
유지 관리 | 각 구성 요소를 업데이트하고 문제를 해결하려면 전문 기술이 필요합니다. | 시스템 관리자가 웹 콘솔로 쉽게 유지 관리할 수 있습니다.  

## SafeKit이 Podman에 적합하지 않은 경우 {#safekit-ha-limitations}

  * **자동 스케줄링, 자동 확장 또는 3개 이상의 노드가 필요한 경우:** Kubernetes 같은 오케스트레이터를 사용하십시오. SafeKit에서는 각 컨테이너 그룹을 실행할 서버를 사용자가 선택합니다.
  * **컨테이너가 스테이트리스인 경우:** 컨테이너가 데이터를 보관하지 않는다면 로드 밸런서 뒤에 여러 인스턴스를 두는 것으로 충분할 수 있습니다. SafeKit은 스테이트리스 애플리케이션을 위해 부하 분산 기능을 갖춘 [farm 클러스터](/ko/architectures/network-load-balancing-cluster/)도 제공합니다.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **데이터 볼륨이 매우 크거나 수백만 개의 파일이 있는 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다. 파일이 약 1,000,000개를 넘는 경우에도 더 오래 걸립니다.
  * **독립 모듈이 32개 넘게 필요한 경우:** SafeKit 클러스터는 최대 32개의 mirror 모듈을 실행합니다.

모든 제한 사항은 [Podman 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations)를 참조하십시오.

## FAQ: SafeKit은 Podman의 고가용성을 어떻게 구현합니까? {#how-safekit-implements-podman-ha}

### 두 대의 서버에서 Podman의 고가용성을 구현하려면 어떻게 해야 합니까? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit**은 공유 디스크 없이 두 대의 이중화 서버 간에 고가용성을 제공합니다. 컨테이너의 영구 데이터가 들어 있는 디렉터리의 **실시간 복제**를 구성합니다. 서버에 장애가 발생하면 SafeKit이 자동으로 페일오버하고 몇 초 안에 다른 서버에서 컨테이너를 재시작합니다.

### Podman 컨테이너의 자동 네트워크 페일오버는 어떻게 작동합니까? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit은 **자동으로 전환되는 가상 IP(VIP) 주소**를 사용합니다. 클라이언트는 이 단일 주소에 연결합니다. 기본 서버에 장애가 발생하면 SafeKit은 **Gratuitous ARP**를 사용하여 가상 IP를 다른 서버로 이동합니다. 그러면 클라이언트는 애플리케이션이 재시작된 서버의 동일한 IP 주소로 투명하게 재연결됩니다.

### Podman용 'SAN 불필요' 클러스터란 무엇입니까? {#what-is-a-sanless-cluster-for-podman}

**SAN이 필요 없는 클러스터**는 값비싼 SAN(스토리지 영역 네트워크)이나 NAS(네트워크 연결 스토리지) 없이 고가용성을 제공합니다. **SafeKit**은 **동기식 복제**를 사용하여 두 서버의 로컬 디스크 간에 데이터를 복사합니다. 공유 스토리지가 더 이상 단일 장애 지점이 아니며 **복구 시점 목표(RPO)는 0**입니다. 즉, 페일오버 중에 데이터가 손실되지 않습니다.

### Kubernetes 기술 없이 Podman 클러스터를 구축할 수 있습니까? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

예. 이 문서에서는 클러스터링 기술이나 Kubernetes 없이 [Podman 클러스터를 빠르게 구축하는 방법](</ko/quick-install/safekit-quick-installation-guide-with-podman/>)을 설명합니다. SafeKit **재시작 스크립트**가 컨테이너를 자동으로 시작하고 중지합니다. 이 솔루션은 Kubernetes보다 훨씬 쉽게 배포하고 유지 관리할 수 있습니다.

### SafeKit 복제는 DRBD와 같은 블록 수준 솔루션과 어떻게 다릅니까? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

DRBD와 같은 대부분의 SAN 불필요 솔루션은 **블록 수준 복제**를 사용합니다. **SafeKit**은 **파일 수준 복제**를 사용합니다. 이 방식은 애플리케이션에 투명합니다. 데이터를 새로운 복제 디스크 볼륨으로 옮길 필요가 없습니다. **시스템 디스크**에 있더라도 기존 애플리케이션 폴더를 복제 대상으로 구성하기만 하면 됩니다. 디스크 재구성이나 애플리케이션 변경 없이 애플리케이션이 이미 설치된 위치에서 고가용성이 구현됩니다.

### SafeKit은 다른 애플리케이션에도 고가용성을 제공할 수 있습니까? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

예. **SafeKit**은 **Windows 및 Linux**용 범용 고가용성 소프트웨어입니다. 모든 디렉터리, 서비스 또는 데이터베이스에 **실시간 복제 및 자동 페일오버**를 제공합니다. **Hyper-V 및 KVM 가상 머신**, **Podman**, **K3s**, **클라우드 애플리케이션** 등 다양한 기술을 지원합니다. SafeKit은 특수 하드웨어 없이 모든 IT 환경에서 중요한 워크로드를 보호합니다.

### 액티브/액티브 클러스터에서 여러 Podman 컨테이너를 실행할 수 있습니까? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

예. 컨테이너마다 서로 다른 이름으로 **mirror.safe** 모듈을 하나씩 배포합니다. 각 모듈은 자체 가상 IP 주소를 사용하여 해당 컨테이너를 독립적으로 복제하고 재시작합니다. 일부 컨테이너는 서버 1에서, 나머지는 서버 2에서 실행되므로 두 서버가 모두 활성 상태입니다. SafeKit 콘솔에서 부하를 분산하기 위해 각 컨테이너를 한 서버에서 다른 서버로 이동할 수 있습니다.

### SafeKit은 루트리스 Podman에서 작동합니까? {#podman-rootless}

예. 사용자의 홈 폴더에 저장된 볼륨을 복제하고 `start_prim` 스크립트에서 해당 사용자로 컨테이너를 시작합니다. 사용자와 그 구성은 두 서버에 모두 있어야 합니다.

### Quadlet과 systemd로 컨테이너를 관리할 수 있습니까? {#podman-quadlet-systemd}

예. 두 서버에서 Quadlet 파일로 컨테이너를 정의하되 부팅 시 활성화하지 않습니다. 그런 다음 생성된 서비스의 `systemctl start`와 `systemctl stop`을 `start_prim`과 `stop_prim`에 넣습니다.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: Podman (mirror.safe)](/ko/quick-install/safekit-quick-installation-guide-with-podman/)
  * [Docker 고가용성](/ko/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [2개 노드로 구현하는 Kubernetes K3s 고가용성](/ko/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [KVM 고가용성](/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

{{%  insert-safekit-4-buttons-ko  %}}
