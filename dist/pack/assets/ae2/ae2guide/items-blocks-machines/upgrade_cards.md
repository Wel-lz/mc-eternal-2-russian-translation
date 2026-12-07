---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Upgrade Cards
  icon: speed_card
  position: 410
categories:
- tools
item_ids:
- ae2:basic_card
- ae2:advanced_card
- ae2:redstone_card
- ae2:capacity_card
- ae2:void_card
- ae2:fuzzy_card
- ae2:speed_card
- ae2:inverter_card
- ae2:crafting_card
- ae2:equal_distribution_card
- ae2:energy_card
---

# Upgrade Cards

<Row>
  <ItemImage id="redstone_card" scale="2" />

  <ItemImage id="capacity_card" scale="2" />

  <ItemImage id="void_card" scale="2" />

  <ItemImage id="fuzzy_card" scale="2" />

  <ItemImage id="speed_card" scale="2" />

  <ItemImage id="inverter_card" scale="2" />

  <ItemImage id="crafting_card" scale="2" />

  <ItemImage id="equal_distribution_card" scale="2" />

  <ItemImage id="energy_card" scale="2" />
</Row>

Карты улучшений меняют поведение [устройств](../ae2-mechanics/devices.md) и механизмов AE2: повышают их скорость, увеличивают
число слотов фильтра, добавляют управление редстоуном и так далее.

## Компоненты карт

<Row>
  <ItemImage id="basic_card" scale="2" />

  <ItemImage id="advanced_card" scale="2" />
</Row>

Карты создаются из базовых или продвинутых основ для карт

<Row>
  <RecipeFor id="basic_card" />

  <RecipeFor id="advanced_card" />
</Row>

## Redstone Card

<ItemImage id="redstone_card" scale="2" />

Redstone Card добавляет управление редстоуном: в интерфейсе устройства появляется кнопка-переключатель между различными условиями редстоуна.

<RecipeFor id="redstone_card" />

## Capacity Card

<ItemImage id="capacity_card" scale="2" />

Capacity Card увеличивает число слотов фильтра в Import Bus, Export Bus, Storage Bus и Formation Plane.

<RecipeFor id="capacity_card" />

## Overflow Destruction Card

<ItemImage id="void_card" scale="2" />

Overflow Destruction Card можно применить к [Storage Cell](storage_cells.md) в <ItemLink id="cell_workbench" />,
и она будет удалять поступающие предметы, если ячейка заполнена. (не забудь [разбить](cell_workbench.md) свои ячейки!) В сочетании с Equal Distribution Card
предметы будут уничтожаться, если секция ячейки этого конкретного предмета заполнена, даже если секции других предметов пусты.

<RecipeFor id="void_card" />

## Fuzzy Card

<ItemImage id="fuzzy_card" scale="2" />

Fuzzy Card позволяет устройствам и инструментам с фильтрами фильтровать по уровню повреждения и/или игнорировать NBT предмета, благодаря чему можно экспортировать
все железные топоры независимо от уровня повреждения и зачарований или только повреждённые алмазные мечи, но не полностью отремонтированные.

Ниже показан пример того, как работают режимы нечёткого сравнения повреждений: слева — настройка
шины, сверху — сравниваемый предмет.

| 25%                    | Кирка с 10% повреждений | Кирка с 30% повреждений | Кирка с 80% повреждений | Полностью отремонтированная кирка |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| Почти сломанная кирка  | ✅                   | \*\*\*\*            | \*\*\*\*            | \*\*\*\*            |
| Полностью отремонтированная кирка | \*\*\*\*            | ✅                   | ✅                   | ✅                   |

| 50%                    | Кирка с 10% повреждений | Кирка с 30% повреждений | Кирка с 80% повреждений | Полностью отремонтированная кирка |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| Почти сломанная кирка  | ✅                   | ✅                   | \*\*\*\*            | \*\*\*\*            |
| Полностью отремонтированная кирка | \*\*\*\*            | \*\*\*\*            | ✅                   | ✅                   |

| 75%                    | Кирка с 10% повреждений | Кирка с 30% повреждений | Кирка с 80% повреждений | Полностью отремонтированная кирка |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| Почти сломанная кирка  | ✅                   | ✅                   | \*\*\*\*            | \*\*\*\*            |
| Полностью отремонтированная кирка | \*\*\*\*            |                     | ✅                   | ✅                   |

| 99%                    | Кирка с 10% повреждений | Кирка с 30% повреждений | Кирка с 80% повреждений | Полностью отремонтированная кирка |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| Почти сломанная кирка  | ✅                   | ✅                   | ✅                   | \*\*\*\*            |
| Полностью отремонтированная кирка | \*\*\*\*            | \*\*\*\*            | \*\*\*\*            | ✅                   |

| Игнорировать           | Кирка с 10% повреждений | Кирка с 30% повреждений | Кирка с 80% повреждений | Полностью отремонтированная кирка |
| ---------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| Почти сломанная кирка  | ✅                   | ✅                   | ✅                   | **✅**               |
| Полностью отремонтированная кирка | **✅**               | **✅**               | **✅**               | ✅                   |

<RecipeFor id="fuzzy_card" />

## Acceleration Card

<ItemImage id="speed_card" scale="2" />

Acceleration Card ускоряет работу: Import Bus и Export Bus перемещают больше предметов за операцию, а Inscriber
и сборщики работают быстрее.

<RecipeFor id="speed_card" />

## Inverter Card

<ItemImage id="inverter_card" scale="2" />

Inverter Card переключает фильтры в устройствах и инструментах с белого списка на чёрный.

<RecipeFor id="inverter_card" />

## Crafting Card

<ItemImage id="crafting_card" scale="2" />

Crafting Card позволяет устройству отправлять запросы на создание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md),
чтобы получать нужные предметы.

<RecipeFor id="crafting_card" />

## Equal Distribution Card

<ItemImage id="equal_distribution_card" scale="2" />

Equal Distribution Card можно применить к [Storage Cell](storage_cells.md) в <ItemLink id="cell_workbench" />, и она
разделит ячейку на секции равного размера в соответствии с тем, на что карта [разбита](cell_workbench.md). Это не даёт одному типу предметов полностью
заполнить ячейку.

<RecipeFor id="equal_distribution_card" />

## Energy Card

<ItemImage id="energy_card" scale="2" />

Energy Card увеличивает запас энергии у некоторых инструментов, например портативных терминалов, и делает <ItemLink id="vibration_chamber" />
эффективнее.

<RecipeFor id="energy_card" />
