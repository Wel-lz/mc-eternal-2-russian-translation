---
navigation:
  parent: example-setups/example-setups-index.md
  title: Специализированное локальное хранилище
  icon: drive
---

# Специализированное локальное хранилище

Благодаря одной из [особенностей интерфейса](../items-blocks-machines/interface.md#special-interactions)
[подсеть](../ae2-mechanics/subnetworks.md) может показывать содержимое своего хранилища основной сети, при этом не видя
хранилище основной сети и занимая всего 1 [канал](../ae2-mechanics/channels.md).

Это удобно для локального хранилища на какой-нибудь ферме: предметы не будут переполнять основное хранилище.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/local_storage.snbt" />

<BoxAnnotation color="#dddddd" min="4 0 0" max="5 2 1">
        (1) Любой способ импорта предметов (здесь это интерфейс)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 0 0" max="4 1 1">
        (2) Дисковод: в нём лежат ячейки. Ячейки нужно отфильтровать на то, что выдаёт ферма.
        В ячейки можно поставить карту равномерного распределения и пустотную карту.
        <Row><ItemImage id="item_storage_cell_4k" scale="2" /> <ItemImage id="equal_distribution_card" scale="2" /> <ItemImage id="void_card" scale="2" /></Row>
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3 1 0" max="4 2 0.3">
        (3) Терминал изготовления: видит содержимое дисковода в подсети, но не видит содержимое хранилища основной сети.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0 0" max="2.3 1 1">
        (4) Интерфейс №2: в конфигурации по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1.7 0 0" max="2 1 1">
        (5) Шина хранения: приоритет выше, чем у основного хранилища; можно отфильтровать на то, что выдаёт ферма.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 2 0.3">
        Терминал изготовления: видит и содержимое хранилища основной сети, *и* подсеть.
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Конфигурации

* Первый <ItemLink id="interface" /> (1) просто принимает предметы от любой фермы и отправляет их в подсеть.
* В <ItemLink id="drive" /> (2) лежат [ячейки](../items-blocks-machines/storage_cells.md). Ячейки нужно
  [разметить](../items-blocks-machines/cell_workbench.md) под то, что выдаёт ферма.
  В ячейки можно поставить <ItemLink id="equal_distribution_card" /> и <ItemLink id="void_card" />.
* Второй <ItemLink id="interface" /> (4) стоит в конфигурации по умолчанию.
* У <ItemLink id="storage_bus" /> [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority) выше,
  чем у основного хранилища. Её можно отфильтровать на то, что выдаёт ферма.

## Как это работает

* <ItemLink id="interface" /> в подсети показывает <ItemLink id="storage_bus" /> в основной сети содержимое
<ItemLink id="drive" />. Это значит, что шина хранения может напрямую забирать предметы из ячеек в дисководе и класть их туда.
* У шины хранения высокий [приоритет](../ae2-mechanics/import-export-storage.md#storage-priority), чтобы предметы в первую очередь
  возвращались в подсеть, а не в основное хранилище.
* Важно: если ячейки в подсети заполнятся, предметы не перетекут в основную сеть. Если ферма из тех,
что ломаются при заторе, можно использовать <ItemLink id="void_card" />, чтобы вместо этого уничтожать лишние предметы.
* Если ферма выдаёт несколько предметов, <ItemLink id="equal_distribution_card" /> не дадут одному предмету забить все ячейки
  и не оставить места для остальных.
