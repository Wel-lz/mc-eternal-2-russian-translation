---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: P2P Tunnels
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

# Point To Point Tunnels

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

P2P-туннели позволяют переносить предметы, жидкости, сигналы редстоуна, энергию, свет и [каналы](../ae2-mechanics/channels.md)
по сети, не взаимодействуя напрямую с самой сетью. Существует много вариантов P2P-туннелей, но каждый
переносит только свой тип вещей. По сути, они работают как порталы, напрямую соединяющие
две грани блоков на расстоянии. Они не двусторонние: есть определённые входы и выходы.

![Portal](../assets/assemblies/p2p_portal.png)

Например, воронка, обращённая к Item P2P, будет работать так, будто она напрямую соединена с бочкой, и предметы пойдут.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_hopper_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Однако две бочки рядом друг с другом предметами обмениваться не будут.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_barrel_barrel.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Есть и другие варианты, например Redstone P2P.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_redstone.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Типы P2P-туннелей и настройка на тип

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_tunnels.snbt" />
  <IsometricCamera yaw="180" pitch="90" />
</GameScene>

Типов P2P-туннелей много. Напрямую создаётся только ME P2P Tunnel, остальные получаются нажатием ПКМ по другим
P2P-туннелям с определёнными предметами:
- ME P2P Tunnel выбирается нажатием ПКМ любым [кабелем](../items-blocks-machines/cables.md).
- Redstone P2P Tunnel выбирается нажатием ПКМ разными компонентами редстоуна.
- Item P2P Tunnel выбирается нажатием ПКМ сундуком или воронкой.
- Fluid P2P Tunnel выбирается нажатием ПКМ ведром или бутылкой.
- Energy P2P Tunnel выбирается нажатием ПКМ почти любым предметом, содержащим энергию.
- Light P2P Tunnel выбирается нажатием ПКМ факелом или светокаменной пылью (Glowstone)

У некоторых типов туннелей есть особенности. Например, каналы ME P2P Tunnel не могут проходить через другие ME P2P Tunnel, а
Energy P2P Tunnel косвенно взимают налог в 2.5% с FE, проходящей через них, увеличивая свой
расход [энергии](../ae2-mechanics/energy.md).

## Самая распространённая форма P2P

Чаще всего ME P2P Tunnel используют, чтобы уплотнить передачу [каналов](../ae2-mechanics/channels.md).
Вместо пучка плотных кабелей один плотный кабель может переносить множество каналов.

В этом примере 8 входов ME P2P берут 256 каналов (8*32) из <ItemLink id="controller" /> основной сети, а 8 выходов ME P2P 
выдают их в другом месте. Обрати внимание: каждый вход или выход P2P-туннеля занимает 1 канал. Так можно провести множество каналов 
по тонкому кабелю. А поскольку наши P2P-туннели находятся в отдельной [подсети](../ae2-mechanics/subnetworks.md), мы
не тратим на это ни одного канала основной сети! Также заметь: хотя P2P-туннели можно ставить прямо
вплотную к контроллеру, между ними можно поставить [плотный умный кабель](../items-blocks-machines/cables.md#smart-cable), чтобы проще видеть каналы.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/p2p_compact_channels.snbt" />

  <BoxAnnotation color="#dddddd" min="1.3 1.3 6.3" max="2 2.7 6.7">
        Quartz Fiber передаёт энергию между основной сетью и P2P-подсетью.
  </BoxAnnotation>

  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

Ещё один пример (в том числе с использованием [Quantum Bridge](quantum_bridge.md)) — вот эта схема из MS Paint, которую мне лень
было приводить в порядок:

![P2P and quantum bridges](../assets/diagrams/p2p_quantum_network.png)

## Вложенность

Однако так нельзя пропустить бесконечное число каналов по одному кабелю. Канал ME P2P Tunnel не
проходит через другой ME P2P Tunnel, поэтому вкладывать их рекурсивно нельзя. Посмотри: внешний слой ME P2P Tunnel
на красных кабелях не работает. Учти, что это относится только к ME P2P Tunnel: другие типы P2P-туннелей могут проходить через ME P2P Tunnel,
как видно по прекрасно работающим Redstone P2P Tunnel.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_nesting.snbt" />
  <IsometricCamera yaw="225" pitch="30" />
</GameScene>

## Связывание

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/p2p_linking_frequency.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Концы соединения P2P-туннелей можно связать с помощью <ItemLink id="memory_card" />. Частота отображается
как массив цветов 2x2 на задней стороне туннеля.
- Shift + ПКМ — создать новую частоту связи P2P.
- ПКМ — вставить настройки, карты улучшений или частоту связи.

Туннель, по которому ты нажал Shift + ПКМ, станет входом, а туннель, по которому нажал ПКМ, — выходом. Выходов может быть несколько,
но у ME P2P Tunnel каналы, идущие во вход, делятся между выходами, так что каналы дублировать не получится.

## Рецепт

<RecipeFor id="me_p2p_tunnel" />