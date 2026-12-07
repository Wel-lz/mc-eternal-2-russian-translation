---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Цветущий блок истинного кварца
  icon: flawless_budding_quartz
  position: 010
categories:
- misc ingredients blocks
item_ids:
- ae2:flawless_budding_quartz
- ae2:flawed_budding_quartz
- ae2:chipped_budding_quartz
- ae2:damaged_budding_quartz
- ae2:small_quartz_bud
- ae2:medium_quartz_bud
- ae2:large_quartz_bud
- ae2:quartz_cluster
---

# Цветущий блок истинного кварца

(см. также [Рост истинного кварца](../ae2-mechanics/certus-growth.md))

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Бутоны истинного кварца вырастают на цветущих блоках истинного кварца, как аметист. Они встречаются в [метеоритах](../ae2-mechanics/meteorites.md).
Цветущих блоков истинного кварца 4 уровня: безупречный, потресканный, сколотый и повреждённый. Проще всего определить их
с помощью модов вроде HWYLA, Jade, The One Probe и т. п. (или экрана F3).

У потресканного, сколотого и повреждённого цветущего блока истинного кварца при каждом росте бутона на одну стадию блок может
ухудшиться на один уровень и в конце концов превратиться в обычный <ItemLink id="quartz_block" />.

Безупречный цветущий блок истинного кварца не ухудшается от роста бутонов и служит бесконечным источником.

Если сломать цветущий блок истинного кварца обычной киркой, он ухудшится на 1 уровень. Если сломать киркой
с шёлковым касанием, он не ухудшится, кроме безупречного. **Это значит, что безупречный цветущий блок истинного кварца нельзя
подобрать и перенести киркой**. Вместо этого можно использовать [пространственное хранилище](../ae2-mechanics/spatial-io.md), чтобы
вырезать и вставить безупречные цветущие блоки в другое место.

## Рецепты

Потресканный, сколотый и повреждённый цветущий блок истинного кварца создаётся так: брось цветущий блок предыдущего уровня (или <ItemLink id="quartz_block" />)
в воду с одним или несколькими <ItemLink id="charged_certus_quartz_crystal" />.

Безупречный цветущий блок истинного кварца создать нельзя, его можно только найти в мире.

<Row>
  <RecipeFor id="damaged_budding_quartz" />

  <RecipeFor id="chipped_budding_quartz" />

  <RecipeFor id="flawed_budding_quartz" />
</Row>
