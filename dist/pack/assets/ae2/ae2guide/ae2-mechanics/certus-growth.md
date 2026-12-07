---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: Рост Certus
  icon: quartz_cluster
---

# Рост Certus

## По сути, просто скопировано со страницы «Начало работы»

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/budding_certus_1.snbt" />
</GameScene>

Почки кварца Certus прорастают из [блоков Budding Certus](../items-blocks-machines/budding_certus.md), как у аметиста. Если сломать почку, которая ещё не выросла
до конца, из неё выпадет один <ItemLink id="certus_quartz_dust" />, и Fortune на это не влияет. Если сломать полностью выросший кластер, из него выпадет четыре
<ItemLink id="certus_quartz_crystal" />, а Fortune увеличит это число.

Блоки Budding Certus бывают 4 уровней: Flawless, Flawed, Chipped и Damaged.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Каждый раз, когда почка вырастает на одну стадию, у блока Budding есть шанс деградировать на один уровень, пока он в конце концов не превратится
в обычный блок кварца Certus. Их можно чинить (и создавать новые блоки Budding), бросив блок Budding (или
блок кварца Certus) в воду вместе с одним или несколькими <ItemLink id="charged_certus_quartz_crystal" />.

<RecipeFor id="damaged_budding_quartz" />

Блоки Flawless Budding Certus не деградируют и бесконечно производят Certus. Однако их нельзя создать или переместить
киркой, даже с Silk Touch. (Хотя их *можно* переместить с помощью [пространственного хранилища](../ae2-mechanics/spatial-io.md).)

Сами по себе почки кварца Certus растут очень медленно. К счастью, <ItemLink id="growth_accelerator" /> значительно
ускоряет этот процесс, если поставить его рядом с блоком Budding. Построй несколько таких в первую очередь.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_certus_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Если кварца не хватает ещё и на <ItemLink id="energy_acceptor" /> или <ItemLink id="vibration_chamber" />,
можно сделать <ItemLink id="crank" /> и прикрепить его к концу ускорителя.

Автоматический сбор Certus [описан здесь](../example-setups/simple-certus-farm.md).
