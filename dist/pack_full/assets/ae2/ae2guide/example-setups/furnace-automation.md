---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автоматизация печи
  icon: minecraft:furnace
---

# Автоматизация печи

Учти: поскольку здесь используется <ItemLink id="pattern_provider" />, схема рассчитана на встраивание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md).
Если нужно просто автоматизировать печь отдельно, используй воронки, сундуки и всё такое.

Автоматизировать <ItemLink id="minecraft:furnace" /> немного сложнее, чем более простые механизмы вроде [зарядника](../example-setups/charger-automation.md).
Печи нужен ввод с двух разных сторон и вывод с третьей. Переплавляемый предмет нужно подавать в верхнюю грань,
топливо — в боковую, а результат забирать снизу. 

Это можно сделать с помощью <ItemLink id="pattern_provider" />
сверху, <ItemLink id="export_bus" /> сбоку, который постоянно подаёт топливо, и <ItemLink id="import_bus" /> снизу,
который импортирует результаты в сеть. Однако при этом тратятся 3 [канала](../ae2-mechanics/channels.md).

Вот как это можно сделать всего с 1 каналом:

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/furnace_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) Поставщик шаблонов: направленный вариант (через гаечный ключ из истинного кварца) с нужными шаблонами обработки.

        ![Шаблон для железа](../assets/diagrams/furnace_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (2) Интерфейс: в настройках по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="1.3 2 1">
        (3) Шина хранения №1: фильтр на уголь.
        <ItemImage id="minecraft:coal" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 2 0" max="1 2.3 1">
        (4) Шина хранения №2: фильтр с чёрным списком на уголь, через карту-инвертер.
        <Row><ItemImage id="minecraft:coal" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="pattern_provider" /> (1) находится в настройках по умолчанию, с нужными <ItemLink id="processing_pattern" />.
    Направленным его делают, применив к нему <ItemLink id="certus_quartz_wrench" />.

  ![Шаблон для железа](../assets/diagrams/furnace_pattern.png)

* <ItemLink id="interface" /> (2) находится в настройках по умолчанию.
* Первая <ItemLink id="storage_bus" /> (3) отфильтрована на уголь или любое другое топливо, которое ты хочешь использовать.
* Вторая <ItemLink id="storage_bus" /> (4) отфильтрована с чёрным списком на используемое тобой топливо, с помощью <ItemLink id="inverter_card" />.

## Как это работает

1. <ItemLink id="pattern_provider" /> отправляет ингредиенты в <ItemLink id="interface" />.
   (На самом деле для оптимизации он отправляет их напрямую через шины хранения, как будто те — продолжение граней поставщика. Предметы фактически никогда не попадают в интерфейс.)
2. Интерфейс настроен ничего не хранить, поэтому он пытается отправить ингредиенты в [сетевое хранилище](../ae2-mechanics/import-export-storage.md).
3. Единственное хранилище в зелёной подсети — это <ItemLink id="storage_bus" />. Шина с фильтром на уголь кладёт уголь в слот топлива печи через боковую грань.
    Шина с фильтром на всё, КРОМЕ угля, кладёт переплавляемые предметы в верхний слот через верхнюю грань.
4. Печь занимается своим печным делом.
5. Воронка вытаскивает результаты из нижней части печи и кладёт их в слоты возврата поставщика, возвращая их в основную сеть.
