---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Pattern Provider
  icon: pattern_provider
  position: 210
categories:
- devices
item_ids:
- ae2:pattern_provider
- ae2:cable_pattern_provider
---

# Pattern Provider

<Row gap="20">
<BlockImage id="pattern_provider" scale="8" />
<BlockImage id="pattern_provider" p:push_direction="up" scale="8" />
<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_pattern_provider.snbt" />
</GameScene>
</Row>

Pattern Provider — основной способ, которым твоя система [автосоздания](../ae2-mechanics/autocrafting.md) взаимодействует с миром. Они выталкивают ингредиенты из
своих [шаблонов](patterns.md) в соседние инвентари, а предметы можно вставлять в них, чтобы отправить в сеть. Часто
можно сэкономить канал: вместо того чтобы вытягивать результат механизма в сеть с помощью <ItemLink id="import_bus" />, достаточно
направить его трубой обратно в ближайший Pattern Provider (нередко тот самый, который выталкивал ингредиенты).

Заметь: поскольку они выталкивают ингредиенты прямо из [хранилища создания](crafting_cpu_multiblock.md#crafting-storage) в процессоре автосоздания, в их
собственном инвентаре ингредиентов на деле никогда нет, и вытянуть что-то трубой из них нельзя. Нужно, чтобы провайдер выталкивал предметы
в другой инвентарь (например, бочку), а уже из него отводить трубой.

Ещё один важный момент: провайдер должен вытолкнуть ВСЕ ингредиенты сразу, половину партии он вытолкнуть не может. Этим удобно
пользоваться.

Pattern Provider особым образом взаимодействуют с Interface в [подсетях](../ae2-mechanics/subnetworks.md): если Interface не изменён (в слотах запроса пусто),
провайдер полностью пропустит Interface и будет передавать предметы прямо в [хранилище](../ae2-mechanics/import-export-storage.md) этой подсети,
не заполняя Interface партиями рецептов и, что важнее, не отправляя следующую партию, пока в механизме не освободится место.
Это корректно работает с режимом блокировки: провайдер следит за слотами в механизме, где лежат ингредиенты, а не за слотами Interface.

Например, такая установка передаст и то, что нужно плавить, и топливо прямо в соответствующие слоты печи.
Так можно подавать шаблоны сразу с нескольких сторон механизма или в несколько механизмов.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/furnace_automation.snbt" />

<BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) Pattern Provider: направленный вариант (через Certus Quartz Wrench) с нужными шаблонами обработки.

        ![Iron Pattern](../assets/diagrams/furnace_pattern_small.png)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 1.3 1">
        (2) Interface: в конфигурации по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 1 0" max="1.3 2 1">
        (3) Storage Bus №1: фильтр на уголь (Coal).
        <ItemImage id="minecraft:coal" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 2 0" max="1 2.3 1">
        (4) Storage Bus №2: фильтр в режиме чёрного списка для угля (Coal), с помощью Inverter Card.
        <Row><ItemImage id="minecraft:coal" scale="2" /><ItemImage id="inverter_card" scale="2" /></Row>
  </BoxAnnotation>

<DiamondAnnotation pos="4 0.5 0.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Это общая схема подачи шаблонов в несколько механизмов

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        Interface (должен быть плоским, а не полным блоком)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        Storage Bus
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        Места, куда нужно подавать шаблоны
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

Несколько Pattern Provider с одинаковыми шаблонами поддерживаются и работают параллельно.

Pattern Provider пытаются раздавать свои партии по очереди на все свои грани, используя таким образом все подключённые механизмы параллельно.

## Варианты

Pattern Provider бывают трёх вариантов: обычный, направленный и плоский/[субчасть](../ae2-mechanics/cable-subparts.md). Это влияет на то, на какие стороны они выталкивают
ингредиенты, с каких сторон принимают предметы и с каких обеспечивают подключение к сети.

*   Обычные Pattern Provider выталкивают ингредиенты на все стороны, принимают входящие предметы со всех сторон и, как и большинство механизмов AE2,
    работают как кабель, давая сетевое подключение со всех сторон.

*   Направленные Pattern Provider получаются, если применить <ItemLink id="certus_quartz_wrench" /> к обычному Pattern Provider, чтобы изменить его
    направление. Они выталкивают ингредиенты только на выбранную сторону, принимают предметы со всех сторон и именно на выбранной стороне не дают сетевого
    подключения. Это позволяет им подавать предметы в механизмы AE2, не соединяя сети, если ты хочешь построить подсеть.

*   Плоские Pattern Provider — это [субчасти кабеля](../ae2-mechanics/cable-subparts.md), поэтому на одном кабеле их можно разместить несколько, что позволяет собирать компактные конструкции.
    Они работают подобно выбранной стороне направленного Pattern Provider: выдают шаблоны, принимают предметы и **не**
    дают сетевого подключения на своей лицевой стороне.

Pattern Provider можно превращать из обычного в плоский и обратно в верстаке.

## Настройки

У Pattern Provider есть несколько режимов:

*   **Blocking Mode** не даёт провайдеру выталкивать новую партию ингредиентов, если в механизме уже
    есть ингредиенты.
*   **Lock Crafting** может блокировать провайдер при разных условиях редстоуна или до тех пор, пока результат
    предыдущего создания не будет вставлен именно в этот Pattern Provider.
*   Провайдер можно показывать или скрывать в <ItemLink id="pattern_access_terminal" />.

## Приоритет

Приоритет задаётся нажатием на гаечный ключ в правом верхнем углу интерфейса. Если для одного и того же предмета есть несколько [шаблонов](patterns.md),
будут использоваться шаблоны из провайдеров с более высоким приоритетом, а не с более низким,
если только в сети нет ингредиентов для шаблона с более высоким приоритетом.

## Распространённое заблуждение

Почему-то люди постоянно делают так, я не понимаю почему, но пишу об этом здесь, чтобы, надеюсь, помочь. (Возможно,
люди ошибочно считают, что <ItemLink id="export_bus" /> — единственный способ вывести предметы из сети, и не знают,
что Pattern Provider тоже что-то экспортируют)

Это не будет делать то, что ты хочешь. Как сказано в разделе про [кабели](cables.md), кабели — это не трубы для предметов, у них нет собственного
инвентаря, провайдеры в них ничего не вытолкнут.

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_1.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        Это не Blast Furnace
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

Поскольку провайдеру некуда выталкивать, он
работать не сможет. Всё, что он здесь делает, — работает как кабель, соединяя <ItemLink id="export_bus" /> с
сетью.

Провайдер также никак не сообщает <ItemLink id="export_bus" />, что экспортировать: Export Bus просто экспортирует
всё, что ты положил в его фильтр.

По сути, мы здесь построили вот что:

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_2.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        Это не Blast Furnace
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

Скорее всего, на самом деле тебе нужно построить вот это: тут Pattern Provider может экспортировать содержимое своих шаблонов в
соседний механизм:

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/assemblies/provider_misconception_3.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 3" max="2 1 4">
        Это не Blast Furnace
  </BoxAnnotation>

  <IsometricCamera yaw="95" pitch="5" />
</GameScene>

## Рецепты

<RecipeFor id="pattern_provider" />

<RecipeFor id="cable_pattern_provider" />
