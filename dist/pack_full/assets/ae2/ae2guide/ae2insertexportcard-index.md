---
navigation:
  title: "Add-on: AE2 Insert Export Card"
  icon: ae2insertexportcard:export_card
  position: 150
categories:
  - tools
item_ids:
- ae2insertexportcard:export_card
- ae2insertexportcard:insert_card
---

# AE2 Insert Export Card

<Row>
  <ItemImage id="ae2insertexportcard:export_card" scale="2" />

  <ItemImage id="ae2insertexportcard:insert_card" scale="2" />
</Row>

Карта вставки и карта экспорта позволяют вставлять предметы из твоего инвентаря в систему и выводить их в инвентарь.

## Карта вставки

<ItemImage id="ae2insertexportcard:insert_card" scale="2" />

Карта вставки берёт предметы из определённых слотов твоего инвентаря и сбрасывает их в твою МЭ-систему.

![Карта вставки](diagrams/insert_card.png)

Нажатие на слоты ставит галочку. Любой предмет в слоте с галочкой будет импортирован в твою МЭ-систему. Перетащи предметы из инвентаря наверх, чтобы изменить фильтр.

### Улучшения

Карта вставки поддерживает следующие [улучшения](items-blocks-machines/upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> — фильтрация по уровню повреждения и/или игнорирование NBT предмета
*   <ItemLink id="inverter_card" /> — переключает фильтр с белого списка на чёрный

### Рецепт

<RecipeFor id="ae2insertexportcard:insert_card" />

## Карта экспорта

<ItemImage id="ae2insertexportcard:export_card" scale="2" />

Карта экспорта работает точно так же, но забирает предметы из твоей МЭ-системы в твой инвентарь.

![Карта экспорта](diagrams/export_card.png)

Чтобы указать, какие предметы нужны, перетащи предмет из инвентаря в один из слотов наверху и нажми на слот в своём инвентаре, чтобы задать нужное число. ПКМ сбрасывает обратно на X.

### Улучшения

Карта экспорта поддерживает следующие [улучшения](items-blocks-machines/upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> — фильтрация по уровню повреждения и/или игнорирование NBT предмета
*   <ItemLink id="speed_card" /> — повышает скорость передачи с 1 предмета до целого стака
*   <ItemLink id="crafting_card" /> — автоматически запрашивает и создаёт предметы, которых сейчас нет в наличии

### Рецепт

<RecipeFor id="ae2insertexportcard:export_card" />
