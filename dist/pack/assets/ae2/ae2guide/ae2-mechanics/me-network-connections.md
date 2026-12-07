---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: Сетевые соединения
  icon: fluix_glass_cable
---

# Сетевые соединения

## Что такое «сеть»?

«Сеть» — это группа [устройств](../ae2-mechanics/devices.md), связанных блоками, способными передавать [каналы](../ae2-mechanics/channels.md),
такими как [кабели](../items-blocks-machines/cables.md) или механизмы и [устройства](../ae2-mechanics/devices.md) размером с блок. 
(<ItemLink id="charger" />, <ItemLink id="interface" />, <ItemLink id="drive" /> и так далее.)
Вообще-то, технически даже один-единственный кабель — это уже сеть.

## Отступление о расположении устройств

Для [устройств](../ae2-mechanics/devices.md) с определённой сетевой функцией (например, <ItemLink id="interface" />,
отправляющий в [сетевое хранилище](../ae2-mechanics/import-export-storage.md) и забирающий из него, <ItemLink id="level_emitter" />,
считывающий содержимое сетевого хранилища, <ItemLink id="drive" />, являющийся сетевым хранилищем, и так далее)
физическое расположение устройства не имеет значения.

Повторю: **физическое расположение устройства не имеет значения**. Важно лишь, что устройство подключено к сети
(и, конечно, к какой именно).

## Сетевые соединения

Легко определить, что подключено к сети, с помощью <ItemLink id="network_tool" />. Он покажет каждый
компонент сети, так что если ты видишь то, чего быть не должно, или не видишь то, что должно быть, — у тебя проблема.

Например, это 2 отдельные сети.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/2_networks_1.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1 2 2">
        Сеть 1
  </BoxAnnotation>

<BoxAnnotation color="#915dcd" min="2 0 0" max="3 2 2">
        Сеть 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Это тоже 2 отдельные сети, потому что <ItemLink id="quartz_fiber" /> передаёт [энергию](../ae2-mechanics/energy.md),
но не обеспечивает сетевое соединение.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/2_networks_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="1 2 2">
        Сеть 1
  </BoxAnnotation>

  <BoxAnnotation color="#915dcd" min="1.3 0 0" max="3 2 2">
        Сеть 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

А вот это — всего 1 сеть, а не 2 отдельные. [Quantum Bridge](../items-blocks-machines/quantum_bridge.md) работает как
беспроводной [плотный кабель](../items-blocks-machines/cables.md#dense-cable), так что оба конца находятся в одной сети.

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/actually_1_network.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="7 3 3">
        Всё это 1 сеть
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Это тоже всего 1 сеть: цвет [кабеля](../items-blocks-machines/cables.md) никак не влияет на сетевые соединения, кроме того, что кабели разных цветов не
соединяются друг с другом. Все цвета соединяются с флюиксовыми (или «неокрашенными») кабелями.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/actually_1_network_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="4 2 2">
        Всё это 1 сеть
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Менее очевидные соединения

В этом случае перед нами всего 1 сеть, потому что <ItemLink id="pattern_provider" />, будучи устройством размером с блок, работает как
кабель, и <ItemLink id="inscriber" /> делает то же самое. Таким образом, сетевое соединение проходит через
провайдер и инскрайбер.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_network_connection_1.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="4 2 2">
        Всё это 1 сеть
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Чтобы этого избежать (полезно для многих схем автосоздания с [подсетями](../ae2-mechanics/subnetworks.md)),
можно нажать ПКМ по провайдеру с <ItemLink id="certus_quartz_wrench" />, сделав его направленным: тогда он
не будет пропускать каналы через одну из сторон.

<Row gap="40">
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_network_connection_2.snbt" />

  <BoxAnnotation color="#915dcd" min="0 0 0" max="2 2 2">
        Сеть 1
  </BoxAnnotation>

  <BoxAnnotation color="#915dcd" min="2 0 0" max="4 2 2">
        Сеть 2
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/pattern_provider_directional_connection.snbt" />

  <BoxAnnotation color="#ee3333" min="1 .3 .3" max="1.3 .7 .7">
        Обрати внимание: кабель не подключается
  </BoxAnnotation>

  <IsometricCamera yaw="255" pitch="30" />
</GameScene>
</Row>

Другие части, не обеспечивающие направленных сетевых соединений, — это большинство [устройств](../ae2-mechanics/devices.md)-[подчастей](../ae2-mechanics/cable-subparts.md),
например <ItemLink id="import_bus" />, <ItemLink id="storage_bus" /> и
<ItemLink id="cable_interface" />.

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/subpart_no_connection.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
