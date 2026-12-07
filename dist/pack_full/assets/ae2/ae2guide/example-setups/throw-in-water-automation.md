---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автоматизация бросания в воду
  icon: fluix_crystal
---

# Автоматизация рецептов с бросанием в воду

Обрати внимание: поскольку здесь используется <ItemLink id="pattern_provider" />, установка рассчитана на встраивание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md).

Некоторые рецепты требуют бросать предметы в воду (хотя похожую схему можно использовать и для бросания предметов в других местах).
Это можно автоматизировать с помощью <ItemLink id="formation_plane" />, <ItemLink id="annihilation_plane" /> и немного вспомогательной
инфраструктуры (по сути, это 2 изменённые [трубные подсети](pipe-subnet.md)).

Эту установку нужно использовать вместе с [автоматизацией зарядника](charger-automation.md), которая поставляет <ItemLink id="charged_certus_quartz_crystal" />.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/throw_in_water.snbt" />

<BoxAnnotation color="#dddddd" min="2 0 1" max="3 1 2">
        (1) Поставщик шаблонов: в конфигурации по умолчанию, с нужными шаблонами обработки.

        ![Шаблон флюиса](../assets/diagrams/fluix_pattern_small.png) ![Шаблон потресканного цветущего блока](../assets/diagrams/flawed_budding_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1.7 0 1" max="2 1 2">
        (2) Интерфейс: в конфигурации по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 .7 1" max="2 1 2">
        (3) Плоскость формирования: настроена на выбрасывание входных предметов.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 2 1" max="2 2.3 2">
        (4) Плоскость уничтожения: интерфейса настройки нет.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 1 1" max="3 1.3 2">
        (5) Шина хранения: фильтр на результаты шаблонов
        <Row><ItemImage id="fluix_crystal" scale="2" /><BlockImage id="flawless_budding_quartz" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="3.9 0.5 1.5" color="#00ff00">
        К основной сети и автоматизации зарядника
        <GameScene zoom="3" background="transparent">
          <ImportStructure src="../assets/assemblies/charger_automation.snbt" />
          <IsometricCamera yaw="195" pitch="30" />
        </GameScene>
    </DiamondAnnotation>

  <IsometricCamera yaw="180" pitch="0" />
</GameScene>

## Конфигурации и шаблоны

* <ItemLink id="pattern_provider" /> (1) стоит в конфигурации по умолчанию, в нём лежат нужные <ItemLink id="processing_pattern" />
  * Для <ItemLink id="fluix_crystal" /> подойдёт стандартный рецепт из JEI/REI:

    ![Шаблон флюиса](../assets/diagrams/fluix_pattern.png)

  * Для <ItemLink id="flawed_budding_quartz" /> лучше всего делать его напрямую из <ItemLink id="quartz_block" />,
    так вы избежите проблемы, когда вход одного рецепта является выходом другого и шина хранения не может отфильтровать предметы:

    ![Шаблон потресканного цветущего блока](../assets/diagrams/flawed_budding_pattern.png)

* <ItemLink id="interface" /> (2) стоит в конфигурации по умолчанию.
* <ItemLink id="formation_plane" /> (3) настроена на выбрасывание входных предметов.
* У <ItemLink id="annihilation_plane" /> (4) нет интерфейса, настроить её нельзя.
* <ItemLink id="storage_bus" /> (5) отфильтрована на результаты шаблонов.

## Как это работает

1.  <ItemLink id="pattern_provider" /> отправляет ингредиенты в <ItemLink id="interface" /> рядом с собой, в зелёной подсети.
2.  Интерфейс (по умолчанию он настроен ничего не хранить) пытается отправить своё содержимое в [хранилище сети](../ae2-mechanics/import-export-storage.md).
3.  Единственное хранилище в зелёной подсети — это <ItemLink id="formation_plane" />, которая выбрасывает полученные предметы в воду.
4.  <ItemLink id="annihilation_plane" /> в оранжевой подсети пытается подобрать только что выброшенные предметы, но не может, потому что
    <ItemLink id="storage_bus" /> на поставщике шаблонов (единственное хранилище в оранжевой подсети) отфильтрована так, что принимает только результаты возможных крафтов.
5.  Предметы преобразуются прямо в мире.
6.  Теперь плоскость уничтожения может подобрать предметы перед собой, потому что шине хранения разрешено их хранить.
7.  Шина хранения кладёт полученные предметы в поставщик шаблонов, возвращая их в сеть.
