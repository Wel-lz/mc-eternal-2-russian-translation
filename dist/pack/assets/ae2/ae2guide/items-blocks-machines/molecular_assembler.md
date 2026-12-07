---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Molecular Assembler
  icon: molecular_assembler
  position: 310
categories:
- machines
item_ids:
- ae2:molecular_assembler
---

# Molecular Assembler

<BlockImage id="molecular_assembler" scale="8" />

Molecular Assembler принимает предметы и выполняет операцию, заданную соседним <ItemLink id="pattern_provider" />
или вставленным <ItemLink id="crafting_pattern" />, <ItemLink id="smithing_table_pattern" /> либо <ItemLink id="stonecutting_pattern" />,
после чего выталкивает результат в соседние инвентари.

У этого сборщика есть шаблон создания с рецептом 1 Oak Log = 4 Oak Planks. Когда в верхнюю воронку подают Oak Log,
сборщик создаёт Oak Planks и выплёвывает их в нижнюю воронку.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/standalone_assembler.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Основное применение Molecular Assembler

Но главное их применение — рядом с <ItemLink id="pattern_provider" />. В этом случае Pattern Provider ведут себя особым образом:
они передают соседним сборщикам информацию о нужном шаблоне вместе с ингредиентами. Поскольку сборщики сами выталкивают результаты
создания в соседние инвентари (а значит, и в слоты возврата Pattern Provider), сборщика на Pattern Provider
достаточно, чтобы автоматизировать шаблоны создания.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/assembler_tower.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Улучшения

Molecular Assembler поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="speed_card" />

## Рецепт

<RecipeFor id="molecular_assembler" />

## Примечание

Optifine ломает функцию «выталкивать в соседние инвентари», поэтому большинство установок создания со сборщиками работать не будет.