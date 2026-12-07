---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: P2P тоннели
  icon: me_p2p_tunnel
  position: 210
categories:
- devices
item_ids:
- ae2:me_p2p_tunnel
- ae2:redstone_p2p_tunnel
- ae2:item_p2p_tunnel
- ae2:fluid_p2p_tunnel
- ae2:fe_p2p_tunnel
- ae2:light_p2p_tunnel
---

# Тоннели «точка-точка»

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

P2P тоннели позволяют переносить предметы, жидкости, сигналы редстоуна, энергию, свет и [каналы](../ae2-mechanics/channels.md)
по сети, не взаимодействуя напрямую с самой сетью. Существует много вариантов P2P тоннелей, но каждый
переносит только свой тип вещей. По сути, они работают как порталы, напрямую соединяющие
две грани блоков на расстоянии. Они не двусторонние: есть определённые входы и выходы.

![Портал](../assets/assemblies/p2p_portal.png)

Например, воронка, обращённая к предметному P2P тоннелю, будет работать так, будто она напрямую соединена с бочкой, и предметы пойдут.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_hopper_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Однако две бочки рядом друг с другом предметами обмениваться не будут.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_barrel_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Есть и другие варианты, например редстоуновый P2P тоннель.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_redstone.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Типы P2P тоннелей и настройка на тип

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="180" pitch="90" />
</GameScene>

Типов P2P тоннелей много. Напрямую создаётся только МЭ P2P тоннель, остальные получаются нажатием ПКМ по другим
P2P тоннелям с определёнными предметами:
- МЭ P2P тоннель выбирается нажатием ПКМ любым [кабелем](../items-blocks-machines/cables.md).
- Редстоуновый P2P тоннель выбирается нажатием ПКМ разными компонентами редстоуна.
- Предметный P2P тоннель выбирается нажатием ПКМ сундуком или воронкой.
- Жидкостный P2P тоннель выбирается нажатием ПКМ ведром или бутылкой.
- FE P2P тоннель выбирается нажатием ПКМ почти любым предметом, содержащим энергию.
- Светлый P2P тоннель выбирается нажатием ПКМ факелом или светокамнем

У некоторых типов тоннелей есть особенности. Например, каналы МЭ P2P тоннелей не могут проходить через другие МЭ P2P тоннели, а
FE P2P тоннели косвенно взимают налог в 2.5% с FE, проходящей через них, увеличивая свой
расход [энергии](../ae2-mechanics/energy.md).

## Самая распространённая форма P2P

Чаще всего МЭ P2P тоннель используют, чтобы уплотнить передачу [каналов](../ae2-mechanics/channels.md).
Вместо пучка плотных кабелей один плотный кабель может переносить множество каналов.

В этом примере 8 входов МЭ P2P берут 256 каналов (8*32) из <ItemLink id="controller" /> основной сети, а 8 выходов МЭ P2P 
выдают их в другом месте. Обрати внимание: каждый вход или выход P2P тоннеля занимает 1 канал. Так можно провести множество каналов 
по тонкому кабелю. А поскольку наши P2P тоннели находятся в отдельной [подсети](../ae2-mechanics/subnetworks.md), мы
не тратим на это ни одного канала основной сети! Также заметь: хотя P2P тоннели можно ставить прямо
вплотную к регулятору, между ними можно поставить [плотный умный кабель](../items-blocks-machines/cables.md#smart-cable), чтобы проще видеть каналы.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/p2p_compact_channels.snbt" />

  <BoxAnnotation color="#dddddd" min="1.3 1.3 6.3" max="2 2.7 6.7">
        Кварцевое волокно передаёт энергию между основной сетью и P2P подсетью.
  </BoxAnnotation>

  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

Ещё один пример (в том числе с использованием [квантовых мостов](quantum_bridge.md)) — вот эта схема из MS Пейнт, которую мне лень
было приводить в порядок:

![P2P и квантовые мосты](../assets/diagrams/p2p_quantum_network.png)

## Вложенность

Однако так нельзя пропустить бесконечное число каналов по одному кабелю. Канал МЭ P2P тоннеля не
проходит через другой МЭ P2P тоннель, поэтому вкладывать их рекурсивно нельзя. Посмотри: внешний слой МЭ P2P тоннелей
на красных кабелях не работает. Учти, что это относится только к МЭ P2P тоннелям: другие типы P2P тоннелей могут проходить через МЭ P2P тоннель,
как видно по прекрасно работающим редстоуновым P2P тоннелям.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_nesting.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

## Связывание

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_linking_frequency.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Концы соединения P2P тоннелей можно связать с помощью <ItemLink id="memory_card" />. Частота отображается
как массив цветов 2x2 на задней стороне тоннеля.
- Shift + ПКМ — создать новую частоту связи P2P.
- ПКМ — вставить настройки, карты улучшений или частоту связи.

Тоннель, по которому ты нажал Shift + ПКМ, станет входом, а тоннель, по которому нажал ПКМ, — выходом. Выходов может быть несколько,
но у МЭ P2P тоннелей каналы, идущие во вход, делятся между выходами, так что каналы дублировать не получится.

## Рецепт

<RecipeFor id="me_p2p_tunnel" />