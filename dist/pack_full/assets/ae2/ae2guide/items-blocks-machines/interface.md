---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Интерфейс
  icon: interface
  position: 210
categories:
- devices
item_ids:
- ae2:interface
- ae2:cable_interface
---

# Интерфейс

<Row gap="20">
<BlockImage id="interface" scale="8" />
<GameScene zoom="8" background="transparent">
  <ImportStructure src="../assets/blocks/cable_interface.snbt" />
</GameScene>
</Row>

Интерфейс работает как маленький сундук и резервуар для жидкости, который сам заполняется из [хранилища сети](../ae2-mechanics/import-export-storage.md)
и опустошается в него, в зависимости от того, запас чего ты задал в его слотах. Он старается сделать это за один игровой тик, поэтому может заполнить
или опустошить до 9 стаков за тик, что делает его быстрым способом импорта или экспорта, если у тебя быстрые трубы для предметов.

Ещё одна полезная особенность: обычные резервуары вмещают только 1 вид жидкости, а интерфейс может хранить до 9 видов, а также предметы.
По сути, это просто сундуки/многожидкостные резервуары с дополнительными функциями, и эти функции можно отключить, оставив
их отключёнными от любых сетей.
Поэтому они полезны в нишевых случаях, когда нужно хранить понемногу самых разных вещей.

## Как интерфейс устроен внутри

Как сказано выше, интерфейс — это по сути сундук/резервуар с прикрепленными к нему сверхбыстрыми <ItemLink id="import_bus" /> и
<ItemLink id="export_bus" />, а также кучей <ItemLink id="level_emitter" />.

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_internals.snbt" />

  <BoxAnnotation color="#dddddd" min="1.3 0.3 1.3" max="9.7 1 1.7">
        Несколько излучателей уровня, управляющих запрашиваемым количеством запаса
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/level_emitter.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 4 1.3" max="9.7 4.7 1.7">
        Несколько излучателей уровня, управляющих запрашиваемым количеством запаса
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/level_emitter.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 1.3 1.3" max="9.7 2 1.7">
        Несколько сверхбыстрых шин импорта, способных передавать 1 стак за игровой тик
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/import_bus.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1.3 3 1.3" max="9.7 3.7 1.7">
        Несколько сверхбыстрых шин экспорта, способных передавать 1 стак за игровой тик
        <GameScene zoom="4" background="transparent">
        <ImportStructure src="../assets/blocks/export_bus.snbt" />
        </GameScene>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 1" max="10 3 2">
        9 отдельных внутренних слотов
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="15" />
</GameScene>

## Особые взаимодействия

У интерфейса есть несколько особых функций при работе с другими [устройствами](../ae2-mechanics/devices.md) AE2:

<ItemLink id="storage_bus" />, установленная на ненастроенный интерфейс, предоставит всё [хранилище сети](../ae2-mechanics/import-export-storage.md)
этого интерфейса сети самой шины, как будто сеть интерфейса — это один большой сундук, на который поставили шину хранения.
Если задать в фильтрующих слотах интерфейса предмет для запаса, это отключится.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/interface_storage.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Поставщики шаблонов особым образом взаимодействуют с интерфейсами в [подсетях](../ae2-mechanics/subnetworks.md): если интерфейс не настроен,
поставщик полностью пропустит его и будет передавать предметы прямо в [хранилище](../ae2-mechanics/import-export-storage.md) этой подсети,
не заполняя интерфейс партиями рецептов и, что важнее, не отправляя следующую партию, пока в хранилище не освободится место.

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/provider_interface_storage.snbt" />

<BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        Интерфейс (должен быть плоским, а не полным блоком)
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="1 0 0" max="1.3 1 4">
        Шины хранения
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0 0" max="1 1 4">
        Места, куда нужно подавать шаблоны (несколько механизмов или несколько граней одного механизма)
  </BoxAnnotation>

<IsometricCamera yaw="185" pitch="30" />
</GameScene>

## Варианты

Интерфейс бывает двух вариантов: обычный и плоский/[субчасть](../ae2-mechanics/cable-subparts.md). Это влияет на то, с каких сторон
доступен их инвентарь и с каких сторон они обеспечивают подключение к сети.

*   Обычные интерфейсы позволяют вставлять предметы, извлекать их и обращаться к инвентарю со всех сторон и, как и большинство механизмов AE2,
    работают как кабель, давая сетевое подключение со всех сторон.

*   Плоские интерфейсы — это [субчасти кабеля](../ae2-mechanics/cable-subparts.md), поэтому на одном кабеле их можно разместить несколько, что позволяет собирать компактные конструкции.
    Они позволяют вставлять предметы, извлекать их и обращаться к инвентарю со своей лицевой стороны, но не дают сетевого подключения на ней.

Интерфейс можно превращать из обычного в плоский и обратно в верстаке.

## Настройки

Верхние слоты интерфейса определяют, запас чего он будет держать внутри себя. Когда в них кладёшь предмет
или перетаскиваешь его из JEI/REI, появляется гаечный ключ, позволяющий задать количество.

Кликни ПКМ ёмкостью с жидкостью (например, ведром или резервуаром), чтобы задать в фильтре саму жидкость, а не предмет-ведро или резервуар.

## Улучшения

Интерфейс поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="fuzzy_card" /> позволяет шине фильтровать по уровню повреждения и/или игнорировать NBT предмета
*   <ItemLink id="crafting_card" /> позволяет интерфейсу отправлять запросы на создание в твою систему [автосоздания](../ae2-mechanics/autocrafting.md),
    чтобы получать нужные предметы. Сначала он по возможности берёт предметы из хранилища и только потом отправляет запрос
    на создание нового предмета.

## Приоритет

Приоритет задаётся нажатием на гаечный ключ в правом верхнем углу интерфейса. Интерфейсы с более высоким приоритетом получают свои предметы
раньше, чем те, у кого приоритет ниже.

## Рецепты

<Recipe id="network/blocks/interfaces_interface" />

<RecipeFor id="cable_interface" />
