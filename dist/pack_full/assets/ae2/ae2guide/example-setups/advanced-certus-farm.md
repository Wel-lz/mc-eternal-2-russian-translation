---
navigation:
  parent: example-setups/example-setups-index.md
  title: Продвинутая ферма истинного кварца
  icon: certus_quartz_crystal
  position: 120
---

# Продвинутая ферма истинного кварца

По сути, это та же [полуавтоматическая ферма истинного кварца](semiauto-certus-farm.md), только полностью встроенная в твою
МЭ-систему.

Вместо большого запаса цветущих блоков и ручной замены их время от времени
эта схема использует [автоматизацию с зарядником](charger-automation.md) и [автоматизацию бросанием в воду](throw-in-water-automation.md),
чтобы делать это автоматически.

**ЭТО СЛОЖНАЯ КОНСТРУКЦИЯ, ГДЕ ОДНО СПРЯТАНО ЗА ДРУГИМ, ОБЛЕТИ ЕЁ КАМЕРОЙ И ПОСМОТРИ СО ВСЕХ СТОРОН**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/advanced_certus_farm.snbt" />

  <BoxAnnotation color="#ddaaaa" min="3.7 2 1" max="4 3 2">
        (1) Плоскость уничтожения №1: интерфейса для настройки нет, но можно зачаровать на удачу.
  </BoxAnnotation>

  <BoxAnnotation color="#ddaaaa" min="2 2 1.7" max="3 3 2">
        (2) Шина хранения №1: фильтр на кристалл истинного кварца.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 2.5 1.5" color="#ff0000">
    Подсеть разрушителя кластеров
  </DiamondAnnotation>

  <BoxAnnotation color="#aaddaa" min="3.7 1 1" max="4 2 2">
        (3) Плоскость уничтожения №2: интерфейса для настройки нет, но зачарована на шёлковое касание.
  </BoxAnnotation>

  <BoxAnnotation color="#aaddaa" min="2 1 1.7" max="3 2 2">
        (4) Шина хранения №2: фильтр на блок истинного кварца.
        <BlockImage id="quartz_block" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 1.5 1.5" color="#00ff00">
    Подсеть разрушителя блоков истинного кварца
  </DiamondAnnotation>

  <BoxAnnotation color="#ffddaa" min="4 0.7 1" max="5 1 2">
        (5) Плоскость формирования: в настройках по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#ffddaa" min="2 0.7 2" max="3 1 3">
        (6) Шина импорта: фильтр на потресканный цветущий блок истинного кварца.
        <BlockImage id="flawed_budding_quartz" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 0.5 1.5" color="#ddcc00">
    Подсеть установщика цветущих блоков
  </DiamondAnnotation>

  <BoxAnnotation color="#aaaadd" min="1.7 2 2" max="2 3 3">
        (7) Шина хранения №3: фильтр на кристалл истинного кварца. Приоритет выше, чем у твоего основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#aaaadd" min="2 1 2" max="3 2 3">
        (8) Интерфейс: настроен хранить у себя 1 потресканный цветущий блок истинного кварца, есть карта изготовления.
        <Row><BlockImage id="flawed_budding_quartz" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="1.5 0.5 0" color="#00ff00">
        К основной сети, автоматизации с зарядником и автоматизации бросанием в воду
        <Row>
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/charger_automation.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/throw_in_water.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
        </Row>
    </DiamondAnnotation>

  <IsometricCamera yaw="165" pitch="5" />
</GameScene>

## Настройки

### Разрушитель кластеров:

* У первой <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить её нельзя, но можно зачаровать на удачу.
* Первая <ItemLink id="storage_bus" /> (2) отфильтрована на <ItemLink id="certus_quartz_crystal" />.

### Разрушитель блоков истинного кварца:

* У второй <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить её нельзя, но её необходимо зачаровать на шёлковое касание.
* Вторая <ItemLink id="storage_bus" /> (4) отфильтрована на <ItemLink id="quartz_block" />.

### Установщик цветущих блоков:

* <ItemLink id="formation_plane" /> (5) находится в настройках по умолчанию.
* <ItemLink id="import_bus" /> (6) отфильтрована на <ItemLink id="flawed_budding_quartz" />.

### В основной сети:

* Третья <ItemLink id="storage_bus" /> (7) отфильтрована на <ItemLink id="certus_quartz_crystal" />, и её
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у твоего основного хранилища.
* <ItemLink id="interface" /> (8) настроен хранить у себя 1 потресканный цветущий блок истинного кварца, и у него есть <ItemLink id="crafting_card" />.

## Как это работает

### Разрушитель кластеров:

Подсеть разрушителя кластеров работает очень похоже на подсеть в [простой ферме истинного кварца](simple-certus-farm.md).

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ней, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованная на <ItemLink id="certus_quartz_crystal" />.
2. <ItemLink id="storage_bus" /> складывает кристаллы истинного кварца в бочку.

### Разрушитель блоков истинного кварца

Подсеть разрушителя блоков истинного кварца нужна, чтобы ломать истощённый цветущий блок, когда он превратится в обычный <ItemLink id="quartz_block" />.
Работает она похоже на разрушитель кластеров.

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ней, но может сломать только <ItemLink id="quartz_block" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованная на <ItemLink id="quartz_block" />. 
   У плоскости должно быть шёлковое касание, чтобы цветущий блок не деградировал при разрушении и плоскость не сломала его преждевременно.
2. <ItemLink id="storage_bus" /> складывает блок истинного кварца в <ItemLink id="interface" />, чтобы
   [автоматизация бросанием в воду](throw-in-water-automation.md) могла использовать его для создания нового <ItemLink id="flawed_budding_quartz" />.

### Установщик цветущих блоков

Подсеть установщика цветущих блоков нужна, чтобы поставить новый <ItemLink id="flawed_budding_quartz" />, когда подсеть-разрушитель сломает старый истощённый.

1. <ItemLink id="import_bus" /> импортирует цветущий блок из <ItemLink id="interface" /> в [сетевое хранилище](../ae2-mechanics/import-export-storage.md)
2. Единственное хранилище в подсети — это <ItemLink id="formation_plane" />, которая ставит цветущий блок.

### В основной сети

* <ItemLink id="storage_bus" /> даёт основной сети (а также [автоматизации с зарядником](charger-automation.md)) доступ ко всем кристаллам истинного кварца в бочке. Ей задан
  высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы истинного кварца в первую очередь
  возвращались в бочку, а не в твоё основное хранилище.
* <ItemLink id="interface" /> даёт подсети установщика цветущих блоков доступ к <ItemLink id="flawed_budding_quartz" /> и
    позволяет подсети разрушителя блоков истинного кварца вернуть истощённые блоки в основную сеть.
    <ItemLink id="crafting_card" /> позволяет интерфейсу запрашивать новые цветущие блоки через [автосоздание](../ae2-mechanics/autocrafting.md) основной сети.
