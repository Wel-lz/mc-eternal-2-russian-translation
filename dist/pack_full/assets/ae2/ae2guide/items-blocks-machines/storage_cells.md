---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Ячейки хранения
  icon: item_storage_cell_1k
  position: 410
categories:
- tools
item_ids:
- ae2:item_cell_housing
- ae2:fluid_cell_housing
- ae2:cell_component_1k
- ae2:cell_component_4k
- ae2:cell_component_16k
- ae2:cell_component_64k
- ae2:cell_component_256k
- ae2:item_storage_cell_1k
- ae2:item_storage_cell_4k
- ae2:item_storage_cell_16k
- ae2:item_storage_cell_64k
- ae2:item_storage_cell_256k
- ae2:fluid_storage_cell_1k
- ae2:fluid_storage_cell_4k
- ae2:fluid_storage_cell_16k
- ae2:fluid_storage_cell_64k
- ae2:fluid_storage_cell_256k
---

# Ячейки хранения

<Column>
  <Row>
    <ItemImage id="item_storage_cell_1k" scale="4" />

    <ItemImage id="item_storage_cell_4k" scale="4" />

    <ItemImage id="item_storage_cell_16k" scale="4" />

    <ItemImage id="item_storage_cell_64k" scale="4" />

    <ItemImage id="item_storage_cell_256k" scale="4" />
  </Row>

  <Row>
    <ItemImage id="fluid_storage_cell_1k" scale="4" />

    <ItemImage id="fluid_storage_cell_4k" scale="4" />

    <ItemImage id="fluid_storage_cell_16k" scale="4" />

    <ItemImage id="fluid_storage_cell_64k" scale="4" />

    <ItemImage id="fluid_storage_cell_256k" scale="4" />
  </Row>
</Column>

Ячейки хранения — один из основных способов хранения в Applied Energistics. Они вставляются в <ItemLink id="drive" />
или <ItemLink id="chest" />.

Объяснение их ёмкости в байтах и типах смотри в статье [Байты и типы](../ae2-mechanics/bytes-and-types.md).

Компоненты хранения можно извлечь из корпуса, если ячейка пуста: нажми Shift + ПКМ с ячейкой в руке.

## Ёмкость хранения при разном количестве типов

[Первоначальная стоимость типов](../ae2-mechanics/bytes-and-types.md) такова, что ячейка с 1 типом вмещает вдвое больше, чем ячейка, в которой используются все 63 типа.

| Ячейка                                   | Общая ёмкость ячейки при 1 используемом типе | Общая ёмкость ячейки при 63 используемых типах |
| ---------------------------------------- | ----------------------------------------: | ------------------------------------------: |
| <ItemLink id="item_storage_cell_1k" />   |                                     8,128 |                                       4,160 |
| <ItemLink id="item_storage_cell_4k" />   |                                    32,512 |                                      16,640 |
| <ItemLink id="item_storage_cell_16k" />  |                                   130,048 |                                      66,560 |
| <ItemLink id="item_storage_cell_64k" />  |                                   520,192 |                                     266,240 |
| <ItemLink id="item_storage_cell_256k" /> |                                 2,080,768 |                                   1,064,960 |


## Разбиение

Ячейки можно настроить на приём только определённых предметов, подобно фильтрам <ItemLink id="storage_bus" />. Это
делается в <ItemLink id="cell_workbench" />.

Предметы можно перетаскивать в слоты из JEI/REI, даже если у тебя нет ни одного такого предмета.

## Улучшения

Ячейки хранения поддерживают следующие [улучшения](upgrade_cards.md), вставляемые через <ItemLink id="cell_workbench" />:

*   <ItemLink id="fuzzy_card" /> (недоступна для жидкостных ячеек) позволяет разбивать ячейку по уровню повреждения и/или игнорировать NBT предмета
*   <ItemLink id="inverter_card" /> переключает фильтр с белого списка на чёрный
*   <ItemLink id="equal_distribution_card" /> выделяет каждому типу одинаковый объём байтов ячейки, чтобы один тип не мог заполнить всю ячейку
*   <ItemLink id="void_card" /> уничтожает вставляемые предметы, если ячейка заполнена (или выделенное место данного типа
    при наличии карты равномерного распределения); полезно, чтобы фермы не забивались. Будь осторожен с настройкой разбиения!
*   Портативные ячейки принимают <ItemLink id="energy_card" />, чтобы увеличить ёмкость своей батареи

## Окраска

Портативные ячейки для предметов и жидкостей можно красить, как кожаную броню, создавая их вместе с красителями.

# Корпуса

Ячейки можно создать из компонента хранения и корпуса либо по рецепту корпуса вокруг компонента хранения:

<Row>
  <Recipe id="network/cells/item_storage_cell_1k" />

  <Recipe id="network/cells/item_storage_cell_1k_storage" />
</Row>

Сами по себе корпуса создаются так:

<Row>
  <RecipeFor id="item_cell_housing" />

  <RecipeFor id="fluid_cell_housing" />
</Row>

# Компоненты хранения

Компоненты хранения — ядро всех ячеек AE2, они определяют ёмкость ячеек. Каждый уровень увеличивает ёмкость
в 4 раза и стоит 3 компонента предыдущего уровня.

<Column>
  <Row>
    <RecipeFor id="cell_component_1k" />

    <RecipeFor id="cell_component_4k" />

    <RecipeFor id="cell_component_16k" />
  </Row>

  <Row>
    <RecipeFor id="cell_component_64k" />

    <RecipeFor id="cell_component_256k" />
  </Row>
</Column>

# Ячейки хранения предметов

Ячейки хранения предметов вмещают до 63 различных типов предметов и доступны во всех стандартных ёмкостях.

<Column>
  <Row>
    <Recipe id="network/cells/item_storage_cell_1k_storage" />

    <Recipe id="network/cells/item_storage_cell_4k_storage" />

    <Recipe id="network/cells/item_storage_cell_16k_storage" />
  </Row>

  <Row>
    <Recipe id="network/cells/item_storage_cell_64k_storage" />

    <Recipe id="network/cells/item_storage_cell_256k_storage" />
  </Row>
</Column>

## Портативное хранилище предметов

Они работают как крошечный <ItemLink id="chest" /> в твоём кармане или как своего рода рюкзак. Их можно заряжать в <ItemLink id="charger" />

В отличие от стандартных ячеек хранения, у них с ростом ёмкости в байтах количество типов *уменьшается*, а общая
ёмкость в байтах вдвое меньше.

Помимо карт улучшений, доступных всем ячейкам, они также принимают <ItemLink id="energy_card" />, чтобы улучшить внутренние батареи.

<Column>
  <Row>
    <RecipeFor id="portable_item_cell_1k" />

    <RecipeFor id="portable_item_cell_4k" />

    <RecipeFor id="portable_item_cell_16k" />
  </Row>

  <Row>
    <RecipeFor id="portable_item_cell_64k" />

    <RecipeFor id="portable_item_cell_256k" />
  </Row>
</Column>

# Ячейки хранения жидкостей

Ячейки хранения жидкостей вмещают до 5 различных типов жидкостей и доступны во всех стандартных ёмкостях.

<Column>
  <Row>
    <Recipe id="network/cells/fluid_storage_cell_1k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_4k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_16k_storage" />
  </Row>

  <Row>
    <Recipe id="network/cells/fluid_storage_cell_64k_storage" />

    <Recipe id="network/cells/fluid_storage_cell_256k_storage" />
  </Row>
</Column>

## Портативное хранилище жидкостей

Они работают как крошечный <ItemLink id="chest" /> в твоём кармане или как своего рода рюкзак. Их можно заряжать в <ItemLink id="charger" />

В отличие от стандартных ячеек хранения, у них с ростом ёмкости в байтах количество типов *уменьшается*, а общая
ёмкость в байтах вдвое меньше.

Помимо карт улучшений, доступных всем ячейкам, они также принимают <ItemLink id="energy_card" />, чтобы улучшить внутренние батареи.

<Column>
  <Row>
    <RecipeFor id="portable_fluid_cell_1k" />

    <RecipeFor id="portable_fluid_cell_4k" />

    <RecipeFor id="portable_fluid_cell_16k" />
  </Row>

  <Row>
    <RecipeFor id="portable_fluid_cell_64k" />

    <RecipeFor id="portable_fluid_cell_256k" />
  </Row>
</Column>

# Творческие ячейки для предметов и жидкостей

<Row>
  <ItemImage id="creative_item_cell" scale="2" />

  <ItemImage id="creative_fluid_cell" scale="2" />
</Row>

Творческие ячейки для предметов и жидкостей **не дают бесконечного хранилища**. Вместо этого они работают как бесконечные источники и приёмники того
предмета или жидкости, на которые ты их [разбил](cell_workbench.md).
