---
title: "SafeKit으로 Milestone 관리 서버 마이그레이션"
canonical: "https://safekit.eviden.com/ko/quick-install/safekit-quick-installation-guide-milestone-migration/"
description: "SafeKit으로 보호되는 Milestone XProtect Management Server의 마이그레이션 방법: 데이터베이스 마이그레이션, SQL Server 복제 및 장애 조치 구성."
category: "quick-install"
lang: "ko"
topics: "Eviden SafeKit"
hashpart: "eviden-safekit"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 43 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "SafeKit으로 보호되는 영상 감시 관제실: 비디오 월과 카메라가 실시간 복제를 수행하는 두 대의 이중화 서버에 연결"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# SafeKit으로 Milestone 관리 서버 마이그레이션 {#migrating-the-milestone-management-server-with-safekit}

<div class="hero">

<div class="hero-copy">

SafeKit으로 보호되는 Milestone XProtect Management Server의 마이그레이션 방법: 데이터베이스 마이그레이션, SQL Server 복제 및 장애 조치 구성.

자세한 내용은 아래 정보를 참조하세요.

</div>

![SafeKit으로 보호되는 영상 감시 관제실: 비디오 월과 카메라가 실시간 복제를 수행하는 두 대의 이중화 서버에 연결](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

![SafeKit으로 Milestone 관리 서버 마이그레이션](/images/ko/safekit-milestone-xprotect-1024-migration.svg "w:512")

## Eviden SafeKit {#eviden-safekit}


{{%  insert-safekit-4-buttons-ko  %}}
 


![경고](/images/en/warning-small.png)


Milestone의 이 기술 자료에서는 [전체 Safekit 클러스터가 구성된 경우 XProtect Management Server를 업그레이드하는](<https://support.milestonesys.com/article/upgrade-XProtect-MS-when-full-Evidian-Safekit-cluster-is-configured-howto>) 절차를 설명합니다.