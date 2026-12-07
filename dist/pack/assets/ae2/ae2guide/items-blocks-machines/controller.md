---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Controller
  icon: controller
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:controller
---

# The Controller

<BlockImage id="controller" p:state="online" scale="8" />

Controller — маршрутизирующий центр [ME-сети](../ae2-mechanics/me-network-connections.md).
Без него сеть «ad-hoc» и может содержать максимум 8 [устройств](../ae2-mechanics/devices.md), использующих каналы.

В одной [ME-сети](../ae2-mechanics/me-network-connections.md) не может быть 2 контроллеров.

Controller обеспечивает 32 [канала](../ae2-mechanics/channels.md) на каждую грань.

Для работы Controller требуется 6 AE/t на каждый блок контроллера.
Каждый блок контроллера вмещает 8000 AE, так что для больших сетей может понадобиться дополнительное
хранилище энергии. Подробности см. в разделе [энергия](../ae2-mechanics/energy.md).

Мультиблочные Controller можно строить довольно свободно.

<GameScene zoom="2" background="transparent">
  <ImportStructure src="../assets/assemblies/controllers.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Однако нужно соблюдать несколько правил:

1.  Все блоки контроллера в [ME-сети](../ae2-mechanics/me-network-connections.md) должны быть соединены; иначе блоки станут красными.
2.  Размер контроллера не должен превышать 7x7x7; иначе он станет красным.
3.  У блока контроллера могут быть 2 соседних блока не более чем по 1 оси; если блок нарушает это правило, он отключится и станет красным.

<GameScene zoom="2" background="transparent">
  <ImportStructure src="../assets/assemblies/controller_rules.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Если все правила соблюдены и питание есть, контроллер должен светиться и
переливаться цветами.

Нажав ПКМ по Controller, можно открыть тот же интерфейс, что у <ItemLink id="network_tool" />

## Рецепт

<RecipeFor id="controller" />
