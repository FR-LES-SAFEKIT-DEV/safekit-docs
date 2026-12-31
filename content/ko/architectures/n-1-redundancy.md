---
title: "N-1 이중화: N대 서버에 백업 서버 1대"
canonical: "https://safekit.eviden.com/ko/architectures/n-1-redundancy/"
description: "SafeKit N-1 이중화: N+1대 서버의 N개 애플리케이션이 단일 백업 서버를 공유하며, SAN 없이 실시간 복제와 자동 장애 조치를 제공합니다."
category: "architectures"
lang: "ko"
topics: "N개 서버에서 1개 서버로의 데이터 복제 및 애플리케이션 장애 조치를 통한 고가용성"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 52 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "SafeKit N-1 이중화: 세 대의 기본 서버가 애플리케이션을 하나의 백업 서버로 복제"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# N-1 이중화: N대 서버에 백업 서버 1대 {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

SafeKit N-1 이중화: N+1대 서버의 N개 애플리케이션이 단일 백업 서버를 공유하며, SAN 없이 실시간 복제와 자동 장애 조치를 제공합니다.

</div>

![SafeKit N-1 이중화: 세 대의 기본 서버가 애플리케이션을 하나의 백업 서버로 복제](/images/en/safekit-n-1-redundancy.webp)

</div>

## N개 서버에서 1개 서버로의 데이터 복제 및 애플리케이션 장애 조치를 통한 고가용성 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### N-1 이중화 {#n-1-redundancy}


![SafeKit을 사용한 N-1 이중화 클러스터](/images/en/safekit-n-1-300-3.png "w:300")


### N-1 이중화는 어떻게 작동하나요? {#how-the-n-1-redundancy-works}

SafeKit은 간단한 N-1 이중화 클러스터를 제공합니다. N개의 애플리케이션이 N개의 주 서버에서 실행되고, 장애 발생 시 단일 백업 서버가 인계받습니다. SafeKit N-1 이중화 클러스터에서 각 애플리케이션은 자체 복제된 디렉터리에서 작동합니다.

[액티브-액티브 클러스터](</ko/architectures/active-active-cluster-real-time-replication/>)와 달리, 기본 서버 중 하나에 장애가 발생하면 백업 서버가 두 배의 워크로드를 처리할 필요가 없습니다.

이는 N-1 이중화 클러스터에서 한 번에 하나의 기본 서버만 실패한다고 가정합니다. 이 솔루션은 여러 기본 서버 동시 장애도 처리할 수 있습니다. 이 경우 단일 백업 서버는 실패한 모든 서버의 결합된 워크로드를 실행합니다.

### N-1 이중화 구현 방법 {#how-to-implement-n-1-redundancy}

SafeKit N-1 이중화 클러스터를 구성하려면 N개의 mirror 모듈을 N+1개의 서버에 배포하기만 하면 됩니다.

참고:

  * 애플리케이션 장애 조치를 위해 모든 애플리케이션(Appli1, Appli2, Appli3)을 백업 서버에 설치해야 합니다.
  * 각 mirror 모듈은 고유한 가상 IP 주소, 복제된 파일 디렉터리 및 복구 스크립트를 갖습니다.



### N-1 이중화가 가상 머신과 컨테이너에 특히 적합한 이유는 무엇입니까? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

N-1 이중화는 Hyper-V 또는 KVM 가상 머신, 또는 Docker 또는 Podman 컨테이너에서 실행되는 애플리케이션에 특히 적합합니다. 장애 조치 후에는 서로 다른 기본 서버의 애플리케이션이 같은 백업 서버에서 실행됩니다. 각 애플리케이션은 자체 가상 머신 또는 컨테이너에 격리되어 있으므로 서로 간섭하지 않습니다. 포트, 파일, 라이브러리, 버전 또는 시스템 설정의 충돌이 없습니다.

이러한 환경을 위한 SafeKit 솔루션:

  * [Hyper-V 고가용성](</ko/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [KVM 고가용성](</ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Docker 고가용성](</ko/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Podman 고가용성](</ko/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}