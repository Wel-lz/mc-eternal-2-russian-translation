---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: Каналы
  icon: controller
---

# Каналы

Для [МЭ-сетей](me-network-connections.md) Applied Energistics 2 нужны
каналы, чтобы поддерживать [устройства](../ae2-mechanics/devices.md), использующие сетевое хранилище или другие сетевые
службы. Представь каналы как USB-кабели ко всем твоим устройствам. У компьютера только столько USB-портов, и он может поддерживать лишь
столько подключённых устройств. Большинство механизмов, устройств размером с блок и стандартных кабелей могут пропускать не больше
8 каналов. Устройства размером с блок и стандартные кабели можно считать пучком из 8 «канальных проводов». Однако [плотные кабели](../items-blocks-machines/cables.md#dense-cable) выдерживают
до 32 каналов. Единственные другие устройства, способные передавать 32, — это <ItemLink id="me_p2p_tunnel" />
и [квантовый сетевой мост](../items-blocks-machines/quantum_bridge.md). Каждый раз, когда устройство занимает канал, представь, что из
пучка выдернули один USB-«провод», а значит, этот «провод» дальше по линии уже недоступен.

<GameScene zoom="7" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_demonstration_1.snbt" />

  <LineAnnotation color="#33ff33" from="1 .4 .7" to="2.4 .4 .7" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .7" to="2.4 .6 .7" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .6" to="2.6 .4 .6" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .6" to="2.6 .6 .6" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .6 .6" to="2.6 .6 .6" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.4 .6 .7" to="2.4 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.4 .4 .7" to="2.4 .4 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .6 .6" to="2.6 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .4 .6" to="2.6 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.1 .6 1.5" to="2.4 .6 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.6 .4 1.5" to="2.9 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="2.6 .6 1.5" to="2.6 .9 1.5" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="2.4 .1 1.5" to="2.4 .4 1.5" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1 .6 .4" to="3.5 .6 .4" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .4" to="3.5 .4 .4" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="3.5 .6 .4" to="3.5 .9 .4" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="3.5 .1 .4" to="3.5 .4 .4" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1 .6 .3" to="1.5 .6 .3" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1 .4 .3" to="1.5 .4 .3" alwaysOnTop={true}/>

  <LineAnnotation color="#33ff33" from="1.5 .6 .3" to="1.5 .9 .3" alwaysOnTop={true}/>
  <LineAnnotation color="#33ff33" from="1.5 .1 .3" to="1.5 .4 .3" alwaysOnTop={true}/>

  <LineAnnotation color="#ff3333" from="3.5 .5 .5" to="5.5 .5 .5" alwaysOnTop={true}>
  Все 8 каналов в кабеле заняты, поэтому дисковод канал не получает.  
  </LineAnnotation>

  <LineAnnotation color="#993333" from="1 .5 .5" to="1.25 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="1.5 .5 .5" to="1.75 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="2 .5 .5" to="2.25 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="2.5 .5 .5" to="2.75 .5 .5" alwaysOnTop={true}/>
  <LineAnnotation color="#993333" from="3 .5 .5" to="3.25 .5 .5" alwaysOnTop={true}/>

  <DiamondAnnotation pos="3.6 0.5 0.5" color="#ff0000">
        Все 8 каналов в кабеле заняты, поэтому дисковод канал не получает.
    </DiamondAnnotation>

  <IsometricCamera yaw="15" pitch="30" />
</GameScene>

Проще всего увидеть, как используются каналы и как они маршрутизируются по твоей сети, с помощью [смарт-кабелей](../items-blocks-machines/cables.md): на них отображаются пути и загрузка каналов.

Каналы потребляют 1⁄128 ae/t на каждый узел, через который проходят, а значит, если
добавить <ItemLink id="controller" /> в
сеть с 8 устройствами и более чем 96 узлами, потребление энергии может даже
снизиться, потому что изменится распределение каналов.

Важно: **КАНАЛЫ НИКАК НЕ СВЯЗАНЫ С ЦВЕТОМ КАБЕЛЯ**, цвет кабеля лишь не даёт кабелям соединяться.

## Маршрутизация каналов

При использовании <ItemLink id="controller" />
каналы прокладываются в 3 шага. Сначала они идут по кратчайшему пути через соседние механизмы к ближайшему [обычному кабелю](../items-blocks-machines/cables.md)
(стеклянному, покрытому или смарт). Затем идут по кратчайшему пути по этому обычному кабелю к ближайшему [плотному кабелю](../items-blocks-machines/cables.md)
(плотному или плотному смарт). Затем идут по кратчайшему пути по этому плотному кабелю к <ItemLink id="controller" />.
Если кратчайший путь уже забит, некоторые [устройства](devices.md) могут не получить нужных каналов. Используй
цветные кабели, тросовые анкеры и тоннели себе на пользу, чтобы каналы шли по нужному тебе пути.

Например, в этом случае некоторые дисководы не получают каналов: хотя ёмкости кабелей достаточно,
каналы стараются идти по кратчайшему пути, перегружая одни кабели и оставляя другие пустыми.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_path_length_issue.snbt" />

  <LineAnnotation color="#33ff33" from="3 .5 1.4" to="0.4 0.5 1.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 .5 1.4" to="0.4 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 0.5 3.6" to="1.4 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.4 0.5 3.6" to="1.4 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#33ff33" from="3 0.5 3.6" to="1.6 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.6 0.5 3.6" to="1.6 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#ff3333" from="3 .5 1.6" to="0.6 .5 1.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#ff3333" from="0.6 .5 1.6" to="0.6 .5 3.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#ff3333" from="0.6 .5 3.4" to="1.4 .5 3.4" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#ff3333" from="3 .5 3.4" to="1.6 .5 3.4" alwaysOnTop={true} thickness="0.05"/>

  <BoxAnnotation color="#dddddd" min="1.2 0.2 3.2" max="1.8 0.8 3.8" alwaysOnTop={true} thickness="0.05">
        Здесь пытаются пройти больше 8 каналов, поэтому часть из них обрезается.
  </BoxAnnotation>

  <IsometricCamera yaw="90" pitch="90" />

</GameScene>

Это можно исправить, аккуратнее ограничив пути, по которым могут идти каналы. Сети должны быть древовидными (или кустистыми).
Петель и неоднозначных путей каналов следует по возможности избегать.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/channel_path_length_issue_fix.snbt" />

  <LineAnnotation color="#33ff33" from="3 .5 1.4" to="0.4 0.5 1.4" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 .5 1.4" to="0.4 0.5 5.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="0.4 0.5 5.6" to="1 0.5 5.6" alwaysOnTop={true} thickness="0.05"/>

  <LineAnnotation color="#33ff33" from="3 0.5 3.6" to="1.6 0.5 3.6" alwaysOnTop={true} thickness="0.05"/>
  <LineAnnotation color="#33ff33" from="1.6 0.5 3.6" to="1.6 0.5 5" alwaysOnTop={true} thickness="0.05"/>

  <IsometricCamera yaw="90" pitch="90" />

</GameScene>

## Ad-Hoc сети

Сеть без <ItemLink id="controller" />
считается Ad-Hoc и может поддерживать до 8 устройств, использующих каналы.
Когда устройств становится больше 8, использующие каналы устройства сети отключаются:
можно либо убрать устройства, либо добавить <ItemLink id="controller" />.

В отличие от сетей с регулятором, [смарт-кабели](../items-blocks-machines/cables.md) в Ad-Hoc сетях показывают число
каналов, используемых во всей сети, а не число каналов, проходящих через этот конкретный кабель.

В Ad-Hoc сетях каждое устройство
использует 1 канал на всю сеть; это сильно отличается от того, как <ItemLink id="controller" /> распределяют каналы по
кратчайшему маршруту.

## Проектирование

Как уже говорилось в разделе [маршрутизация каналов](channels.md#channel-routing), лучше всего проектировать сеть древовидной: плотные кабели расходятся от регулятора, обычные кабели
расходятся от плотных, а [устройства](../ae2-mechanics/devices.md) группами по 8 или меньше сидят на обычных кабелях.

Вот пример того, как делать не надо:

Проследим пути каналов.

1. Сразу справа от регулятора мы упираемся в «бутылочное горлышко» в 8 каналов, потому что дисковод работает как обычный кабель.
Но поскольку здесь нет смарт-кабеля, мы не видим, сколько каналов используется. Осталось 8 каналов.
2. Дисковод занимает канал.
Осталось 7 каналов.
3. 2 канала уходят вверх к терминалам.
Осталось 5 каналов.
4. Идём дальше вправо: интерфейс занимает ещё один канал.
Осталось 4 канала.
5. 1 канал уходит вверх к поставщику шаблонов.
Осталось 3 канала.
6. Идём дальше вправо: 1 канал уходит вверх к шине импорта.
Осталось 2 канала.
7. Группе поставщиков шаблонов, снабжающих сборщики, достаётся только 2 канала, поэтому 2 поставщика каналов не получают.

В итоге ошибка в том, что каналы пережаты в «бутылочное горлышко» и не продумано, как они будут распределяться.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="../assets/assemblies/bad_network_structure.snbt" />

<LineAnnotation color="#33ff33" from="6.5 .5 1.5" to="6 .5 1.5" alwaysOnTop={true} thickness="0.4">
  32 канала
</LineAnnotation>

<LineAnnotation color="#33ff33" from="6 .5 1.5" to="5.5 .5 1.5" alwaysOnTop={true} thickness="0.2">
  8 каналов
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="5.5 1.5 1.5" alwaysOnTop={true} thickness="0.1">
  2 канала
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="5.5 .3 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 1.5 1.5" to="5.5 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 2.5 1.5" to="5.5 2.5 1.1" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="5.5 .5 1.5" to="4.5 .5 1.5" alwaysOnTop={true} thickness="0.158">
  5 каналов
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="4.5 .3 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="4.5 1.5 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="4.5 .5 1.5" to="3.5 .5 1.5" alwaysOnTop={true} thickness="0.122">
  3 канала
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 .5 1.5" to="3.5 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 2.5 1.5" to="3.7 2.5 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="3.5 .5 1.5" to="1.5 .5 1.5" alwaysOnTop={true} thickness="0.1">
  2 канала
</LineAnnotation>

<LineAnnotation color="#33ff33" from="1.5 0.5 1.5" to="1.5 0.3 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="1.5 0.5 1.5" to="0.5 0.5 1.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#33ff33" from="0.5 0.5 1.5" to="0.5 0.5 0.5" alwaysOnTop={true} thickness="0.071">
  1 канал
</LineAnnotation>

<LineAnnotation color="#ff3333" from="0.5 1.5 1.5" to="0.5 1.3 1.5" alwaysOnTop={true} thickness="0.071">
  нет каналов
</LineAnnotation>

<LineAnnotation color="#ff3333" from="1.5 1.5 0.5" to="1.5 1.3 0.5" alwaysOnTop={true} thickness="0.071">
  нет каналов
</LineAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

---

А вот пример хорошей структуры:

<GameScene zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/assemblies/treelike_network_structure.snbt" />

    <BoxAnnotation color="#dddddd" min="6.9 0 4.9" max="9.1 4 7.1" thickness="0.05">
        Обрати внимание: поставщики шаблонов разделены на отдельные группы по 8.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="5 4 4" max="8 5 5" thickness="0.05">
        Если сходятся два обычных кабеля, полностью занятых каналами, нужен плотный кабель.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="5 0 13" max="8 1 14" thickness="0.05">
        Кабели разных цветов используются, чтобы соседние кабели не соединялись.
    </BoxAnnotation>


  <IsometricCamera yaw="315" pitch="30" />
</GameScene>

## Режимы каналов

AE2 10.0.0 для Minecraft 1.18 добавляет новые варианты изменения поведения каналов AE2 в твоём мире.
В общем разделе конфига появилась новая опция (`channels`), управляющая этим параметром, а для операторов — новая внутриигровая
команда, меняющая режим и конфиг прямо из игры. Команда `/ae2 channelmode <mode>`
меняет режим, а `/ae2 channelmode` показывает текущий. Когда режим меняется в игре, все существующие сети
перезагружаются и сразу начинают использовать новый режим.

Это возрождает и улучшает опцию, существовавшую в Minecraft 1.12, и добавляет более удачные варианты для
игроков, которые хотят немного более расслабленной игры, но не хотят совсем убирать эту механику.

В таблице ниже перечислены доступные режимы как в конфигурационном файле, так и в команде.

| Настройка  | Описание                                                                                                                                                                                                                                  |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `default`  | Стандартный режим с ёмкостью каналов кабелей и Ad-Hoc сетей, как описано на протяжении всего этого сайта                                                                                                                                 |
| `x2`       | Все ёмкости каналов удваиваются (16 на обычном кабеле, 64 на плотном, Ad-Hoc сети поддерживают 16 каналов)                                                                                                                               |
| `x3`       | Все ёмкости каналов утраиваются (24 на обычном кабеле, 92 на плотном, Ad-Hoc сети поддерживают 24 канала)                                                                                                                                |
| `x4`       | Все ёмкости каналов учетверяются (32 на обычном кабеле, 128 на плотном, Ad-Hoc сети поддерживают 32 канала)                                                                                                                              |
| `infinite` | Все ограничения каналов снимаются. Регуляторы по-прежнему *значительно* снижают энергопотребление сетей. Смарт-кабели только переключаются между полностью выключенным (каналы не передаются) и полностью включённым (передаётся 1 или больше каналов). |
