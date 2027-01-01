---
title: "데이터 손실 없는 MariaDB 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "SafeKit을 통한 MariaDB 고가용성: 2노드 동기 복제와 자동 페일오버를 제공하며 Galera의 세 번째 노드, MaxScale, SAN이 필요 없습니다."
category: "solutions"
lang: "ko"
topics: "MariaDB 배포에서 SafeKit이 보호하는 대상, MariaDB에서 mysql.safe 모듈의 작동 방식, MariaDB 페일오버 중에 일어나는 일, MariaDB의 기본 고가용성과 SafeKit, SafeKit이 MariaDB에 적합하지 않은 경우, MariaDB 고가용성 FAQ, 관련 페이지"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# 데이터 손실 없는 MariaDB 고가용성 {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit은 동기 복제와 자동 장애 조치를 사용하는 두 서버의 mirror 클러스터로 MariaDB 데이터베이스를 보호하며 공유 스토리지가 필요하지 않습니다.

서버에 장애가 발생하면 SafeKit은 가상 IP 주소를 이전하고 다른 서버에서 MariaDB 서비스를 다시 시작합니다. 이 솔루션은 Windows 및 Linux에서 작동합니다.

</div>

![SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![MariaDB용 SafeKit mirror 클러스터: 가상 IP, 자동 페일오버, 자동 페일백 및 실시간 복제](/images/ko/safekit-mariadb-1024.svg "w:512")

## MariaDB 배포에서 SafeKit이 보호하는 대상 {#what-safekit-protects-mariadb}

MariaDB는 두 서버에 동일한 방식으로 설치됩니다. SafeKit은 MariaDB 소프트웨어를 복제하지 않습니다. **MariaDB 데이터 디렉터리**를 복제하며, 이 디렉터리에는 다음이 포함됩니다.

  * **데이터베이스**와 InnoDB 테이블스페이스,
  * **InnoDB 리두 로그**와 **바이너리 로그**,
  * Windows의 경우 기본적으로 데이터 폴더에 있는 `my.ini` 구성 파일.

복제는 동기식이며 바이트 수준에서 이루어집니다. 쓰기는 두 서버 모두에 기록된 후에만 확인되므로 커밋된 트랜잭션은 절대 손실되지 않습니다(RPO = 0).

클라이언트는 **가상 IP 주소**를 통해 MariaDB에 연결합니다. 페일오버 후에도 클라이언트는 같은 주소로 다시 연결하며, 클라이언트 측에서는 아무것도 변경할 필요가 없습니다.

<a class="btn-quick-install" href="/ko/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ 빠른 설치 가이드: MariaDB (mysql.safe) ></a>

## MariaDB에서 mysql.safe 모듈의 작동 방식 {#mariadb-safe-module}

MariaDB는 MySQL 및 MariaDB용으로 바로 사용할 수 있는 SafeKit 구성인 **mysql.safe** 모듈을 사용합니다. Windows용과 Linux용이 있습니다. SafeKit 웹 콘솔에서 몇 가지 값을 설정합니다.

| 설정 | Windows | Linux |
|---|---|---|
| SafeKit이 시작하는 MariaDB 서비스(SERVICES 매크로) | MariaDB 서비스의 이름을 입력합니다. 기본값은 `MariaDB`입니다. | MariaDB systemd 서비스의 이름인 `mariadb`를 입력합니다. |
| 부팅 시 시작 | SafeKit은 이 서비스들을 **수동**으로 설정합니다. | SafeKit은 이 서비스들의 부팅 시 시작을 **비활성화**합니다. |
| 프로세스 체커 | `mariadbd.exe`(MariaDB 10.5 이상) 또는 `mysqld.exe`를 입력합니다. | `mariadbd`(MariaDB 10.5 이상) 또는 `mysqld`를 입력합니다. |
| 가상 IP 주소 | 클라이언트와 애플리케이션이 이 주소에 연결합니다(기본 포트 3306). | Windows와 같습니다. |
| 복제 폴더 | 데이터 폴더를 입력합니다(예: `C:\Program Files\MariaDB <version>\data`). | 기본값은 `/var/lib/mysql`입니다. |

MariaDB와 함께 다른 서비스를 다시 시작하려면 해당 서비스를 SERVICES 목록에 추가합니다.

모듈의 `start_prim` 및 `stop_prim` 스크립트는 범용입니다. SERVICES 목록의 순서대로 서비스를 시작하고 역순으로 중지합니다. 서비스가 시작되지 않으면 SafeKit은 모듈을 중지하고 오류를 기록합니다. 스크립트를 작성할 필요가 없습니다. 특정한 시작 또는 종료 순서가 필요하면 웹 콘솔에서 `start_prim` 및 `stop_prim`을 사용자 지정할 수 있습니다.

### MariaDB 기반 애플리케이션 보호 {#mariadb-based-application}

애플리케이션이 MariaDB를 사용하는 경우 SafeKit은 데이터베이스뿐만 아니라 애플리케이션 전체를 보호할 수 있습니다.

  * **애플리케이션 서비스:** 애플리케이션의 서비스를 SERVICES 목록에서 MariaDB 서비스 뒤에 추가합니다. SafeKit은 이 서비스들을 MariaDB 다음에 시작하고 MariaDB보다 먼저 중지하며, 데이터베이스와 함께 페일오버합니다.
  * **애플리케이션 폴더:** MariaDB 데이터베이스 폴더와 함께 애플리케이션의 폴더(파일, 구성, 문서)를 복제 폴더에 추가합니다. SafeKit은 데이터베이스와 마찬가지로 이 폴더들을 동기식으로 복제합니다.
  * **애플리케이션 체커:** 모듈의 `mariadbd` 체커처럼 애플리케이션의 각 프로세스에 프로세스 체커를 추가합니다. 더 깊이 테스트하려면 애플리케이션 포트에 TCP 체커를 추가하거나 사용자 지정 체커를 추가합니다. 사용자 지정 체커는 SQL 쿼리나 HTTP 요청 등으로 애플리케이션을 테스트하기 위해 직접 작성하는 스크립트입니다. 체커가 장애를 감지하면 SafeKit은 같은 서버에서 애플리케이션을 다시 시작하거나 다른 서버로 페일오버합니다.

이것이 MariaDB 기본 솔루션과의 실질적인 차이점입니다. MariaDB 복제, MaxScale 및 Galera Cluster는 MariaDB만 보호합니다. 애플리케이션 서버와 그 서비스 및 파일에는 별도의 고가용성 솔루션이 필요합니다.

## MariaDB 페일오버 중에 일어나는 일 {#mariadb-failover-sequence}

  1. **정상 작동:** MariaDB는 기본 서버에서 실행됩니다. SafeKit은 복제 폴더에 대한 모든 쓰기를 보조 서버에 실시간으로 복제합니다.
  2. **장애:** 기본 서버가 중지되면 보조 서버가 이를 감지합니다(기본값 30초). MariaDB 프로세스에 장애가 발생하면 SafeKit은 먼저 같은 서버에서 MariaDB를 다시 시작합니다.
  3. **페일오버:** 보조 서버가 가상 IP 주소를 인계받고 MariaDB 서비스를 시작합니다.
  4. **복구:** MariaDB가 시작되고 InnoDB가 리두 로그를 사용해 일반적인 크래시 복구를 수행합니다. 리두 로그가 동기식으로 복제되었으므로 커밋된 모든 트랜잭션이 남아 있습니다.
  5. **페일백:** 첫 번째 서버가 복귀하면 SafeKit은 백그라운드에서 변경된 데이터만 재동기화합니다. 이 동안 MariaDB는 계속 실행됩니다.

페일오버 시간은 감지 시간에 MariaDB 시작 및 복구 시간을 더한 값입니다.

복제, 하트비트 및 스플릿 브레인 방지에 대한 자세한 내용은 [mirror 클러스터 아키텍처](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)를 참조하십시오.

## MariaDB의 기본 고가용성과 SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB에는 기본 고가용성 옵션이 있습니다. 읽기 가능한 복제본, 3개 이상의 노드 또는 매우 짧은 데이터베이스 페일오버가 필요한 경우처럼 상황에 따라서는 이것이 올바른 선택입니다. 데이터베이스나 애플리케이션을 해당 파일과 함께 보호하는 단일 2노드 솔루션을 에디션에 관계없이 공유 스토리지 없이 원한다면 **SafeKit**이 더 간단합니다.

솔루션 | 자동 페일오버 | 최소 인프라 | 참고  
---|---|---|---  
MariaDB replication + MaxScale | 예, MariaDB MaxScale 사용 | 서버 2대 + MaxScale | 데이터베이스만  
MariaDB Galera Cluster | 예 | 서버 3대 | 데이터베이스만. 다중 기본  
SafeKit | 예 | 서버 2대 | 전체 애플리케이션 페일오버: 데이터베이스, 기타 애플리케이션 서비스 및 해당 데이터 폴더. 모든 에디션  

## SafeKit이 MariaDB에 적합하지 않은 경우 {#mariadb-safekit-limits}

  * **읽기 부하를 분산하기 위해 읽기 복제본이 필요한 경우:** MariaDB 복제를 사용하십시오. SafeKit에서 보조 서버는 MariaDB가 열지 않는 대기 복사본입니다.
  * **3개 이상의 노드 또는 다중 기본 쓰기가 필요한 경우:** MariaDB Galera Cluster를 사용하십시오.
  * **두 사이트가 멀리 떨어져 있는 경우:** 동기 복제에는 낮은 지연 시간이 필요하며, 일반적으로 왕복 시간이 5 ms 미만이어야 합니다. 지연 시간이 길면 비동기 복제를 사용하십시오.
  * **데이터베이스가 매우 큰 경우:** 장애 후 재동기화에는 1 Gb/s 네트워크에서 TB당 약 3시간, 10 Gb/s 네트워크에서 TB당 약 1시간이 걸립니다.

대안으로 [hyperv.safe](/ko/solutions/hyper-v-replication-automatic-failover-load-balancing/)(Windows) 또는 [kvm.safe](/ko/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)(Linux) 모듈을 사용하는 VM 수준 고가용성이 있습니다. 이 경우 MariaDB는 가상 머신 하나에 한 번만 설치되며, SafeKit은 가상 머신 전체를 복제하고 페일오버합니다. MariaDB 서비스, 체커 및 폴더를 구성할 필요가 없으며 서버 전체가 있는 그대로 보호됩니다. 가상 머신 전체가 다시 시작되므로 페일오버 시간이 더 깁니다.

모든 제한 사항은 [MariaDB 빠른 설치 가이드](/ko/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations)를 참조하십시오.

## MariaDB 고가용성 FAQ {#mariadb-ha-faq}

### MariaDB가 mysql.safe 모듈을 사용하는 이유는 무엇입니까? {#mariadb-mysql-module}

MariaDB는 MySQL과 호환되며 같은 방식으로 관리됩니다. 즉, 서비스, 프로세스, 데이터 디렉터리로 구성됩니다. 모듈에서 서비스 이름, 체커 및 데이터 폴더만 변경하면 됩니다.

### 세 번째 서버나 MaxScale이 필요합니까? {#mariadb-no-third-server}

아니요. Galera Cluster에는 최소 3대의 서버가 필요하고, 복제를 사용한 자동 페일오버에는 MaxScale이 필요합니다. SafeKit은 서버 2대만 있으면 되며 가상 IP 주소를 직접 제공합니다.

### SafeKit은 MariaDB를 사용하는 애플리케이션도 보호할 수 있습니까? {#mariadb-application-protection}

예. [MariaDB 기반 애플리케이션 보호](#mariadb-based-application)를 참조하십시오.

## 관련 페이지 {#related-pages}

  * [빠른 설치 가이드: MariaDB (mysql.safe)](/ko/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [mirror 클러스터 아키텍처: 실시간 복제 및 페일오버](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [SQL Server 고가용성](/ko/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [PostgreSQL 고가용성](/ko/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [MySQL 고가용성](/ko/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Firebird 고가용성](/ko/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Oracle 고가용성](/ko/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [모든 SafeKit 고가용성 솔루션](/ko/solutions/)

{{%  insert-safekit-4-buttons-ko  %}}