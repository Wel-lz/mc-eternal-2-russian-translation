---
navigation:
  parent: example-setups/example-setups-index.md
  title: Advanced Certus Farm
  icon: certus_quartz_crystal
  position: 120
---

# Advanced Certus Farm

По сути, это та же [Semi-Auto Certus Farm](semiauto-certus-farm.md), только полностью встроенная в твою
ME-систему.

Вместо большого запаса блоков Budding и ручной замены их время от времени
эта схема использует [Charger Automation](charger-automation.md) и [Throwing-In-Water Automation](throw-in-water-automation.md),
чтобы делать это автоматически.

**ЭТО СЛОЖНАЯ КОНСТРУКЦИЯ, ГДЕ ОДНО СПРЯТАНО ЗА ДРУГИМ, ОБЛЕТИ ЕЁ КАМЕРОЙ И ПОСМОТРИ СО ВСЕХ СТОРОН**

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/advanced_certus_farm.snbt" />

  <BoxAnnotation color="#ddaaaa" min="3.7 2 1" max="4 3 2">
        (1) Annihilation Plane #1: интерфейса для настройки нет, но можно зачаровать на Fortune.
  </BoxAnnotation>

  <BoxAnnotation color="#ddaaaa" min="2 2 1.7" max="3 3 2">
        (2) Storage Bus #1: фильтр на Certus Quartz Crystal.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 2.5 1.5" color="#ff0000">
    Подсеть разрушителя кластеров
  </DiamondAnnotation>

  <BoxAnnotation color="#aaddaa" min="3.7 1 1" max="4 2 2">
        (3) Annihilation Plane #2: интерфейса для настройки нет, но зачарована на Silk Touch.
  </BoxAnnotation>

  <BoxAnnotation color="#aaddaa" min="2 1 1.7" max="3 2 2">
        (4) Storage Bus #2: фильтр на Certus Quartz Block.
        <BlockImage id="quartz_block" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 1.5 1.5" color="#00ff00">
    Подсеть разрушителя блоков Certus
  </DiamondAnnotation>

  <BoxAnnotation color="#ffddaa" min="4 0.7 1" max="5 1 2">
        (5) Formation Plane: в настройках по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#ffddaa" min="2 0.7 2" max="3 1 3">
        (6) Import Bus: фильтр на Flawed Budding Certus Quartz.
        <BlockImage id="flawed_budding_quartz" scale="2" />
  </BoxAnnotation>

  <DiamondAnnotation pos="3 0.5 1.5" color="#ddcc00">
    Подсеть установщика блоков Budding
  </DiamondAnnotation>

  <BoxAnnotation color="#aaaadd" min="1.7 2 2" max="2 3 3">
        (7) Storage Bus #3: фильтр на Certus Quartz Crystal. Приоритет выше, чем у твоего основного хранилища.
        <ItemImage id="certus_quartz_crystal" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#aaaadd" min="2 1 2" max="3 2 3">
        (8) Interface: настроен хранить у себя 1 Flawed Budding Certus Quartz, есть Crafting Card.
        <Row><BlockImage id="flawed_budding_quartz" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="1.5 0.5 0" color="#00ff00">
        К основной сети, Charger Automation и Throwing-In-Water Automation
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

* У первого <ItemLink id="annihilation_plane" /> (1) нет интерфейса, настроить его нельзя, но можно зачаровать на Fortune.
* Первый <ItemLink id="storage_bus" /> (2) отфильтрован на <ItemLink id="certus_quartz_crystal" />.

### Разрушитель блоков Certus:

* У второго <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить его нельзя, но его необходимо зачаровать на Silk Touch.
* Второй <ItemLink id="storage_bus" /> (4) отфильтрован на <ItemLink id="quartz_block" />.

### Установщик блоков Budding:

* <ItemLink id="formation_plane" /> (5) находится в настройках по умолчанию.
* <ItemLink id="import_bus" /> (6) отфильтрован на <ItemLink id="flawed_budding_quartz" />.

### В основной сети:

* Третий <ItemLink id="storage_bus" /> (7) отфильтрован на <ItemLink id="certus_quartz_crystal" />, и его
  [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше, чем у твоего основного хранилища.
* <ItemLink id="interface" /> (8) настроен хранить у себя 1 Flawed Budding Certus Quartz, и у него есть <ItemLink id="crafting_card" />.

## Как это работает

### Разрушитель кластеров:

Подсеть разрушителя кластеров работает очень похоже на подсеть в [простой ферме Certus](simple-certus-farm.md).

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ним, но может сломать только <ItemLink id="quartz_cluster" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованный на <ItemLink id="certus_quartz_crystal" />.
2. <ItemLink id="storage_bus" /> складывает кристаллы кварца Certus в бочку.

### Разрушитель блоков Certus

Подсеть разрушителя блоков Certus нужна, чтобы ломать истощённый блок Budding, когда он превратится в обычный <ItemLink id="quartz_block" />.
Работает она похоже на разрушитель кластеров.

1. <ItemLink id="annihilation_plane" /> пытается сломать то, что перед ним, но может сломать только <ItemLink id="quartz_block" />,
   потому что единственное хранилище в подсети — это <ItemLink id="storage_bus" />, отфильтрованный на <ItemLink id="quartz_block" />. 
   У плоскости должен быть Silk Touch, чтобы блок Budding не деградировал при разрушении и плоскость не сломала его преждевременно.
2. <ItemLink id="storage_bus" /> складывает блок кварца Certus в <ItemLink id="interface" />, чтобы
   [Throwing-In-Water Automation](throw-in-water-automation.md) могла использовать его для создания нового <ItemLink id="flawed_budding_quartz" />.

### Установщик блоков Budding

Подсеть установщика блоков Budding нужна, чтобы поставить новый <ItemLink id="flawed_budding_quartz" />, когда подсеть-разрушитель сломает старый истощённый.

1. <ItemLink id="import_bus" /> импортирует блок Budding из <ItemLink id="interface" /> в [сетевое хранилище](../ae2-mechanics/import-export-storage.md)
2. Единственное хранилище в подсети — это <ItemLink id="formation_plane" />, который ставит блок Budding.

### В основной сети

* <ItemLink id="storage_bus" /> даёт основной сети (а также [Charger Automation](charger-automation.md)) доступ ко всем кристаллам кварца Certus в бочке. Ему задан
  высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы кристаллы кварца Certus в первую очередь
  возвращались в бочку, а не в твоё основное хранилище.
* <ItemLink id="interface" /> даёт подсети установщика блоков Budding доступ к <ItemLink id="flawed_budding_quartz" /> и
    позволяет подсети разрушителя блоков Certus вернуть истощённые блоки в основную сеть.
    <ItemLink id="crafting_card" /> позволяет интерфейсу запрашивать новые блоки Budding через [автосоздание](../ae2-mechanics/autocrafting.md) основной сети.
