---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автозапас через интерфейс
  icon: interface
---

# Автозапас через интерфейс

Можно спросить: «Как поддерживать определённое количество разных предметов в запасе, создавая новые по мере необходимости?»

Одно из решений — использовать <ItemLink id="interface" /> и <ItemLink id="crafting_card" />, чтобы автоматически запрашивать новые предметы
у [автосоздания](../ae2-mechanics/autocrafting.md) твоей сети. Эта схема лучше подходит для поддержания небольшого количества самых разных
предметов.

Эта демонстрационная схема сокращена, чтобы не получилась слишком широкой; скорее всего, оптимально использовать 4 <ItemLink id="interface" /> и 4 <ItemLink id="storage_bus" />,
чтобы задействовать все 8 [каналов](../ae2-mechanics/channels.md) обычного [кабеля](../items-blocks-machines/cables.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_autostocking.snbt" />

<BoxAnnotation color="#dddddd" min="0 0 0" max="2 1 1">
        (1) Интерфейсы: настроены хранить нужные предметы у себя. В них есть карты изготовления.
        <ItemImage id="crafting_card" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 0" max="2 1.3 1">
        (2) Шины хранения: «Режим ввода/вывода» установлен на «Только извлечение».
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="interface" /> (1) настроены хранить нужные предметы у себя: нужный предмет кладётся кликом в их
   верхние слоты или перетаскивается в верхние слоты из JEI, а затем нажатием на значок гаечного ключа над слотами задаётся количество. В них есть <ItemLink id="crafting_card" />.
* <ItemLink id="storage_bus" /> (2) настроены так, что «Режим ввода/вывода» установлен на «Только извлечение».

## Как это работает

1. Если <ItemLink id="interface" /> не может получить из [сетевого хранилища](../ae2-mechanics/import-export-storage.md) достаточно настроенного предмета
   (и в нём есть <ItemLink id="crafting_card" />), он запросит у [автосоздания](../ae2-mechanics/autocrafting.md) сети создать ещё этого предмета.
2. <ItemLink id="storage_bus" /> позволяют сети получать доступ к содержимому интерфейсов.
