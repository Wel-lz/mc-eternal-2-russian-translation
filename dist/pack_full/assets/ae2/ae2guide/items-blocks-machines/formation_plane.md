---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Плоскость формирования
  icon: formation_plane
  position: 210
categories:
- devices
item_ids:
- ae2:formation_plane
---

# Плоскость формирования

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/formation_plane.snbt" />
</GameScene>

Плоскость формирования ставит блоки и выбрасывает предметы. Она работает похоже на <ItemLink id="storage_bus" />, только на вставку:
ставит/выбрасывает, когда в неё «сохраняют» что-то [устройства](../ae2-mechanics/devices.md), вставляющие предметы в [хранилище сети](../ae2-mechanics/import-export-storage.md),
например <ItemLink id="import_bus" /> и <ItemLink id="interface" />.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/formation_plane_demonstration.snbt" />
  <IsometricCamera yaw="255" pitch="30" />
</GameScene>

Это [устройство](../ae2-mechanics/devices.md) использует механику шины хранения в таких схемах, как [трубные подсети](../example-setups/pipe-subnet.md),
и может заменять шины хранения в этих схемах, если нужно выбрасывать предметы/ставить блоки, а не транспортировать предметы.

Это [подчасти кабеля](../ae2-mechanics/cable-subparts.md).

**НЕ ЗАБУДЬ РАЗРЕШИТЬ ФЕЙКОВЫХ ИГРОКОВ В ПРИВАТЕ ЧАНКА**

## Фильтрация

По умолчанию плоскость ставит/выбрасывает всё. Предметы, помещённые в слоты фильтра, работают как белый список:
ставиться будут только они.

Предметы и жидкости можно перетаскивать в слоты из JEI/REI, даже если у тебя нет этого предмета.

Нажми ПКМ контейнером с жидкостью (например, ведром или баком), чтобы установить в фильтр саму жидкость, а не предмет-ведро или бак.

## Приоритет

Приоритеты задаются нажатием на гаечный ключ в правом верхнем углу интерфейса.
Поступающие в сеть предметы сначала направляются в хранилище с наивысшим приоритетом.

## Настройки

*   Плоскость можно настроить на установку блоков в мире или на выбрасывание предметов

## Улучшения

Плоскость формирования поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="capacity_card" /> увеличивает количество слотов фильтра
*   <ItemLink id="fuzzy_card" /> позволяет плоскости фильтровать по уровню повреждения и/или игнорировать NBT предмета
*   <ItemLink id="inverter_card" /> превращает фильтр из белого списка в чёрный

## Рецепт

<RecipeFor id="formation_plane" />
