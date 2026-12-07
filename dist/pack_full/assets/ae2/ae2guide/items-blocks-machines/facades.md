---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Фасады
  icon: facade
  icon_nbt: '{item: "minecraft:stone"}'
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:facade
---

# Фасады

Фасады помогают сделать твою базу аккуратнее. Они могут закрывать кабели обоих размеров и делаться из многих
видов блоков.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/facades_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Они могут закрывать все стороны кабеля, но [подчасти](../ae2-mechanics/cable-subparts.md) и соединения кабеля
всё равно будут выступать наружу.

<GameScene zoom="6"  interactive={true}>
  <ImportStructure src="../assets/assemblies/facades_2.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Подойди к делу с умом: используй их, чтобы улучшить оформление базы или сделать блоки с разными текстурами на каждой стороне.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/facades_3.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Скрытие фасадов

Фасады скрываются, пока в любой руке находится <a href="network_tool.md">сетевой инструмент</a>.

С блоками за скрытыми фасадами можно взаимодействовать, не снимая сами фасады.

## Рецепт

Помести блок, текстуру которого хочешь получить, в центр из 4 <ItemLink id="cable_anchor" />.

![Рецепт фасада](../assets/diagrams/facade_recipe.png)

