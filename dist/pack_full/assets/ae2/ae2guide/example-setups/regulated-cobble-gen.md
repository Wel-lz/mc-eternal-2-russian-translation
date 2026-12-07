---
navigation:
  parent: example-setups/example-setups-index.md
  title: Авторегулируемый генератор булыжника
  icon: minecraft:cobblestone
---

# Авторегулируемый генератор булыжника

Автоматизировать генератор булыжника просто: направь <ItemLink id="annihilation_plane" /> на обычный ванильный
ручной генератор булыжника. Но так рано или поздно сеть забьётся булыжником, поэтому нужна какая-то регулировка.

Плоскость уничтожения работает как <ItemLink id="import_bus" />, поэтому нельзя просто направить <ItemLink id="level_emitter" />
на <ItemLink id="export_bus" /> с <ItemLink id="redstone_card" /> (нельзя перейти напрямую от импорта к экспорту,
без хранилища между ними). Придётся пойти в обход.

<ItemLink id="toggle_bus" /> позволяет подключать и отключать части сети редстоун-сигналом, но при каждом переключении сеть
перезагружается. Есть простой выход: поставить шину переключения в [подсеть](../ae2-mechanics/subnetworks.md),
чтобы перезагружалась только она.

Можно сделать самодостаточную [подсеть](../ae2-mechanics/subnetworks.md) из <ItemLink id="annihilation_plane" /> и <ItemLink id="storage_bus" />,
которая передаёт предметы в <ItemLink id="interface" /> основной сети. Шина переключения будет подключать и отключать подсеть от
<ItemLink id="quartz_fiber" />, отрезая питание от плоскостей уничтожения.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/regulated_cobble_gen.snbt" />

<BoxAnnotation color="#dddddd" min="3 2 2" max="7 2.3 3">
        (1) Плоскости уничтожения: интерфейса настройки нет, но их можно зачаровать на эффективность и прочность, чтобы снизить расход энергии.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 2 2" max="2.3 3 3">
        (2) Шина хранения: в конфигурации по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 2.3 2" max="2.7 2.7 2.3">
        (3) Шина переключения: очень важно, чтобы она стояла
        в подсети, а не в основной сети.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 3 2.3" max="2.7 3.3 2.7">
        (4) Излучатель уровня: настроен на булыжник и нужное количество, режим «Излучать, когда уровень ниже предела».
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 2 3" max="2 3 2">
        (5) Интерфейс: в конфигурации по умолчанию.
  </BoxAnnotation>

<DiamondAnnotation pos="0 2.5 1.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

<DiamondAnnotation pos="5 1.5 3.5" color="#00ff00">
        Затопленные ступени не дают воде растекаться и превращать лаву в обсидиан.
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Конфигурации

* У <ItemLink id="annihilation_plane" /> (1) нет интерфейса настройки, но их можно зачаровать на эффективность и прочность, чтобы снизить расход энергии.
* <ItemLink id="storage_bus" /> (2) стоит в конфигурации по умолчанию.
* <ItemLink id="toggle_bus" /> (3) должна стоять на стороне подсети относительно кварцевого волокна, а не основной сети, иначе основная
  сеть будет перезагружаться при каждом переключении.
* <ItemLink id="level_emitter" /> (4) настроен на нужный предмет и количество, режим «Излучать, когда уровень ниже предела».
* <ItemLink id="interface" /> (5) стоит в конфигурации по умолчанию.

## Как это работает

1. Генератор булыжника создаёт булыжник.
2. <ItemLink id="annihilation_plane" /> ломают булыжник.
3. <ItemLink id="storage_bus" /> складывает булыжник в <ItemLink id="interface" />, отправляя его в основную сеть.
4. Когда количество булыжника в основной сети превышает заданное, <ItemLink id="level_emitter" /> перестаёт
   подавать сигнал, и <ItemLink id="toggle_bus" /> выключается.
5. Это отрезает подсеть от питания, и плоскости уничтожения перестают работать.
