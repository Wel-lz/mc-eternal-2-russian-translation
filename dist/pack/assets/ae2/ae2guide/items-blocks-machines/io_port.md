---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: ME IO Port
  icon: io_port
  position: 210
categories:
- devices
item_ids:
- ae2:io_port
---

# ME I/O Port

<BlockImage id="io_port" p:powered="true" scale="8" />

IO Port позволяет быстро заполнять [ячейки хранилища](../items-blocks-machines/storage_cells.md) из
[хранилища сети](../ae2-mechanics/import-export-storage.md) или опустошать их в него.

Его можно поворачивать с помощью <ItemLink id="certus_quartz_wrench" />.

## Настройки

*   IO Port можно настроить так, чтобы он перемещал ячейку в выходные слоты, когда ячейка пуста, заполнена или когда работа завершена.
*   Если вставить <ItemLink id="redstone_card" />, появятся варианты разных условий по редстоуну
*   В центре интерфейса есть стрелка, задающая направление передачи: из ячейки в [хранилище сети](../ae2-mechanics/import-export-storage.md)
    или из хранилища в ячейку.

## Улучшения

IO Port поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="speed_card" /> увеличивает количество предметов, перемещаемых за одну операцию
*   <ItemLink id="redstone_card" /> добавляет управление редстоуном: работа при высоком сигнале, при низком сигнале или один раз за импульс

## Рецепт

<RecipeFor id="io_port" />
