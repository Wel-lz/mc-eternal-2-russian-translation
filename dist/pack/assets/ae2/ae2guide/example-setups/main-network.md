---
navigation:
  parent: example-setups/example-setups-index.md
  title: Пример «основной сети»
  icon: controller
---

# Пример «основной сети»

Во многих других схемах упоминается «основная сеть». Ты также можешь спросить, как все эти [устройства](../ae2-mechanics/devices.md)
складываются в работающую систему. Вот пример:

<GameScene zoom="2.5" interactive={true}>
  <ImportStructure src="../assets/assemblies/treelike_network_structure.snbt" />

    <BoxAnnotation color="#dddddd" min="3.9 0 1.9" max="9.1 5 7.1" thickness="0.05">
        Большое скопление Pattern Provider и сборщиков даёт много места для шаблонов создания, камнереза и кузнечного стола.
        Шахматный порядок позволяет провайдерам использовать несколько сборщиков параллельно, сохраняя компактность.
        Группы по 8 исключают неправильную маршрутизацию каналов.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="3.9 0 9.9" max="5.1 3 12.1" thickness="0.05">
        Несколько механизмов с подсетью-трубой, отправляющей их продукцию в провайдеры.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="-0.1 0 8.9" max="1.1 3 13.1" thickness="0.05">
      Несколько терминалов и разные вспомогательные штуковины. (Скорее всего, тебе нужен только терминал создания, а не обычный терминал _и_ терминал создания)
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="-0.1 0 -0.1" max="2.1 3 8.1" thickness="0.05">
      Массив Crafting CPU. Несколько с большим объёмом хранилища и чуть больше с меньшим.
      В настоящей схеме тебе, вероятно, понадобится больше сопроцессоров, но для этой сцены это было бы слишком громоздко.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="5.9 0 13.9" max="7.1 1 15.1" thickness="0.05">
      Контроллер должен стоять в середине твоей базы и, вероятно, быть немного больше этого. Форма палки подходит неплохо.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="11.9 0 7.9" max="13.1 4 13.1" thickness="0.05">
        Разные способы хранения: с Drive или Storage Bus. Обрати внимание: всё группами по 8.
    </BoxAnnotation>

    <BoxAnnotation color="#dddddd" min="10.9 0 0.9" max="13.1 2 7.1" thickness="0.05">
        Разные способы хранения: с Drive или Storage Bus. Обрати внимание: всё группами по 8.
    </BoxAnnotation>

  <IsometricCamera yaw="315" pitch="30" />
</GameScene>
