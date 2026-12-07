---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Vibration Chamber
  icon: vibration_chamber
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:vibration_chamber
---

# Vibration Chamber

<BlockImage id="vibration_chamber" p:active="true" scale="8" />

Хотя основной предполагаемый способ подачи [энергии](../ae2-mechanics/energy.md) в сеть — это
<ItemLink id="energy_acceptor" />, Vibration Chamber может напрямую вырабатывать небольшое и среднее количество AE.

По умолчанию (без [улучшений](upgrade_cards.md) и с конфигурацией по умолчанию) он вырабатывает 40 AE/t.

Когда хранилище [энергии](../ae2-mechanics/energy.md) сети заполнено, Vibration Chamber снижает мощность, чтобы экономить
топливо, но полностью отключиться не может.

## Настройки

*   Vibration Chamber даёт доступ к глобальной настройке отображения энергии в AE или E/FE.

## Улучшения

Vibration Chamber поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="energy_card" /> повышает эффективность камеры на +50%, максимум до +150%, то есть до 250% от базовой эффективности.
*   <ItemLink id="speed_card" /> повышает скорость сжигания камеры на +50%, максимум до +150%, то есть до 250% от базовой выходной мощности.

## Конфигурация

Свойства Vibration Chamber можно изменить в файле common.json в папке ae2 внутри папки config в твоём каталоге .minecraft\

*   baseEnergyPerFuelTick задаёт базовую эффективность Vibration Chamber без улучшений.
*   minEnergyPerGameTick задаёт минимально возможную выработку энергии (камера всегда будет понемногу расходовать топливо, даже если сети
    не нужна энергия).
*   maxEnergyPerGameTick задаёт максимальную выходную мощность (и скорость) Vibration Chamber без улучшений.

## Рецепт

<RecipeFor id="vibration_chamber" />
