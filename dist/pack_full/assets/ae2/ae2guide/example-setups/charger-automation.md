---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автоматизация зарядника
  icon: charger
---

# Автоматизация зарядника

Учти: поскольку здесь используется <ItemLink id="pattern_provider" />, схема рассчитана на встраивание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md).
Если нужно просто автоматизировать <ItemLink id="charger" /> отдельно, используй воронки, сундуки и всё такое.

Автоматизировать <ItemLink id="charger" /> довольно просто. <ItemLink id="pattern_provider" /> отправляет ингредиент в зарядник, а затем [подсеть-труба](pipe-subnet.md)
или другая предметная труба отправляет результат обратно в поставщик.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/charger_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) Поставщик шаблонов: в настройках по умолчанию, с нужными шаблонами обработки. Также снабжает зарядник энергией.

        ![Шаблон для зарядника](../assets/diagrams/charger_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 0" max="1 1.3 1">
        (2) Шина импорта: в настройках по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (3) Шина хранения: в настройках по умолчанию.
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="pattern_provider" /> (1) находится в настройках по умолчанию, с нужными <ItemLink id="processing_pattern" />.
  Он также снабжает <ItemLink id="charger" /> [энергией](../ae2-mechanics/energy.md), потому что работает как [кабель](../items-blocks-machines/cables.md).
  
    ![Шаблон для зарядника](../assets/diagrams/charger_pattern.png)

* <ItemLink id="import_bus" /> (2) находится в настройках по умолчанию.
* <ItemLink id="storage_bus" /> (3) находится в настройках по умолчанию.

## Как это работает

1. <ItemLink id="pattern_provider" /> отправляет ингредиенты в <ItemLink id="charger" />.
2. Зарядник делает своё дело и заряжает.
3. <ItemLink id="import_bus" /> в зелёной подсети вытаскивает результат из зарядника и пытается сохранить его в
   [сетевом хранилище](../ae2-mechanics/import-export-storage.md).
4. Единственное хранилище в зелёной подсети — это <ItemLink id="storage_bus" />, который сохраняет получившиеся предметы в поставщике шаблонов, возвращая их в основную сеть.
