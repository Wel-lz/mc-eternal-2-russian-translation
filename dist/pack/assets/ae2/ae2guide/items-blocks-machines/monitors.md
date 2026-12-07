---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Monitors
  icon: storage_monitor
  position: 210
categories:
- devices
item_ids:
- ae2:storage_monitor
- ae2:conversion_monitor
---

# Monitors

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/assemblies/monitors.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

Мониторы позволяют видеть один вид предмета или жидкости и взаимодействовать с ним, не открывая интерфейс.

Монитор принимает цвет [кабеля](cables.md), на который он установлен.

Если монитор стоит на полу или потолке, его можно поворачивать с помощью <ItemLink id="certus_quartz_wrench" />.

Они являются [субчастями кабеля](../ae2-mechanics/cable-subparts.md).

# Storage Monitor

Показывает предмет или жидкость и их количество. Поставь их рядом со своими фермами или ещё где-нибудь...

*Не* требует [канала](../ae2-mechanics/channels.md).

Управление:

*   ПКМ с предметом или двойной ПКМ с ёмкостью с жидкостью — настроить монитор на этот предмет/жидкость.
*   ПКМ пустой рукой — очистить монитор.
*   Shift + ПКМ пустой рукой — заблокировать монитор.

## Рецепт

<RecipeFor id="storage_monitor" />

# Conversion Monitor

Conversion Monitor похож на Storage Monitor, но позволяет вставлять и извлекать настроенный предмет.

Если настроенный предмет можно создать [автосозданием](../ae2-mechanics/autocrafting.md), а в хранилище его нет, попытка взять
предмет вместо этого откроет окно, где можно указать количество для создания.

*Требует* [канал](../ae2-mechanics/channels.md).

Дополнительное управление:

*   ЛКМ — извлечь стак настроенного предмета или запросить его создание, если в хранилище его нет.
*   ПКМ с любым предметом — вставить этот предмет.
*   ПКМ пустой рукой — вставить весь настроенный предмет из твоего инвентаря.

## Рецепт

<RecipeFor id="conversion_monitor" />
