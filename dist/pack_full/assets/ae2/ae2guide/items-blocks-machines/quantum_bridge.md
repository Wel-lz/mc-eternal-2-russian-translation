---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Квантовый мост
  icon: quantum_ring
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:quantum_link
- ae2:quantum_ring
---

# Квантовый сетевой мост

![Собранный квантовый сетевой мост](../assets/diagrams/quantum_bridge_demonstration.png)

Квантовый сетевой мост может расширять [сеть](../ae2-mechanics/me-network-connections.md) на бесконечные расстояния и даже между измерениями.
Он передаёт всего 32 канала (независимо от того, как кабели подключены к каждой грани), по сути
работая как беспроводной [плотный кабель](cables.md#dense-cable).

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/quantum_bridge_internal_structure_1.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/quantum_bridge_internal_structure_2.snbt" />

  <BoxAnnotation color="#33dd33" min="1 1 1" max="6 2 3">
        Воображаемый кабель между двумя конечными точками
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Учти: **обе стороны должны быть прогружены**, поэтому, если эти 2 стороны далеко друг от друга, нужно использовать <ItemLink id="spatial_anchor" /> или другой
загрузчик чанков.

# Квантовое кольцо

<BlockImage id="quantum_ring" scale="8" />

Восемь таких блоков, размещённых вокруг <ItemLink id="quantum_link" />, образуют
квантовый сетевой мост. Сетевые подключения принимают только 4 блока <ItemLink id="quantum_ring" />, примыкающие к
<ItemLink id="quantum_link" />,
угловые 4 блока к кабелям подключить нельзя.

## Рецепт

<RecipeFor id="quantum_ring" />

# Камера квантовой связи

<BlockImage id="quantum_link" scale="8" />

Один такой блок, окружённый <ItemLink id="quantum_ring" />,
образует квантовый сетевой мост. Этот блок не подключается к кабелям и регистрируется
как часть сети, только когда мост собран целиком.

Инвентарь этого блока вмещает лишь одну <ItemLink id="quantum_entangled_singularity" /> и
доступен для автоматизации.

## Рецепт

<RecipeFor id="quantum_link" />
