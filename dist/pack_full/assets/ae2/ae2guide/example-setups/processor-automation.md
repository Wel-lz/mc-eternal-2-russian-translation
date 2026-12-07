---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автоматизация процессоров
  icon: inscriber
---

# Автоматизация производства процессоров

Автоматизировать [процессоры](../items-blocks-machines/processors.md) можно по-разному, и вот один из способов.

Эта общая схема подойдёт для любых предметных труб, кондуитов, каналов и прочего, как бы их ни называл мод, лишь бы
их можно было фильтровать.

![Схема процесса](../assets/diagrams/processor_flow_diagram.png)

Ниже подробно описано, как собрать это только на AE2 с помощью [«трубных» подсетей](pipe-subnet.md).

Обрати внимание: поскольку здесь используется <ItemLink id="pattern_provider" />, установка рассчитана на встраивание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md).
Если нужно автоматизировать процессоры отдельно, замени поставщика шаблонов ещё одной бочкой и клади ингредиенты прямо в верхнюю бочку.

Кстати, схема обратно совместима
с прежними версиями AE2: даже если у <ItemLink id="inscriber" /> есть стороны, трубные подсети всё равно вставляют предметы в нужные грани
и извлекают их оттуда.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/processor_automation.snbt" />

  <BoxAnnotation color="#dddddd" min="5 1 0" max="6 2 1" thickness=".05">
        (1) Поставщик шаблонов: в конфигурации по умолчанию, с нужными шаблонами обработки.

        <Row>
            ![Логический шаблон](../assets/diagrams/logic_pattern_small.png)
            ![Вычислительный шаблон](../assets/diagrams/calculation_pattern_small.png)
            ![Инженерный шаблон](../assets/diagrams/engineering_pattern_small.png)
        </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4.7 2 0" max="5 3 1" thickness=".05">
        (2) Шина хранения №1: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="4.3 2 1" thickness=".05">
        (3) Шина экспорта №1: фильтр на кремний, 2 карты ускорения
        <Row><ItemImage id="silicon" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="4.3 3 1" thickness=".05">
        (4) Шина экспорта №2: фильтр на золотой слиток, 2 карты ускорения
        <Row><ItemImage id="minecraft:gold_ingot" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="4.3 4 1" thickness=".05">
        (5) Шина экспорта №3: фильтр на кристалл истинного кварца, 2 карты ускорения
        <Row><ItemImage id="certus_quartz_crystal" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 6 0" max="4.3 5 1" thickness=".05">
        (6) Шина экспорта №4: фильтр на алмаз, 2 карты ускорения
        <Row><ItemImage id="minecraft:diamond" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 0" max="2 2 1" thickness=".05">
        (7) Шина экспорта №5: фильтр на редстоуновую пыль, 2 карты ускорения
        <Row><ItemImage id="minecraft:redstone" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="3 2 1" thickness=".05">
        (8) Вырезатель №1: в конфигурации по умолчанию. Кремниевый пресс и 4 карты ускорения
        <Row><ItemImage id="silicon_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 3 0" max="3 4 1" thickness=".05">
        (9) Вырезатель №2: в конфигурации по умолчанию. Логический пресс и 4 карты ускорения
        <Row><ItemImage id="logic_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="3 5 1" thickness=".05">
        (10) Вырезатель №3: в конфигурации по умолчанию. Вычислительный пресс и 4 карты ускорения
        <Row><ItemImage id="calculation_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="3 6 1" thickness=".05">
        (11) Вырезатель №4: в конфигурации по умолчанию. Инженерный пресс и 4 карты ускорения
        <Row><ItemImage id="engineering_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 0" max="1 3 1" thickness=".05">
        (12) Вырезатель №5: в конфигурации по умолчанию. 4 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 2 0" max="3 1 1" thickness=".05">
        (13) Шина импорта №1: в конфигурации по умолчанию, 2 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 4 0" max="3 3 1" thickness=".05">
        (14) Шина импорта №2: в конфигурации по умолчанию, 2 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 5 0" max="3 4 1" thickness=".05">
        (15) Шина импорта №3: в конфигурации по умолчанию, 2 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 6 0" max="3 5 1" thickness=".05">
        (16) Шина импорта №4: в конфигурации по умолчанию, 2 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 3 0" max="1 3.3 1" thickness=".05">
        (17) Шина хранения №2: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1.7 0" max="1 2 1" thickness=".05">
        (18) Шина хранения №3: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 0" max="0.7 3 1" thickness=".05">
        (19) Шина импорта №5: в конфигурации по умолчанию, 2 карты ускорения
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="5 0.7 0" max="6 1 1" thickness=".05">
        (20) Шина хранения №4: в конфигурации по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.3 2.7 0.3" max="3.7 3 0.7" thickness=".05">
        Кварцевое волокно питает все 3 вырезателя, потому что вырезатели работают как кабели и передают энергию дальше
  </BoxAnnotation>

<DiamondAnnotation pos="7 1.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="185" pitch="5" />
</GameScene>

## Конфигурации

* <ItemLink id="pattern_provider" /> (1) стоит в конфигурации по умолчанию, в нём лежат нужные <ItemLink id="processing_pattern" />.

  ![Логический шаблон](../assets/diagrams/logic_pattern.png)
  ![Вычислительный шаблон](../assets/diagrams/calculation_pattern.png)
  ![Инженерный шаблон](../assets/diagrams/engineering_pattern.png)

* <ItemLink id="storage_bus" /> (2, 17, 18, 20) стоят в конфигурации по умолчанию.
* <ItemLink id="export_bus" /> (3-7) отфильтрованы на нужный ингредиент. В каждой по 2 <ItemLink id="speed_card" />.
    <Row>
      <ItemImage id="silicon" scale="2" />
      <ItemImage id="minecraft:gold_ingot" scale="2" />
      <ItemImage id="certus_quartz_crystal" scale="2" />
      <ItemImage id="minecraft:diamond" scale="2" />
      <ItemImage id="minecraft:redstone" scale="2" />
    </Row>
* <ItemLink id="import_bus" /> (13-16, 19) стоят в конфигурации по умолчанию. В каждой по 2 <ItemLink id="speed_card" />.
* <ItemLink id="inscriber" /> стоят в конфигурации по умолчанию. В них лежат нужные [прессы](../items-blocks-machines/presses.md)
   и по 4 <ItemLink id="speed_card" />.
   <Row>
     <ItemImage id="silicon_press" scale="2" />
     <ItemImage id="logic_processor_press" scale="2" />
     <ItemImage id="calculation_processor_press" scale="2" />
     <ItemImage id="engineering_processor_press" scale="2" />
   </Row>

## Как это работает

1. <ItemLink id="pattern_provider" /> отправляет ингредиенты в бочку.
2. Первая [трубная подсеть](pipe-subnet.md) (оранжевая) достаёт из бочки кремний, редстоуновую пыль и ингредиент нужного процессора
   (золотой слиток, кристалл истинного кварца или алмаз) и кладёт их в соответствующий <ItemLink id="inscriber" />.
3. Первые четыре <ItemLink id="inscriber" /> делают <ItemLink id="printed_silicon" /> и <ItemLink id="printed_logic_processor" />,
   <ItemLink id="printed_calculation_processor" /> или <ItemLink id="printed_engineering_processor" />.
4. Вторая и третья [трубные подсети](pipe-subnet.md) (зелёные) забирают печатные схемы из первых четырёх <ItemLink id="inscriber" />
    и кладут их в пятый, сборочный <ItemLink id="inscriber" />.
5. Пятый <ItemLink id="inscriber" /> собирает [процессор](../items-blocks-machines/processors.md).
6. Четвёртая [трубная подсеть](pipe-subnet.md) (фиолетовая) кладёт процессор в поставщика шаблонов, возвращая его в основную сеть.
