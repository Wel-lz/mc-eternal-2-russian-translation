---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Processors
  icon: logic_processor
  position: 010
categories:
- misc ingredients blocks
item_ids:
- ae2:logic_processor
- ae2:calculation_processor
- ae2:engineering_processor
- ae2:printed_silicon
- ae2:printed_logic_processor
- ae2:printed_calculation_processor
- ae2:printed_engineering_processor
- ae2:silicon
---

# Processors

<Row>
  <ItemImage id="logic_processor" scale="4" />

  <ItemImage id="calculation_processor" scale="4" />

  <ItemImage id="engineering_processor" scale="4" />
</Row>

Процессоры — один из главных ингредиентов [устройств](../ae2-mechanics/devices.md) и механизмов AE2. Они же — одна из твоих первых
больших задач по автоматизации. Существует три типа процессоров, их делают соответственно из золота, <ItemLink id="certus_quartz_crystal" />
и алмаза. Их создают с помощью [прессов](presses.md) в <ItemLink id="inscriber" /> в несколько этапов
(обычно это достигается серией Inscriber и фильтруемых труб).

## Этапы производства

<Column gap="5">
  1.  Собери/создай нужные ингредиенты: кремний (Silicon), редстоун, золото, <ItemLink id="certus_quartz_crystal" />, алмаз.

  <RecipeFor id="silicon" />

  <br />

  2.  Отпечатай необходимые заготовки схем

  <Row>
    <RecipeFor id="printed_silicon" />

    <RecipeFor id="printed_logic_processor" />
  </Row>

  <Row>
    <RecipeFor id="printed_calculation_processor" />

    <RecipeFor id="printed_engineering_processor" />
  </Row>

  <br />

  3.  Финальная сборка

  <Row>
    <RecipeFor id="logic_processor" />

    <RecipeFor id="calculation_processor" />
  </Row>

  <RecipeFor id="engineering_processor" />
</Column>
