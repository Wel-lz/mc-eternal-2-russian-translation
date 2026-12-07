---
navigation:
  parent: example-setups/example-setups-index.md
  title: Semi-Auto Certus Farm
  icon: certus_quartz_crystal
  position: 115
---

# Semi-Auto Certus Farm

К сожалению, [простая ферма Certus](simple-certus-farm.md) для полной автоматизации требует <ItemLink id="flawless_budding_quartz" />. Для этого нужен либо [Spatial IO](../ae2-mechanics/spatial-io.md), либо постройка фермы у [метеорита](../ae2-mechanics/meteorites.md).

Но AE2 умеет ставить и ломать блоки, так что ферма вполне может *сама заменять budding certus*. (Придётся периодически класть
<ItemLink id="flawed_budding_quartz" /> во входную бочку и забирать <ItemLink id="quartz_block" /> из бочки с
истощённым budding certus.)

Чтобы сделать это полностью автоматически, см. [Advanced Certus Farm](advanced-certus-farm.md).

Эта ферма немного сложнее [простой фермы Certus](simple-certus-farm.md), потому что на деле это
3 отдельные установки, втиснутые в одну.

**ЭТО СЛОЖНАЯ КОНСТРУКЦИЯ, ГДЕ ОДНО СПРЯТАНО ЗА ДРУГИМ, ОБЛЕТИ ЕЁ И ПОСМОТРИ СО ВСЕХ СТОРОН**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/semiauto_certus_farm.snbt" />

  <BoxAnnotation color="#ddaaaa" min="3.7 2 1" max="4 3 2">
        (1) Annihilation Plane №1: интерфейса настройки нет, но можно зачаровать на Fortune.
  </BoxAnnotation>

  <BoxAnnotation color="#ddaaaa" min="2 2 1" max="2.3 3 2">
        (2) Storage Bus №1: фильтр на Certus Quartz Crystal.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 2.5 1.5" color="#ff0000">
    Подсеть разрушителя кластеров
  </DiamondAnnotation>

  <BoxAnnotation color="#aaddaa" min="3.7 1 1" max="4 2 2">
        (3) Annihilation Plane №2: интерфейса настройки нет, зачарован на Silk Touch.
  </BoxAnnotation>

  <BoxAnnotation color="#aaddaa" min="2 1 1" max="2.3 2 2">
        (4) Storage Bus №2: фильтр на Certus Quartz Block.
        <BlockImage id="quartz_block" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 1.5 1.5" color="#00ff00">
    Подсеть разрушителя блоков Certus
  </DiamondAnnotation>

  <BoxAnnotation color="#ffddaa" min="4 0.7 1" max="5 1 2">
        (5) Formation Plane: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#ffddaa" min="2 0 1" max="2.3 1 2">
        (6) Import Bus: в конфигурации по умолчанию.
  </BoxAnnotation>

  <DiamondAnnotation pos="3 0.5 1.5" color="#ddcc00">
    Подсеть установщика budding-блока
  </DiamondAnnotation>

  <BoxAnnotation color="#aaaadd" min="0.7 2 1" max="1 3 2">
        (7) Storage Bus №3: фильтр на Certus Quartz Crystal. Приоритет выше, чем у основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

    <DiamondAnnotation pos="1.5 0.5 1.5" color="#00ff00">
        Вручную клади Flawed Budding Certus Quartz.
        <BlockImage id="flawed_budding_quartz" scale="2" />
    </DiamondAnnotation>

    <DiamondAnnotation pos="1.5 1.5 1.5" color="#00ff00">
        Вручную забирай Certus Quartz Block.
        <BlockImage id="quartz_block" scale="2" />
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="165" pitch="5" />
</GameScene>

## Конфигурации

### Разрушитель кластеров:

* У первого <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить его нельзя, но можно зачаровать на Fortune.
* Первый <ItemLink id="storage_bus" /> (2) отфильтрован на <ItemLink id="certus_quartz_crystal" />.

### Разрушитель блоков Certus:

* У второго <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить его нельзя, но он обязательно должен быть зачарован на Silk Touch.
* Второй <ItemLink id="storage_bus" /> (4) отфильтрован на <ItemLink id="quartz_block" />.

### Установщик budding-блока:

* <ItemLink id="formation_plane" /> (5) стоит в конфигурации по умолчанию.
* <ItemLink id="import_bus" /> (6) стоит в конфигурации по умолчанию.

### В основной сети:

* Третий <ItemLink id="storage_bus" /> (7) отфильтрован на <ItemLink id="certus_quartz_crystal" />, а его
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у основного хранилища.

## Как это работает

### Разрушитель кластеров:

Подсеть разрушителя кластеров работает очень похоже на подсеть в [простой ферме Certus](simple-certus-farm.md).

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ним, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованный на <ItemLink id="certus_quartz_crystal" />.
2. <ItemLink id="storage_bus" /> складывает кристаллы certus quartz в бочку.

### Разрушитель блоков Certus

Подсеть разрушителя блоков Certus ломает истощённый budding-блок, когда тот превращается в обычный <ItemLink id="quartz_block" />.
Работает она так же, как разрушитель кластеров.

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ним, но может сломать только <ItemLink id="quartz_block" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованный на <ItemLink id="quartz_block" />.
   Plane должен быть с Silk Touch, чтобы budding-блок не деградировал при поломке и Plane не сломал его раньше времени.
2. <ItemLink id="storage_bus" /> складывает блок certus quartz в бочку с истощёнными
   budding certus; чтобы обновить его, придётся вручную бросить его в воду вместе с <ItemLink id="charged_certus_quartz_crystal" />.

### Установщик budding-блока

Подсеть установщика budding-блока ставит новый <ItemLink id="flawed_budding_quartz" />, когда подсеть-разрушитель ломает старый истощённый блок.

1. <ItemLink id="import_bus" /> импортирует budding-блок из входной бочки.
2. Единственное хранилище в подсети — это <ItemLink id="formation_plane" />, который ставит budding-блок.

### В основной сети

* <ItemLink id="storage_bus" /> даёт основной сети (а также [автоматизации Charger](charger-automation.md)) доступ ко всем кристаллам certus quartz в бочке. У него
  высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы certus quartz
  в первую очередь возвращались в бочку, а не в основное хранилище.
