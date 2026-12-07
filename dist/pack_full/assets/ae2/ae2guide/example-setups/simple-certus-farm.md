---
navigation:
  parent: example-setups/example-setups-index.md
  title: Простая ферма истинного кварца
  icon: certus_quartz_crystal
  position: 110
---

# Простая ферма истинного кварца

Как сказано в разделе [Рост истинного кварца](../ae2-mechanics/certus-growth.md), для автоматического сбора <ItemLink id="certus_quartz_crystal" />
нужны плоскости уничтожения (<ItemLink id="annihilation_plane" />) и шины хранения (<ItemLink id="storage_bus" />).
<ItemLink id="growth_accelerator" /> многократно ускоряют рост почек истинного кварца, а плоскости затем
ломают выросшие <ItemLink id="quartz_cluster" />. Отфильтровать их помогает на удивление удачная особенность: недозревшие
почки истинного кварца роняют <ItemLink id="certus_quartz_dust" /> вместо того, чтобы не ронять ничего.

Эта ферма работает полностью автоматически с <ItemLink id="flawless_budding_quartz" />, а вот с потресканным, сколотым и повреждённым
цветущим истинным кварцем блок придётся менять вручную. Или автоматически, как описано в [Полуавтоматическая ферма истинного кварца](semiauto-certus-farm.md)
и [Продвинутая ферма истинного кварца](advanced-certus-farm.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/simple_certus_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="3.7 1 1" max="4 2 2">
        (1) Плоскость уничтожения: интерфейса настройки нет, но можно зачаровать на удачу.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 1" max="3.3 2 2">
        (2) Шина хранения №1: фильтр на кристалл истинного кварца.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 .7" max="2 2 1">
        (3) Шина хранения №2: фильтр на кристалл истинного кварца. Приоритет выше, чем у основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Конфигурации

* У первой <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить её нельзя, но можно зачаровать на удачу.
* Первая <ItemLink id="storage_bus" /> (2) отфильтрована на <ItemLink id="certus_quartz_crystal" />.
* Вторая <ItemLink id="storage_bus" /> (3) отфильтрована на <ItemLink id="certus_quartz_crystal" />, а её
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у основного хранилища.

## Как это работает

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ней, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованная на <ItemLink id="certus_quartz_crystal" />.
4. Первая <ItemLink id="storage_bus" /> складывает кристаллы истинного кварца в бочку.
5. Вторая <ItemLink id="storage_bus" /> даёт основной сети доступ ко всем кристаллам истинного кварца в бочке. У неё
   высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы истинного кварца
   в первую очередь возвращались в бочку, а не в основное хранилище.
