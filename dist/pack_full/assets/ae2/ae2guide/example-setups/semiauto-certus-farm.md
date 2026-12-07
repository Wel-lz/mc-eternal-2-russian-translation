---
navigation:
  parent: example-setups/example-setups-index.md
  title: Полуавтоматическая ферма истинного кварца
  icon: certus_quartz_crystal
  position: 115
---

# Полуавтоматическая ферма истинного кварца

К сожалению, [простая ферма истинного кварца](simple-certus-farm.md) для полной автоматизации требует <ItemLink id="flawless_budding_quartz" />. Для этого нужен либо [пространственный ввод-вывод](../ae2-mechanics/spatial-io.md), либо постройка фермы у [метеорита](../ae2-mechanics/meteorites.md).

Но AE2 умеет ставить и ломать блоки, так что ферма вполне может *сама заменять цветущий блок истинного кварца*. (Придётся периодически класть
<ItemLink id="flawed_budding_quartz" /> во входную бочку и забирать <ItemLink id="quartz_block" /> из бочки с
истощённым цветущим блоком истинного кварца.)

Чтобы сделать это полностью автоматически, см. [Продвинутая ферма истинного кварца](advanced-certus-farm.md).

Эта ферма немного сложнее [простой фермы истинного кварца](simple-certus-farm.md), потому что на деле это
3 отдельные установки, втиснутые в одну.

**ЭТО СЛОЖНАЯ КОНСТРУКЦИЯ, ГДЕ ОДНО СПРЯТАНО ЗА ДРУГИМ, ОБЛЕТИ ЕЁ И ПОСМОТРИ СО ВСЕХ СТОРОН**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/semiauto_certus_farm.snbt" />

  <BoxAnnotation color="#ddaaaa" min="3.7 2 1" max="4 3 2">
        (1) Плоскость уничтожения №1: интерфейса настройки нет, но можно зачаровать на удачу.
  </BoxAnnotation>

  <BoxAnnotation color="#ddaaaa" min="2 2 1" max="2.3 3 2">
        (2) Шина хранения №1: фильтр на кристалл истинного кварца.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 2.5 1.5" color="#ff0000">
    Подсеть разрушителя кластеров
  </DiamondAnnotation>

  <BoxAnnotation color="#aaddaa" min="3.7 1 1" max="4 2 2">
        (3) Плоскость уничтожения №2: интерфейса настройки нет, зачарована на шёлковое касание.
  </BoxAnnotation>

  <BoxAnnotation color="#aaddaa" min="2 1 1" max="2.3 2 2">
        (4) Шина хранения №2: фильтр на блок истинного кварца.
        <BlockImage id="quartz_block" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 1.5 1.5" color="#00ff00">
    Подсеть разрушителя блоков истинного кварца
  </DiamondAnnotation>

  <BoxAnnotation color="#ffddaa" min="4 0.7 1" max="5 1 2">
        (5) Плоскость формирования: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#ffddaa" min="2 0 1" max="2.3 1 2">
        (6) Шина импорта: в конфигурации по умолчанию.
  </BoxAnnotation>

  <DiamondAnnotation pos="3 0.5 1.5" color="#ddcc00">
    Подсеть установщика цветущего блока
  </DiamondAnnotation>

  <BoxAnnotation color="#aaaadd" min="0.7 2 1" max="1 3 2">
        (7) Шина хранения №3: фильтр на кристалл истинного кварца. Приоритет выше, чем у основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

    <DiamondAnnotation pos="1.5 0.5 1.5" color="#00ff00">
        Вручную клади потресканный цветущий блок истинного кварца.
        <BlockImage id="flawed_budding_quartz" scale="2" />
    </DiamondAnnotation>

    <DiamondAnnotation pos="1.5 1.5 1.5" color="#00ff00">
        Вручную забирай блок истинного кварца.
        <BlockImage id="quartz_block" scale="2" />
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="165" pitch="5" />
</GameScene>

## Конфигурации

### Разрушитель кластеров:

* У первой <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить её нельзя, но можно зачаровать на удачу.
* Первая <ItemLink id="storage_bus" /> (2) отфильтрована на <ItemLink id="certus_quartz_crystal" />.

### Разрушитель блоков истинного кварца:

* У второй <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить её нельзя, но она обязательно должна быть зачарована на шёлковое касание.
* Вторая <ItemLink id="storage_bus" /> (4) отфильтрована на <ItemLink id="quartz_block" />.

### Установщик цветущего блока:

* <ItemLink id="formation_plane" /> (5) стоит в конфигурации по умолчанию.
* <ItemLink id="import_bus" /> (6) стоит в конфигурации по умолчанию.

### В основной сети:

* Третья <ItemLink id="storage_bus" /> (7) отфильтрована на <ItemLink id="certus_quartz_crystal" />, а её
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у основного хранилища.

## Как это работает

### Разрушитель кластеров:

Подсеть разрушителя кластеров работает очень похоже на подсеть в [простой ферме истинного кварца](simple-certus-farm.md).

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ней, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованная на <ItemLink id="certus_quartz_crystal" />.
2. <ItemLink id="storage_bus" /> складывает кристаллы истинного кварца в бочку.

### Разрушитель блоков истинного кварца

Подсеть разрушителя блоков истинного кварца ломает истощённый цветущий блок, когда тот превращается в обычный <ItemLink id="quartz_block" />.
Работает она так же, как разрушитель кластеров.

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что стоит перед ней, но может сломать только <ItemLink id="quartz_block" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованная на <ItemLink id="quartz_block" />.
   Плоскость должна быть с шёлковым касанием, чтобы цветущий блок не деградировал при поломке и плоскость не сломала его раньше времени.
2. <ItemLink id="storage_bus" /> складывает блок истинного кварца в бочку с истощёнными
   цветущими блоками истинного кварца; чтобы обновить его, придётся вручную бросить его в воду вместе с <ItemLink id="charged_certus_quartz_crystal" />.

### Установщик цветущего блока

Подсеть установщика цветущего блока ставит новый <ItemLink id="flawed_budding_quartz" />, когда подсеть-разрушитель ломает старый истощённый блок.

1. <ItemLink id="import_bus" /> импортирует цветущий блок из входной бочки.
2. Единственное хранилище в подсети — это <ItemLink id="formation_plane" />, которая ставит цветущий блок.

### В основной сети

* <ItemLink id="storage_bus" /> даёт основной сети (а также [автоматизации зарядника](charger-automation.md)) доступ ко всем кристаллам истинного кварца в бочке. У неё
  высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы истинного кварца
  в первую очередь возвращались в бочку, а не в основное хранилище.
