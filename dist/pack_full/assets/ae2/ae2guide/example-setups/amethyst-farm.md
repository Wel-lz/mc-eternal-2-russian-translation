---
navigation:
  parent: example-setups/example-setups-index.md
  title: Ферма аметиста
  icon: minecraft:amethyst_shard
---

# Ферма аметиста

Хотя <ItemLink id="growth_accelerator" /> работает и на аметисте, обычные способы фильтрации [почек истинного кварца](../items-blocks-machines/budding_certus.md)
с помощью <ItemLink id="annihilation_plane" /> на почках аметиста не работают. В отличие от незрелых почек истинного кварца, из которых выпадает
<ItemLink id="certus_quartz_dust" />, из незрелых почек аметиста не выпадает ничего, поэтому плоскость уничтожения всегда будет их ломать,
ведь сеть всегда может сохранить «ничего».

Обойти это можно, зачаровав плоскость уничтожения шёлковым касанием. Тогда из незрелых почек аметиста *выпадает* что-то
(разные стадии физических блоков почек), и их можно отфильтровать.

Затем <ItemLink id="minecraft:amethyst_cluster" /> нужно снова поставить с помощью <ItemLink id="formation_plane" />, чтобы потом
сломать её другой <ItemLink id="annihilation_plane" /> без шёлкового касания и получить <ItemLink id="minecraft:amethyst_shard" />.

Учти, что из-за направленности друзы прямо напротив плоскости формирования должна быть цельная грань блока.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/amethyst_farm.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 1 1" max="3 2 2">
        (1) Плоскость уничтожения №1: интерфейса для настройки нет, но зачарована шёлковым касанием.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1 1" max="2.3 2 2">
        (2) Плоскость формирования: фильтр на аметистовую друзу.
        <ItemImage id="minecraft:amethyst_cluster" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 0.7 1" max="2 1 2">
        (3) Плоскость уничтожения №2: интерфейса для настройки нет, но можно зачаровать удачей.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 1" max="1.3 1 2">
        (4) Шина хранения №1: фильтр на осколок аметиста.
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 .7" max="1 1 1">
        (5) Шина хранения №2: фильтр на осколок аметиста. Приоритет выше, чем у твоего основного хранилища.
        <ItemImage id="minecraft:amethyst_shard" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* У первой <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить её нельзя, но её необходимо зачаровать шёлковым касанием.
* <ItemLink id="formation_plane" /> (2) отфильтрована на <ItemLink id="minecraft:amethyst_cluster" />.
* У второй <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить её нельзя, но можно зачаровать удачей.
* Первая <ItemLink id="storage_bus" /> (4) отфильтрована на <ItemLink id="minecraft:amethyst_shard" />.
* Вторая <ItemLink id="storage_bus" /> (5) отфильтрована на <ItemLink id="minecraft:amethyst_shard" />, и её
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у твоего основного хранилища.

## Как это работает

1. Первая <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ней, но может сломать только <ItemLink id="minecraft:amethyst_cluster" />,
    потому что единственное хранилище в подсети — это <ItemLink id="formation_plane" />, отфильтрованная на аметистовую друзу. Это работает, только потому что
плоскость зачарована шёлковым касанием, иначе она могла бы ломать незрелые почки, поскольку из них ничего не выпадает.
2. <ItemLink id="formation_plane" /> ставит друзу на блок напротив себя.
3. Вторая <ItemLink id="annihilation_plane" /> ломает друзу, получая <ItemLink id="minecraft:amethyst_shard" />.
4. Первая <ItemLink id="storage_bus" /> складывает осколки в бочку. Технически фильтр здесь не обязателен, потому что единственное,
с чем должна сталкиваться вторая плоскость уничтожения, — это полностью выросшие друзы.
5. Вторая <ItemLink id="storage_bus" /> даёт основной сети доступ ко всем осколкам аметиста в бочке. Ей задан
высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы осколки аметиста в первую очередь
возвращались в бочку, а не в твоё основное хранилище.
