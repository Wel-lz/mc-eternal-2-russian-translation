---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Budding Certus Quartz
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

# Budding Certus Quartz

(см. также [Certus Growth](../ae2-mechanics/certus-growth.md))

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Почки Certus Quartz вырастают на budding-блоках Certus, как аметист. Они встречаются в [метеоритах](../ae2-mechanics/meteorites.md).
Budding-блоков Certus 4 уровня: Flawless, Flawed, Chipped и Damaged. Проще всего определить их
с помощью модов вроде HWYLA, Jade, The One Probe и т. п. (или экрана F3).

У Flawed, Chipped и Damaged Budding Certus при каждом росте почки на одну стадию budding-блок может
ухудшиться на один уровень и в конце концов превратиться в обычный <ItemLink id="quartz_block" />.

Flawless Budding Certus не ухудшается от роста почек и служит бесконечным источником.

Если сломать budding-блок Certus обычной киркой, он ухудшится на 1 уровень. Если сломать киркой
с Silk Touch, он не ухудшится, кроме flawless. **Это значит, что Flawless Budding Certus нельзя
подобрать и перенести киркой**. Вместо этого можно использовать [Spatial Storage](../ae2-mechanics/spatial-io.md), чтобы
вырезать и вставить flawless budding-блоки в другое место.

## Рецепты

Flawed, Chipped и Damaged Budding Certus создаются так: брось budding-блок предыдущего уровня (или <ItemLink id="quartz_block" />)
в воду с одним или несколькими <ItemLink id="charged_certus_quartz_crystal" />.

Flawless Budding Certus создать нельзя, его можно только найти в мире.

<Row>
  <RecipeFor id="damaged_budding_quartz" />

  <RecipeFor id="chipped_budding_quartz" />

  <RecipeFor id="flawed_budding_quartz" />
</Row>
