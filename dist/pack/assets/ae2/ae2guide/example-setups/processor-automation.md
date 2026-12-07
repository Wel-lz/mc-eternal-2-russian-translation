---
navigation:
  parent: example-setups/example-setups-index.md
  title: Processor Automation
  icon: inscriber
---

# Автоматизация производства процессоров

Автоматизировать [процессоры](../items-blocks-machines/processors.md) можно по-разному, и вот один из способов.

Эта общая схема подойдёт для любых предметных труб, кондуитов, каналов и прочего, как бы их ни называл мод, лишь бы
их можно было фильтровать.

![The Process FLow Diagram](../assets/diagrams/processor_flow_diagram.png)

Ниже подробно описано, как собрать это только на AE2 с помощью [«трубных» подсетей](pipe-subnet.md).

Обрати внимание: поскольку здесь используется <ItemLink id="pattern_provider" />, установка рассчитана на встраивание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md).
Если нужно автоматизировать процессоры отдельно, замени Pattern Provider ещё одной бочкой и клади ингредиенты прямо в верхнюю бочку.

Кстати, схема обратно совместима
с прежними версиями AE2: даже если у <ItemLink id="inscriber" /> есть стороны, трубные подсети всё равно вставляют предметы в нужные грани
и извлекают их оттуда.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/processor_automation.snbt" />

  <BoxAnnotation color="#dddddd" min="5 1 0" max="6 2 1" thickness=".05">
        (1) Pattern Provider: в конфигурации по умолчанию, с нужными шаблонами обработки.

        <Row>
            ![Logic Pattern](../assets/diagrams/logic_pattern_small.png)
            ![Calculation Pattern](../assets/diagrams/calculation_pattern_small.png)
            ![Engineering Pattern](../assets/diagrams/engineering_pattern_small.png)
        </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4.7 2 0" max="5 3 1" thickness=".05">
        (2) Storage Bus №1: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="4.3 2 1" thickness=".05">
        (3) Export Bus №1: фильтр на Silicon, 2 Acceleration Card
        <Row><ItemImage id="silicon" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="4.3 3 1" thickness=".05">
        (4) Export Bus №2: фильтр на Gold Ingot, 2 Acceleration Card
        <Row><ItemImage id="minecraft:gold_ingot" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="4.3 4 1" thickness=".05">
        (5) Export Bus №3: фильтр на Certus Quartz Crystal, 2 Acceleration Card
        <Row><ItemImage id="certus_quartz_crystal" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 6 0" max="4.3 5 1" thickness=".05">
        (6) Export Bus №4: фильтр на Diamond, 2 Acceleration Card
        <Row><ItemImage id="minecraft:diamond" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 0" max="2 2 1" thickness=".05">
        (7) Export Bus №5: фильтр на Redstone Dust, 2 Acceleration Card
        <Row><ItemImage id="minecraft:redstone" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 1 0" max="3 2 1" thickness=".05">
        (8) Inscriber №1: в конфигурации по умолчанию. Silicon Press и 4 Acceleration Card
        <Row><ItemImage id="silicon_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 3 0" max="3 4 1" thickness=".05">
        (9) Inscriber №2: в конфигурации по умолчанию. Logic Press и 4 Acceleration Card
        <Row><ItemImage id="logic_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 4 0" max="3 5 1" thickness=".05">
        (10) Inscriber №3: в конфигурации по умолчанию. Calculation Press и 4 Acceleration Card
        <Row><ItemImage id="calculation_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="4 5 0" max="3 6 1" thickness=".05">
        (11) Inscriber №4: в конфигурации по умолчанию. Engineering Press и 4 Acceleration Card
        <Row><ItemImage id="engineering_processor_press" scale="2" /> <ItemImage id="speed_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 0" max="1 3 1" thickness=".05">
        (12) Inscriber №5: в конфигурации по умолчанию. 4 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 2 0" max="3 1 1" thickness=".05">
        (13) Import Bus №1: в конфигурации по умолчанию, 2 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 4 0" max="3 3 1" thickness=".05">
        (14) Import Bus №2: в конфигурации по умолчанию, 2 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 5 0" max="3 4 1" thickness=".05">
        (15) Import Bus №3: в конфигурации по умолчанию, 2 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 6 0" max="3 5 1" thickness=".05">
        (16) Import Bus №4: в конфигурации по умолчанию, 2 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 3 0" max="1 3.3 1" thickness=".05">
        (17) Storage Bus №2: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 1.7 0" max="1 2 1" thickness=".05">
        (18) Storage Bus №3: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 0" max="0.7 3 1" thickness=".05">
        (19) Import Bus №5: в конфигурации по умолчанию, 2 Acceleration Card
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="5 0.7 0" max="6 1 1" thickness=".05">
        (20) Storage Bus №4: в конфигурации по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.3 2.7 0.3" max="3.7 3 0.7" thickness=".05">
        Quartz Fiber питает все 3 Inscriber, потому что Inscriber работают как кабели и передают энергию дальше
  </BoxAnnotation>

<DiamondAnnotation pos="7 1.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="185" pitch="5" />
</GameScene>

## Конфигурации

* <ItemLink id="pattern_provider" /> (1) стоит в конфигурации по умолчанию, в нём лежат нужные <ItemLink id="processing_pattern" />.

  ![Logic Pattern](../assets/diagrams/logic_pattern.png)
  ![Calculation Pattern](../assets/diagrams/calculation_pattern.png)
  ![Engineering Pattern](../assets/diagrams/engineering_pattern.png)

* <ItemLink id="storage_bus" /> (2, 17, 18, 20) стоят в конфигурации по умолчанию.
* <ItemLink id="export_bus" /> (3-7) отфильтрованы на нужный ингредиент. В каждом по 2 <ItemLink id="speed_card" />.
    <Row>
      <ItemImage id="silicon" scale="2" />
      <ItemImage id="minecraft:gold_ingot" scale="2" />
      <ItemImage id="certus_quartz_crystal" scale="2" />
      <ItemImage id="minecraft:diamond" scale="2" />
      <ItemImage id="minecraft:redstone" scale="2" />
    </Row>
* <ItemLink id="import_bus" /> (13-16, 19) стоят в конфигурации по умолчанию. В каждом по 2 <ItemLink id="speed_card" />.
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
2. Первая [трубная подсеть](pipe-subnet.md) (оранжевая) достаёт из бочки silicon, redstone dust и ингредиент нужного процессора
   (Gold Ingot, Certus Quartz Crystal или Diamond) и кладёт их в соответствующий <ItemLink id="inscriber" />.
3. Первые четыре <ItemLink id="inscriber" /> делают <ItemLink id="printed_silicon" /> и <ItemLink id="printed_logic_processor" />,
   <ItemLink id="printed_calculation_processor" /> или <ItemLink id="printed_engineering_processor" />.
4. Вторая и третья [трубные подсети](pipe-subnet.md) (зелёные) забирают печатные схемы из первых четырёх <ItemLink id="inscriber" />
    и кладут их в пятый, сборочный <ItemLink id="inscriber" />.
5. Пятый <ItemLink id="inscriber" /> собирает [процессор](../items-blocks-machines/processors.md).
6. Четвёртая [трубная подсеть](pipe-subnet.md) (фиолетовая) кладёт процессор в Pattern Provider, возвращая его в основную сеть.
