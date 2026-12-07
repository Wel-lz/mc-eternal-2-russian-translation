---
navigation:
  parent: example-setups/example-setups-index.md
  title: Simple Certus Farm
  icon: certus_quartz_crystal
  position: 110
---

# Simple Certus Farm

Как сказано в разделе [Certus Growth](../ae2-mechanics/certus-growth.md), для автоматического сбора <ItemLink id="certus_quartz_crystal" />
нужны <ItemLink id="annihilation_plane" /> и <ItemLink id="storage_bus" />.
<ItemLink id="growth_accelerator" /> многократно ускоряют рост почек certus quartz, а Plane затем
ломают выросшие <ItemLink id="quartz_cluster" />. Отфильтровать их помогает на удивление удачная особенность: недозревшие
почки certus роняют <ItemLink id="certus_quartz_dust" /> вместо того, чтобы не ронять ничего.

Эта ферма работает полностью автоматически с <ItemLink id="flawless_budding_quartz" />, а вот с flawed, chipped и damaged
budding certus quartz блок придётся менять вручную. Или автоматически, как описано в [Semi-Auto Certus Farm](semiauto-certus-farm.md)
и [Advanced Certus Farm](advanced-certus-farm.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/simple_certus_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="3.7 1 1" max="4 2 2">
        (1) Annihilation Plane: интерфейса настройки нет, но можно зачаровать на Fortune.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 1" max="3.3 2 2">
        (2) Storage Bus №1: фильтр на Certus Quartz Crystal.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 .7" max="2 2 1">
        (3) Storage Bus №2: фильтр на Certus Quartz Crystal. Приоритет выше, чем у основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Конфигурации

* У первого <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить его нельзя, но можно зачаровать на Fortune.
* Первый <ItemLink id="storage_bus" /> (2) отфильтрован на <ItemLink id="certus_quartz_crystal" />.
* Второй <ItemLink id="storage_bus" /> (3) отфильтрован на <ItemLink id="certus_quartz_crystal" />, а его
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у основного хранилища.

## Как это работает

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ним, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованный на <ItemLink id="certus_quartz_crystal" />.
4. Первый <ItemLink id="storage_bus" /> складывает кристаллы certus quartz в бочку.
5. Второй <ItemLink id="storage_bus" /> даёт основной сети доступ ко всем кристаллам certus quartz в бочке. У него
   высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы certus quartz
   в первую очередь возвращались в бочку, а не в основное хранилище.
