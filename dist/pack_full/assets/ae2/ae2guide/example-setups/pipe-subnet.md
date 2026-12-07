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

## Шина импорта -> шина хранения

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) Шина импорта: можно настроить фильтр.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) Шина хранения: можно настроить фильтр. Эта шина (и другие шины хранения, которые должны быть пунктом назначения)
        должна быть единственным хранилищем в сети.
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
И у шины импорта, и у шины хранения можно настроить фильтр, но если фильтров нет, схема будет передавать всё, до чего может дотянуться.
Эта схема также работает с несколькими шинами импорта и несколькими шинами хранения.

## Шина хранения -> шина экспорта

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        (1) Шина хранения: можно настроить фильтр. Эта шина (и другие шины хранения, которые должны быть источником)
        должна быть единственным хранилищем в сети.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        (2) Шина экспорта: фильтр обязателен.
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
Так как шина экспорта без фильтра не работает, эта схема действует, только если настроить фильтр шины экспорта.
Эта схема также работает с несколькими шинами хранения и несколькими шинами экспорта.

## Схема, которая не работает (шина импорта -> шина экспорта)

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_export_pipe.snbt" />

<BoxAnnotation color="#dd3333" min="3.7 0 0" max="4 1 1">
        Шина импорта: в сети нет хранилища, так что ей некуда импортировать.
  </BoxAnnotation>

<BoxAnnotation color="#dd3333" min="1 0 0" max="1.3 1 1">
        (2) Шина экспорта: в сети нет хранилища, так что ей нечего экспортировать.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 0.5" color="#ff0000">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 0.5" color="#ff0000">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Схема из одних только шин импорта и экспорта не работает. Шина импорта будет пытаться забрать предметы или жидкость из исходного инвентаря
и сохранить их в сетевом хранилище. Шина экспорта будет пытаться забрать предметы или жидкость из сетевого хранилища и положить их
в инвентарь назначения. Но поскольку в этой сети **нет хранилища**, шина импорта не может импортировать,
а шина экспорта не может экспортировать, так что ничего не происходит.

## Ввод и вывод через 1 грань

Допустим, есть механизм, который принимает ввод и отдаёт вывод через 1 грань (например, <ItemLink id="charger" />).
Тогда можно и подавать ингредиенты, и забирать результат, объединив два способа подсети-«трубы»:

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/import_storage_export_pipe.snbt" />

<BoxAnnotation color="#dddddd" min="4 1 1" max="5 1.3 2">
        (1) Шина импорта: можно настроить фильтр.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 1 1" max="3 1.3 2">
        (2) Шина хранения: можно настроить фильтр. Эта шина (и другие шины хранения, через которые ты хочешь подавать и забирать предметы)
        должна быть единственным хранилищем в сети.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0 1" max="3 1 2">
        (3) То, куда ты хочешь подавать и откуда забирать: в данном случае зарядник.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 1" max="1 1.3 2">
        (4) Шина экспорта: фильтр обязателен.
  </BoxAnnotation>

<DiamondAnnotation pos="4.5 0.5 1.5" color="#00ff00">
        Источник
    </DiamondAnnotation>

<DiamondAnnotation pos="0.5 0.5 1.5" color="#00ff00">
        Назначение
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Интерфейсы

Оказывается, кроме шин импорта и экспорта есть и другие [устройства](../ae2-mechanics/devices.md), которые отправляют предметы в
[сетевое хранилище](../ae2-mechanics/import-export-storage.md) и забирают их из него!
Здесь важен <ItemLink id="interface" />. Если в него вставить предмет, который он не настроен держать в запасе, интерфейс
отправит его в сетевое хранилище, чем можно воспользоваться так же, как в трубе «шина импорта -> шина хранения». Если настроить интерфейс на
запас какого-то предмета, он будет забирать его из сетевого хранилища, как в трубе «шина хранения -> шина экспорта». Интерфейс можно настроить так, чтобы он
держал в запасе одни предметы и не держал другие, что позволяет удалённо подавать и забирать предметы через шины хранения, если тебе вдруг это зачем-то понадобится.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/interface_pipes.snbt" />

<BoxAnnotation color="#dddddd" min="3.7 0 0" max="4 1 1">
        Интерфейс
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 1">
        Шина хранения
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="3.7 0 2" max="4 1 3">
        Шина хранения
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 1 2" max="1 1.3 3">
        Шина хранения
  </BoxAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Один ко многим, многие к одному (и многие ко многим)

Конечно, необязательно использовать только одну <ItemLink id="import_bus" />, <ItemLink id="export_bus" /> или <ItemLink id="storage_bus" />.

<GameScene zoom="3" background="transparent">
<ImportStructure src="../assets/assemblies/many_to_many_pipe.snbt" />

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

## Подача в несколько мест

Из всего этого можно вывести способ отправлять ингредиенты с одной грани <ItemLink id="pattern_provider" /> во множество разных
мест, например в массив механизмов или на несколько разных граней одного механизма.

Нам не нужна труба «импорт -> хранилище» или «хранилище -> экспорт», потому что <ItemLink id="pattern_provider" /> на самом деле никогда
не содержит ингредиентов. Вместо этого поставщики шаблонов *отправляют* ингредиенты в соседние инвентари, так что нужен какой-нибудь 
соседний инвентарь, который тоже умеет импортировать предметы.

Это похоже на... <ItemLink id="interface" />!
Убедись, что поставщик шаблонов находится в направленном режиме или режиме плоской подчасти и/или интерфейс находится в режиме плоской подчасти, чтобы они не образовывали сетевое
соединение.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        Интерфейс (должен быть плоским, а не размером с блок)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        Шины хранения
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        Места, куда ты хочешь подавать по шаблону (несколько механизмов или несколько граней одного механизма)
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>
