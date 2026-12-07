---
navigation:
  title: "Дополнение: AE2 Insert Export Card"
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

Insert Card и Export Card позволяют вставлять предметы из твоего инвентаря в систему и выводить их в инвентарь.

## Insert Card

<ItemImage id="ae2insertexportcard:insert_card" scale="2" />

Insert Card берёт предметы из определённых слотов твоего инвентаря и сбрасывает их в твою ME-систему.

![Insert Card](diagrams/insert_card.png)

Нажатие на слоты ставит галочку. Любой предмет в слоте с галочкой будет импортирован в твою ME-систему. Перетащи предметы из инвентаря наверх, чтобы изменить фильтр.

### Улучшения

Insert Card поддерживает следующие [улучшения](items-blocks-machines/upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> — фильтрация по уровню повреждения и/или игнорирование NBT предмета
*   <ItemLink id="inverter_card" /> — переключает фильтр с белого списка на чёрный

### Рецепт

<RecipeFor id="ae2insertexportcard:insert_card" />

## Export Card

<ItemImage id="ae2insertexportcard:export_card" scale="2" />

Export Card работает точно так же, но забирает предметы из твоей ME-системы в твой инвентарь.

![Export Card](diagrams/export_card.png)

Чтобы указать, какие предметы нужны, перетащи предмет из инвентаря в один из слотов наверху и нажми на слот в своём инвентаре, чтобы задать нужное число. ПКМ сбрасывает обратно на X.

### Улучшения

Export Card поддерживает следующие [улучшения](items-blocks-machines/upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> — фильтрация по уровню повреждения и/или игнорирование NBT предмета
*   <ItemLink id="speed_card" /> — повышает скорость передачи с 1 предмета до целого стака
*   <ItemLink id="crafting_card" /> — автоматически запрашивает и создаёт предметы, которых сейчас нет в наличии

### Рецепт

<RecipeFor id="ae2insertexportcard:export_card" />
