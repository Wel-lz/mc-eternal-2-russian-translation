---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Приёмщик энергии
  icon: energy_acceptor
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:energy_acceptor
---

# Приёмщик энергии

<Row gap="20">
<BlockImage id="energy_acceptor" scale="8" /> 

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_energy_acceptor.snbt" />
</GameScene>
</Row>

Приёмщик энергии преобразует распространённые виды энергии из других технических модов во внутреннюю форму [энергии](../ae2-mechanics/energy.md) AE2 —
AE. <ItemLink id="controller" /> тоже это умеет, но грани регулятора ценны, поэтому чаще лучше использовать
приёмщик энергии.

Соотношения преобразования энергии Forge и энергии Techreborn:

*   2 FE = 1 AE (Forge)
*   1 E  = 2 AE (Fabric)

Скорость преобразования целиком зависит от того, сколько AE может хранить твоя сеть, по причинам, объяснённым на
[этой странице](../ae2-mechanics/energy.md).

## Варианты

Приёмщик энергии бывает 2 вариантов: обычный и плоский/[подчасть](../ae2-mechanics/cable-subparts.md). Это позволяет делать некоторые установки компактнее.

Приёмщик энергии можно переключать между обычным и плоским видом на верстаке.

## Рецепт

<RecipeFor id="energy_acceptor" />

<RecipeFor id="cable_energy_acceptor" />