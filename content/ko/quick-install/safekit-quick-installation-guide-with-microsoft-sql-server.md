---
title: "SafeKit 설치: SQL Server 고가용성 (sqlserver.safe)"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/"
description: "단계별 가이드: 서버 2대에서 Microsoft SQL Server의 실시간 복제 및 자동 장애 조치를 위한 SafeKit sqlserver.safe 모듈 설치."
category: "quick-install"
lang: "ko"
topics: "Microsoft SQL Server 고가용성 빠른 설치 가이드, SafeKit 고가용성 제한 사항, SafeKit/Microsoft SQL Server 솔루션 개요, Windows에 SafeKit/Microsoft SQL Server 솔루션 설치 (sqlserver.safe), SafeKit/Microsoft SQL Server 솔루션의 단계별 구성, SafeKit mirror 솔루션 시연"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--microsoft-sql-server-solution, installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe, step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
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
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# SafeKit 설치: SQL Server 고가용성 (sqlserver.safe) {#install-safekit-for-sql-server-high-availability-sqlserversafe}

<div class="hero">

<div class="hero-copy">

이 가이드에서는 동기 복제와 자동 장애 조치로 Microsoft SQL Server 데이터베이스를 보호하도록 SafeKit sqlserver.safe 모듈을 설치하고 구성하는 방법을 설명합니다.

아래 단계에 따라 공유 스토리지 없이 두 서버로 구성된 Mirror 클러스터를 설정하세요.

</div>

![SafeKit 데이터베이스 고가용성: 동기 복제와 자동 장애 조치를 수행하는 두 데이터베이스 서버와 아래에 연결된 애플리케이션](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit 설치: SQL Server 고가용성 (sqlserver.safe)](/images/ko/safekit-sql-server-6-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ko app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server 솔루션 개요 {#overview-of-the-safekit--microsoft-sql-server-solution}

솔루션에 대한 자세한 개요는 **💡 [가장 간단한 Microsoft SQL Server 고가용성: 2노드 동기 복제 및 장애 조치 를](</ko/solutions/sql-server-high-availability-synchronous-replication-failover/>)** 참조하십시오.

## Windows에 SafeKit/Microsoft SQL Server 솔루션 설치 (sqlserver.safe) {#installation-of-the-safekit--microsoft-sql-server-solution-on-windows-sqlserversafe}

### 사전 요구 사항 {#prerequisites}

  * 2개의 노드(가상 머신 또는 물리적 서버)에 Microsoft SQL Server 설치되어 있어야 합니다.
  * SafeKit SQL Express를 포함한 모든 버전의 SQL과 호환됩니다.


  * [SQL 시스템 데이터베이스](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/system-databases>) (master.mdf 및 mastlog.ldf 등)는 두 노드 모두에서 동일한 디렉터리에 있어야 합니다. 이 디렉터리는 단계별 구성의 4단계에서 복제되도록 구성됩니다.
  * 읽기 전용 [SQL 리소스 데이터베이스는](<https://learn.microsoft.com/en-us/sql/relational-databases/databases/resource-database>) 바이너리에 있으며 장애 조치에 필요하므로 SQL은 두 노드 모두의 파일 시스템에서 동일한 위치에 설치되어야 합니다. 이 데이터베이스는 복제할 필요가 없습니다.
  * SQL 사용자 데이터베이스(.mdf 및 .ldf)는 두 노드 모두에서 동일한 디렉터리에 있어야 합니다. 이 디렉터리는 단계별 구성의 4단계에서 복제되도록 구성됩니다.



{{%  insert-safekit-installation-package-windows-ko app="Microsoft SQL Server" mod="sqlserver"  %}}

{{%  insert-safekit-82-installation-module-windows-ko app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit/Microsoft SQL Server 솔루션의 단계별 구성 {#step-by-step-configuration-of-the-safekit--microsoft-sql-server-solution}


{{%  insert-safekit-82-configuration-ko app="Microsoft SQL Server" mod="sqlserver"  %}}
 

## SafeKit mirror 솔루션 시연 {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}