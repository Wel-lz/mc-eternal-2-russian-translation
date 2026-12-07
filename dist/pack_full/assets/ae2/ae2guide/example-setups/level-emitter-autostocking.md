---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автозапас через излучатель уровня
  icon: level_emitter
---

# Автозапас через излучатель уровня

Можно спросить: «Как поддерживать определённое количество предмета в запасе, создавая новые по мере необходимости?»

Одно из решений — использовать <ItemLink id="export_bus" />, <ItemLink id="level_emitter" /> и <ItemLink id="crafting_card" />, чтобы автоматически запрашивать новые предметы
у [автосоздания](../ae2-mechanics/autocrafting.md) твоей сети. Эта схема нужна для поддержания большого количества одного предмета.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/level_emitter_autostocking.snbt" />

  <BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (1) Шина экспорта: фильтр на нужный предмет. Есть редстоуновая карта и карта изготовления. Режим редстоуна установлен на
        «Активна при сигнале», поведение изготовления установлено на «Не использовать запасённые предметы».
        <Row><ItemImage id="redstone_card" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0.7 1 0" max="1 2 1">
        (2) Излучатель уровня: настроен на нужный предмет и количество, установлен на «Подавать сигнал, когда уровень ниже предела».
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (3) Интерфейс: в настройках по умолчанию.
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="export_bus" /> (1) отфильтрована на нужный предмет. В ней есть <ItemLink id="redstone_card" /> и <ItemLink id="crafting_card" />.
  «Режим редстоуна» установлен на «Активна при сигнале», «Поведение изготовления» установлено на «Не использовать запасённые предметы».
* <ItemLink id="level_emitter" /> (2) настроен на нужный предмет и количество и установлен на «Подавать сигнал, когда уровень ниже предела».
* <ItemLink id="interface" /> (3) находится в настройках по умолчанию.

## Как это работает

1. Если количество нужного предмета в [сетевом хранилище](../ae2-mechanics/import-export-storage.md) меньше количества, указанного в
   <ItemLink id="level_emitter" />, он выдаёт сигнал редстоуна.
2. Получив сигнал редстоуна (и благодаря <ItemLink id="crafting_card" /> и настройке «не использовать запасённые предметы»),
   <ItemLink id="export_bus" /> запросит у [автосоздания](../ae2-mechanics/autocrafting.md) сети создать
   ещё нужного предмета, а затем экспортирует его.
3. Когда в <ItemLink id="interface" /> отправляют предмет (а он не настроен хранить что-либо во внутреннем инвентаре), он отправит этот предмет в сетевое хранилище.
