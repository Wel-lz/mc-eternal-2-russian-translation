---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Зарядник
  icon: charger
  position: 310
categories:
- machines
item_ids:
- ae2:charger
---

# Зарядник

<BlockImage id="charger" scale="8" />

Зарядник позволяет заряжать
поддерживаемые инструменты и <ItemLink id="certus_quartz_crystal" />.

Питание подаётся сверху или снизу, через [кабели](cables.md) AE2 или силовые кабели других модов. Он принимает
как энергию AE2 (AE), так и энергию Forge (FE). Предметы можно вставлять и извлекать с любой стороны. Извлечь можно только результаты,
так что фильтры не нужны, чтобы по ошибке не вынуть кристаллы истинного кварца вместо заряженных. Его можно поворачивать с помощью
<ItemLink id="certus_quartz_wrench" />, чтобы упростить автоматизацию.

Можно использовать для создания <ItemLink id="charged_certus_quartz_crystal" />
из <ItemLink id="certus_quartz_crystal" /> и <ItemLink id="meteorite_compass" /> из <ItemLink id="minecraft:compass" />.

Чтобы запитать его вручную, поставь <ItemLink id="crank" /> сверху или снизу и нажимай на него ПКМ, пока предмет не зарядится.

Также он служит рабочим местом жителя AE2.

## Простая автоматизация

Например, возможность поворота позволяет частично автоматизировать зарядники вот так:

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/charger_hopper.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Рецепт

<RecipeFor id="charger" />
