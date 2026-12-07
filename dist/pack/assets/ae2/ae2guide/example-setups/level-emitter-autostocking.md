---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автозапас через Level Emitter
  icon: level_emitter
---

# Автозапас через Level Emitter

Можно спросить: «Как поддерживать определённое количество предмета в запасе, создавая новые по мере необходимости?»

Одно из решений — использовать <ItemLink id="export_bus" />, <ItemLink id="level_emitter" /> и <ItemLink id="crafting_card" />, чтобы автоматически запрашивать новые предметы
у [автосоздания](../ae2-mechanics/autocrafting.md) твоей сети. Эта схема нужна для поддержания большого количества одного предмета.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/level_emitter_autostocking.snbt" />

  <BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (1) Export Bus: фильтр на нужный предмет. Есть Redstone Card и Crafting Card. Режим редстоуна установлен на
        «Active with signal», Crafting behavior установлен на «Do not use stocked items».
        <Row><ItemImage id="redstone_card" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0.7 1 0" max="1 2 1">
        (2) Level Emitter: настроен на нужный предмет и количество, установлен на «Emit when levels are below limit».
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (3) Interface: в настройках по умолчанию.
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="export_bus" /> (1) отфильтрован на нужный предмет. В нём есть <ItemLink id="redstone_card" /> и <ItemLink id="crafting_card" />.
  «Redstone Mode» установлен на «Active with signal», «Crafting Behavior» установлен на «Do not use stocked items».
* <ItemLink id="level_emitter" /> (2) настроен на нужный предмет и количество и установлен на «Emit when levels are below limit».
* <ItemLink id="interface" /> (3) находится в настройках по умолчанию.

## Как это работает

1. Если количество нужного предмета в [сетевом хранилище](../ae2-mechanics/import-export-storage.md) меньше количества, указанного в
   <ItemLink id="level_emitter" />, он выдаёт сигнал редстоуна.
2. Получив сигнал редстоуна (и благодаря <ItemLink id="crafting_card" /> и настройке «не использовать запасённые предметы»),
   <ItemLink id="export_bus" /> запросит у [автосоздания](../ae2-mechanics/autocrafting.md) сети создать
   ещё нужного предмета, а затем экспортирует его.
3. Когда в <ItemLink id="interface" /> отправляют предмет (а он не настроен хранить что-либо во внутреннем инвентаре), он отправит этот предмет в сетевое хранилище.
