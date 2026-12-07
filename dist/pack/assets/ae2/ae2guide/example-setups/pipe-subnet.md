---
navigation:
  parent: example-setups/example-setups-index.md
  title: Подсеть-«труба» для предметов и жидкостей
  icon: storage_bus
---

# Подсеть-«труба» для предметов и жидкостей

Простой способ имитировать предметную и/или жидкостную трубу с помощью [устройств](../ae2-mechanics/devices.md) AE2, пригодный, ну, для всего, для чего ты использовал бы предметную или жидкостную трубу.
В том числе для возврата результата создания в <ItemLink id="pattern_provider" />.

Есть два основных способа этого добиться:

## Import Bus -> Storage Bus

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) Import Bus: можно настроить фильтр.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) Storage Bus: можно настроить фильтр. Этот (и другие Storage Bus, которые должны быть пунктом назначения)
        должен быть единственным хранилищем в сети.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#00ff00">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#00ff00">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<ItemLink id="import_bus" /> (1) на исходном инвентаре импортирует предметы или жидкость и пытается сохранить их в [сетевом хранилище](../ae2-mechanics/import-export-storage.md).
Поскольку единственное хранилище в сети — это <ItemLink id="storage_bus" /> (2) (потому это и подсеть, а не часть твоей основной сети), предметы или жидкость
помещаются в инвентарь назначения, то есть передаются. Энергия подаётся через <ItemLink id="quartz_fiber" />.
И у Import Bus, и у Storage Bus можно настроить фильтр, но если фильтров нет, схема будет передавать всё, до чего может дотянуться.
Эта схема также работает с несколькими Import Bus и несколькими Storage Bus.

## Storage Bus -> Export Bus

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) Storage Bus: можно настроить фильтр. Этот (и другие Storage Bus, которые должны быть источником)
        должен быть единственным хранилищем в сети.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) Export Bus: фильтр обязателен.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#00ff00">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#00ff00">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<ItemLink id="export_bus" /> на инвентаре назначения пытается забрать предметы из своего фильтра из [сетевого хранилища](../ae2-mechanics/import-export-storage.md).
Поскольку единственное хранилище в сети — это <ItemLink id="storage_bus" /> (потому это и подсеть, а не часть твоей основной сети), предметы или жидкость
забираются из исходного инвентаря, то есть передаются. Энергия подаётся через <ItemLink id="quartz_fiber" />.
Так как Export Bus без фильтра не работает, эта схема действует, только если настроить фильтр Export Bus.
Эта схема также работает с несколькими Storage Bus и несколькими Export Bus.

## Схема, которая не работает (Import Bus -> Export Bus)

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_export_pipe.snbt" />

<BoxAnnotation color="#dd3333" min="3.7 0 0" max="4 1 1">
        Import Bus: в сети нет хранилища, так что ему некуда импортировать.
  </BoxAnnotation>

<BoxAnnotation color="#dd3333" min="1 0 0" max="1.3 1 1">
        (2) Export Bus: в сети нет хранилища, так что ему нечего экспортировать.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#ff0000">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#ff0000">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Схема из одних только Import Bus и Export Bus не работает. Import Bus будет пытаться забрать предметы или жидкость из исходного инвентаря
и сохранить их в сетевом хранилище. Export Bus будет пытаться забрать предметы или жидкость из сетевого хранилища и положить их
в инвентарь назначения. Но поскольку в этой сети **нет хранилища**, Import Bus не может импортировать,
а Export Bus не может экспортировать, так что ничего не происходит.

## Ввод и вывод через 1 грань

Допустим, есть механизм, который принимает ввод и отдаёт вывод через 1 грань (например, <ItemLink id="charger" />).
Тогда можно и подавать ингредиенты, и забирать результат, объединив два способа подсети-«трубы»:

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="4 1 1" max="5 1.3 2">
        (1) Import Bus: можно настроить фильтр.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 1 1" max="3 1.3 2">
        (2) Storage Bus: можно настроить фильтр. Этот (и другие Storage Bus, через которые ты хочешь подавать и забирать предметы)
        должен быть единственным хранилищем в сети.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0 1" max="3 1 2">
        (3) То, куда ты хочешь подавать и откуда забирать: в данном случае Charger.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 1" max="1 1.3 2">
        (4) Export Bus: фильтр обязателен.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 1.5" color="#00ff00">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 1.5" color="#00ff00">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Interface

Оказывается, кроме Import Bus и Export Bus есть и другие [устройства](../ae2-mechanics/devices.md), которые отправляют предметы в
[сетевое хранилище](../ae2-mechanics/import-export-storage.md) и забирают их из него!
Здесь важен <ItemLink id="interface" />. Если в него вставить предмет, который он не настроен держать в запасе, Interface
отправит его в сетевое хранилище, чем можно воспользоваться так же, как в трубе Import Bus -> Storage Bus. Если настроить Interface на
запас какого-то предмета, он будет забирать его из сетевого хранилища, как в трубе Storage Bus -> Export Bus. Interface можно настроить так, чтобы он
держал в запасе одни предметы и не держал другие, что позволяет удалённо подавать и забирать предметы через Storage Bus, если тебе вдруг это зачем-то понадобится.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/interface_pipes.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        Interface
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        Storage Bus
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.7 0 2" max="4 1 3">
        Storage Bus
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 2" max="1 1.3 3">
        Storage Bus
  </BoxAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Один ко многим, многие к одному (и многие ко многим)

Конечно, необязательно использовать только один <ItemLink id="import_bus" />, <ItemLink id="export_bus" /> или <ItemLink id="storage_bus" />.

<GameScene zoom="3" background="transparent">
<ImportStructure src="../assets/assemblies/many_to_many_pipe.snbt" />

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

## Подача в несколько мест

Из всего этого можно вывести способ отправлять ингредиенты с одной грани <ItemLink id="pattern_provider" /> во множество разных
мест, например в массив механизмов или на несколько разных граней одного механизма.

Нам не нужна труба Import -> Storage или Storage -> Export, потому что <ItemLink id="pattern_provider" /> на самом деле никогда
не содержит ингредиентов. Вместо этого провайдеры *отправляют* ингредиенты в соседние инвентари, так что нужен какой-нибудь 
соседний инвентарь, который тоже умеет импортировать предметы.

Это похоже на... <ItemLink id="interface" />!
Убедись, что провайдер находится в направленном режиме или режиме плоской подчасти и/или Interface находится в режиме плоской подчасти, чтобы они не образовывали сетевое
соединение.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        Interface (должен быть плоским, а не размером с блок)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        Storage Bus
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        Места, куда ты хочешь подавать по шаблону (несколько механизмов или несколько граней одного механизма)
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>
