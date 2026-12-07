---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Шина переключения
  icon: toggle_bus
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:toggle_bus
- ae2:inverted_toggle_bus
---

# Шина переключения

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/assemblies/toggle_bus.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

Шина, которая работает подобно <ItemLink id="fluix_glass_cable" /> или другим кабелям, но
позволяет переключать состояние соединения редстоуном. Это позволяет отрезать
часть [МЭ-сети](../ae2-mechanics/me-network-connections.md).

Эта часть включает соединение при поданном сигнале редстоуна, а <ItemLink id="inverted_toggle_bus" /> работает наоборот:
при сигнале она отключает соединение.

Учти: переключение может привести к перезагрузке сети и пересчёту подключённых устройств.

Они являются [субчастями кабеля](../ae2-mechanics/cable-subparts.md).

## Рецепты

<RecipeFor id="toggle_bus" />

<RecipeFor id="inverted_toggle_bus" />
