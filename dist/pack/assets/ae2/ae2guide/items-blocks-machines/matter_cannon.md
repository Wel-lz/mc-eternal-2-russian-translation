---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Matter Cannon
  icon: matter_cannon
  position: 410
categories:
- tools
item_ids:
- ae2:matter_cannon
---

# Matter Cannon

<ItemImage id="matter_cannon" scale="4" />

Matter Cannon — портативный рельсотрон, стреляющий мелкими предметами, например <ItemLink id="matter_ball" /> и металлическими самородками. Урон
зависит от выпущенного предмета: «тяжёлые» предметы вроде золотых самородков (10 урона) наносят больше урона, чем лёгкие вроде Matter Ball (2 урона).
Базовый расход энергии — 1600 AE за выстрел.

Если параметр конфигурации «matterCannonBlockDamage» включён (true), пушка будет ломать блоки в зависимости от их прочности и
урона боеприпаса.

Её энергию можно пополнить в <ItemLink id="charger" />.

Matter Cannon работают как [ячейки хранилища](storage_cells.md), и проще всего заполнить их магазин боеприпасов, вставив
пушку в слот для ячейки в <ItemLink id="chest" />

## Улучшения

Matter Cannon поддерживают следующие [улучшения](upgrade_cards.md), которые вставляются через <ItemLink id="cell_workbench" />:

*   <ItemLink id="fuzzy_card" /> позволяет разбивать ячейку по уровню повреждения и/или игнорировать NBT предмета
*   <ItemLink id="inverter_card" /> переключает фильтр с белого списка на чёрный
*   <ItemLink id="speed_card" /> увеличивает энергию, расходуемую на каждый выстрел, благодаря чему он получается мощнее.
*   <ItemLink id="void_card" /> уничтожает вставляемые предметы, если ячейка заполнена. Будь осторожен с настройкой разбиения!
*   <ItemLink id="energy_card" /> увеличивает ёмкость батареи

## Рецепт

<RecipeFor id="matter_cannon" />
