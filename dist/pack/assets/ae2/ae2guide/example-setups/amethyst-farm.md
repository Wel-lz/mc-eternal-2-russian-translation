---
navigation:
  parent: example-setups/example-setups-index.md
  title: Ферма аметиста
  icon: minecraft:amethyst_shard
---

# Ферма аметиста

Хотя <ItemLink id="growth_accelerator" /> работает и на аметисте, обычные способы фильтрации [почек Certus](../items-blocks-machines/budding_certus.md)
с помощью <ItemLink id="annihilation_plane" /> на почках аметиста не работают. В отличие от незрелых почек Certus, из которых выпадает
<ItemLink id="certus_quartz_dust" />, из незрелых почек аметиста не выпадает ничего, поэтому Annihilation Plane всегда будет их ломать,
ведь сеть всегда может сохранить «ничего».

Обойти это можно, зачаровав Annihilation Plane на Silk Touch. Тогда из незрелых почек аметиста *выпадает* что-то
(разные стадии физических блоков почек), и их можно отфильтровать.

Затем <ItemLink id="minecraft:amethyst_cluster" /> нужно снова поставить с помощью <ItemLink id="formation_plane" />, чтобы потом
сломать его другим <ItemLink id="annihilation_plane" /> без Silk Touch и получить <ItemLink id="minecraft:amethyst_shard" />.

Учти, что из-за направленности кластера прямо напротив Formation Plane должна быть цельная грань блока.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/amethyst_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 1 1" max="3 2 2">
        (1) Annihilation Plane #1: интерфейса для настройки нет, но зачарована на Silk Touch.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1 1" max="2.3 2 2">
        (2) Formation Plane: фильтр на Amethyst Cluster.
        <ItemImage id="minecraft:amethyst_cluster" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 0.7 1" max="2 1 2">
        (3) Annihilation Plane #2: интерфейса для настройки нет, но можно зачаровать на Fortune.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 1" max="1.3 1 2">
        (4) Storage Bus #1: фильтр на Amethyst Shard.
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 .7" max="1 1 1">
        (5) Storage Bus #2: фильтр на Amethyst Shard. Приоритет выше, чем у твоего основного хранилища.
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* У первого <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить его нельзя, но его необходимо зачаровать на Silk Touch.
* <ItemLink id="formation_plane" /> (2) отфильтрован на <ItemLink id="minecraft:amethyst_cluster" />.
* У второго <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить его нельзя, но можно зачаровать на Fortune.
* Первый <ItemLink id="storage_bus" /> (4) отфильтрован на <ItemLink id="minecraft:amethyst_shard" />.
* Второй <ItemLink id="storage_bus" /> (5) отфильтрован на <ItemLink id="minecraft:amethyst_shard" />, и его
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у твоего основного хранилища.

## Как это работает

1. Первый <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ним, но может сломать только <ItemLink id="minecraft:amethyst_cluster" />,
    потому что единственное хранилище в подсети — это <ItemLink id="formation_plane" />, отфильтрованный на Amethyst Cluster. Это работает, только потому что
плоскость зачарована на Silk Touch, иначе она могла бы ломать незрелые почки, поскольку из них ничего не выпадает.
2. <ItemLink id="formation_plane" /> ставит кластер на блок напротив себя.
3. Второй <ItemLink id="annihilation_plane" /> ломает кластер, получая <ItemLink id="minecraft:amethyst_shard" />.
4. Первый <ItemLink id="storage_bus" /> складывает осколки в бочку. Технически фильтр здесь не обязателен, потому что единственное,
с чем должна сталкиваться вторая Annihilation Plane, — это полностью выросшие кластеры.
5. Второй <ItemLink id="storage_bus" /> даёт основной сети доступ ко всем осколкам аметиста в бочке. Ему задан
высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы осколки аметиста в первую очередь
возвращались в бочку, а не в твоё основное хранилище.
