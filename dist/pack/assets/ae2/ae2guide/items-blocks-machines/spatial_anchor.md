---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Spatial Anchor
  icon: spatial_anchor
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:spatial_anchor
---

# Spatial Anchor

<BlockImage id="spatial_anchor" p:powered="true" scale="8"/>

Чтобы любое из [устройств](../ae2-mechanics/devices.md) сети AE2 работало, сеть должна быть прогружена, а если загружена лишь её часть,
она может работать неправильно. Spatial Anchor решает эту проблему. Он принудительно загружает чанки, которые занимает его сеть.
Достаточно одного кабеля, пересекающего границу чанка, чтобы загрузить новый чанк.

Он распространяет свою «загрузку» через [квантовые мосты](quantum_bridge.md), но не между измерениями, так что если
у тебя есть квантовый мост в Нижний мир, нужен Spatial Anchor и в сети твоей базы, и в сети в Нижнем мире.

По умолчанию он также включает случайные тики в загруженных им чанках; это можно отключить в конфигурации ae2.

Его можно поворачивать с помощью <ItemLink id="certus_quartz_wrench" />, если вдруг тебе это зачем-то нужно.

## Настройки

*   Spatial Anchor даёт доступ к глобальной настройке отображения энергии в AE или E/FE.
*   В мире можно показать голограмму с загружаемыми чанками.

## Энергия

Spatial Anchor потребляет [энергию](../ae2-mechanics/energy.md) по такой формуле:

e = 80 + (x\*(x+1))/2

где x — число загружаемых чанков

## Рецепт

<RecipeFor id="spatial_anchor" />
