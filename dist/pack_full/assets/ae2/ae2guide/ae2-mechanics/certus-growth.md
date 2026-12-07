---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: Рост истинного кварца
  icon: quartz_cluster
---

# Рост истинного кварца

## По сути, просто скопировано со страницы «Начало работы»

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/budding_certus_1.snbt" />
</GameScene>

Бутоны истинного кварца прорастают из [цветущих блоков истинного кварца](../items-blocks-machines/budding_certus.md), как у аметиста. Если сломать бутон, который ещё не вырос
до конца, из него выпадет одна <ItemLink id="certus_quartz_dust" />, и удача на это не влияет. Если сломать полностью выросший кластер, из него выпадет четыре
<ItemLink id="certus_quartz_crystal" />, а удача увеличит это число.

Цветущие блоки истинного кварца бывают 4 уровней: безупречные, потресканные, сколотые и повреждённые.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_blocks.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Каждый раз, когда бутон вырастает на одну стадию, у цветущего блока есть шанс деградировать на один уровень, пока он в конце концов не превратится
в обычный блок истинного кварца. Их можно чинить (и создавать новые цветущие блоки), бросив цветущий блок (или
блок истинного кварца) в воду вместе с одним или несколькими <ItemLink id="charged_certus_quartz_crystal" />.

<RecipeFor id="damaged_budding_quartz" />

Безупречные цветущие блоки истинного кварца не деградируют и бесконечно производят истинный кварц. Однако их нельзя создать или переместить
киркой, даже с шёлковым касанием. (Хотя их *можно* переместить с помощью [пространственного хранилища](../ae2-mechanics/spatial-io.md).)

Сами по себе бутоны истинного кварца растут очень медленно. К счастью, <ItemLink id="growth_accelerator" /> значительно
ускоряет этот процесс, если поставить его рядом с цветущим блоком. Построй несколько таких в первую очередь.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/budding_certus_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Если кварца не хватает ещё и на <ItemLink id="energy_acceptor" /> или <ItemLink id="vibration_chamber" />,
можно сделать <ItemLink id="crank" /> и прикрепить его к концу ускорителя.

Автоматический сбор истинного кварца [описан здесь](../example-setups/simple-certus-farm.md).
