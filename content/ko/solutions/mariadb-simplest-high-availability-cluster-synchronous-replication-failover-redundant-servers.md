---
title: "데이터 손실 없는 MariaDB 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "SafeKit으로 구현하는 MariaDB 고가용성: Windows 또는 Linux에서 SAN 없이 동기 복제 및 자동 장애 조치를 제공하는 2노드 클러스터."
category: "solutions"
lang: "ko"
topics: "SafeKit 고가용성: 주요 이점, MariaDB용 SafeKit mirror 클러스터는 어떻게 작동합니까?, SafeKit 고가용성 제한 사항, 비교: SafeKit과 다른 클러스터링 솔루션, 동영상 가이드: SafeKit mirror 클러스터 구성, SafeKit은 SAN 없이 MariaDB용 고가용성 클러스터를 어떻게 구현합니까?, MariaDB의 기본 고가용성과 SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-mariadb-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# 데이터 손실 없는 MariaDB 고가용성 {#mariadb-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

SafeKit은 동기 복제와 자동 장애 조치를 사용하는 두 서버의 Mirror 클러스터로 MariaDB 데이터베이스를 보호하며 공유 스토리지가 필요하지 않습니다.

서버에 장애가 발생하면 SafeKit은 가상 IP 주소를 이전하고 다른 서버에서 MariaDB 서비스를 다시 시작합니다. 이 솔루션은 Windows 및 Linux에서 작동합니다.

</div>

![SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-ko app="MariaDB" guide="/ko/quick-install/safekit-quick-installation-guide-with-mariadb/" img="/images/ko/safekit-mariadb-1024.svg"  %}}

## MariaDB의 기본 고가용성과 SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB에는 기본 고가용성 옵션이 있습니다. 읽기 가능한 복제본, 3개 이상의 노드 또는 매우 짧은 데이터베이스 페일오버가 필요한 경우처럼 상황에 따라서는 이것이 올바른 선택입니다. 데이터베이스나 애플리케이션을 해당 파일과 함께 보호하는 단일 2노드 솔루션을 에디션에 관계없이 공유 스토리지 없이 원한다면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
MariaDB replication + MaxScale | 예, MariaDB MaxScale 사용 | 서버 2대 + MaxScale | 데이터베이스만  
MariaDB Galera Cluster | 예 | 서버 3대 | 데이터베이스만. 다중 기본  
SafeKit | 예 | 서버 2대 | 전체 애플리케이션 페일오버: 데이터베이스, 기타 애플리케이션 서비스 및 해당 데이터 폴더. 모든 에디션  

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}