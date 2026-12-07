---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Energy Cells
  icon: energy_cell
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:energy_cell
- ae2:dense_energy_cell
- ae2:creative_energy_cell
---

# Energy Cells

<Row gap="20">
  <BlockImage id="energy_cell" scale="8" p:fullness="4" />

  <BlockImage id="dense_energy_cell" scale="8" p:fullness="4" />

  <BlockImage id="creative_energy_cell" scale="8" />
</Row>

Energy Cell увеличивают хранилище [энергии](../ae2-mechanics/energy.md) сети. Некоторый запас энергии помогает сгладить
скачки потребления, когда вставляется или извлекается много предметов, а большие объёмы хранилища энергии
позволяют сети работать, пока энергия не вырабатывается (например, ночью при использовании солнечных панелей), или справляться с огромным мгновенным
потреблением энергии [пространственным хранилищем](../ae2-mechanics/spatial-io.md).

## Индикаторы заряда

<Row>
<BlockImage id="energy_cell" scale="4" p:fullness="0" />
<BlockImage id="energy_cell" scale="4" p:fullness="1" />
<BlockImage id="energy_cell" scale="4" p:fullness="2" />
<BlockImage id="energy_cell" scale="4" p:fullness="3" />
<BlockImage id="energy_cell" scale="4" p:fullness="4" />
</Row>

Полоски на боковой грани ячейки показывают, сколько в ней энергии.

*   0 — заряд ниже 25%
*   1 — заряд от 25% до 50%
*   2 — заряд от 50% до 75%
*   3 — заряд от 75% до 99%
*   4 — заряд выше 99%

## Виды ячеек

*   <ItemLink id="energy_cell" /> вмещает 200k AE, и одной такой должно хватить в большинстве случаев: она легко справляется со скачками питания
    при обычной работе сети.
*   <ItemLink id="dense_energy_cell" /> вмещает 1.6M AE и нужна, когда хочешь питать сеть от накопленной энергии или
    справляться с огромным мгновенным потреблением энергии крупными установками [пространственного хранилища](../ae2-mechanics/spatial-io.md).
*   <ItemLink id="creative_energy_cell" /> — креативный предмет для тестирования, дающий БЕЗГРАНИЧНУЮ МОЩЬЬЬ или как там её.

## Рецепты

<Row>
  <RecipeFor id="energy_cell" />

  <RecipeFor id="dense_energy_cell" />
</Row>
