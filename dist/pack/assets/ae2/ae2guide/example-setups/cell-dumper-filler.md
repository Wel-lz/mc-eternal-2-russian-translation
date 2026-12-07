---
navigation:
  parent: example-setups/example-setups-index.md
  title: Выгрузка и заполнение ячеек
  icon: io_port
---

# Выгрузка и заполнение ячеек

Можно спросить: «Как быстро опустошить ячейку в сундук, массив ящиков или рюкзак или, наоборот, заполнить ячейку из них?»

Ответ: использовать <ItemLink id="io_port" /> и немного подсетей, чтобы ограничить, куда он может класть предметы и откуда их брать.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/cell_dumper_filler.snbt" />

<BoxAnnotation color="#dddddd" min="1 1 0" max="2 2 1">
        (1) IO Port: кнопкой-стрелкой в центре интерфейса его можно переключить на «Transfer data to Network» или «Transfer data to Storage Cell».
        Установлено 3 Acceleration Card.
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="0 0.7 0" max="1 1 1">
        (2) Storage Bus: в настройках по умолчанию.
  </BoxAnnotation>

<BoxAnnotation color="#33dd33" min="0 1 0" max="1 2 1">
        Поставь сюда то, что хочешь заполнить или опустошить.
  </BoxAnnotation>

<BoxAnnotation color="#dddddd" min="2 0.35 0.35" max="2.3 0.65 0.65">
        Quartz Fiber: нужен только если источник энергии — другая сеть.
  </BoxAnnotation>

<DiamondAnnotation pos="3 0.5 0.5" color="#00ff00">
        К какому-нибудь источнику энергии, например другой сети или приёмнику энергии.
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

* <ItemLink id="io_port" /> (1) можно переключить на «Transfer data to Network» или «Transfer data to Storage Cell» кнопкой-стрелкой
  в центре интерфейса. Для максимальной скорости в нём 3 Acceleration Card.
* <ItemLink id="storage_bus" /> (2) находится в настройках по умолчанию.

## Как это работает

### В режиме «Transfer To Network»

1. <ItemLink id="io_port" /> пытается выгрузить содержимое вставленной [ячейки хранилища](../items-blocks-machines/storage_cells.md)
    в [сетевое хранилище](../ae2-mechanics/import-export-storage.md).
2. Единственное хранилище в подсети — это <ItemLink id="storage_bus" />, который складывает предметы, жидкости и так далее в то,
    что ты поставил перед ним.
* <ItemLink id="energy_cell" /> даёт достаточно большой буфер [энергии](../ae2-mechanics/energy.md), чтобы сеть
    не исчерпала её из-за потребления при передаче такого количества предметов за игровой тик.

### В режиме «Transfer To Storage Cell»

1. <ItemLink id="io_port" /> пытается выгрузить содержимое [хранилища сети](../ae2-mechanics/import-export-storage.md)
   во вставленную [ячейку хранилища](../items-blocks-machines/storage_cells.md).
2. Единственное хранилище в подсети — это <ItemLink id="storage_bus" />, который вытаскивает предметы, жидкости и так далее из того,
   что ты поставил перед ним.
* <ItemLink id="energy_cell" /> даёт достаточно большой буфер [энергии](../ae2-mechanics/energy.md), чтобы сеть
  не исчерпала её из-за потребления при передаче такого количества предметов за игровой тик.
