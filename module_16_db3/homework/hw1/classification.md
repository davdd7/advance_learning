## Типы связей между таблицами в схеме

![](../img/cinema_schema_diagram.png)

|    Тип связи    | Таблица 1 | Таблица 2       |
|:---------------:|-----------|-----------------|
|   1 к многим    | actors    | movie_cast      |
|   1 к многим    | movie     | movie_cast      |
| многие к многим | movie     | actors          |
|      1 к 1      | movie     | oscar_awarded   |
|   1 к многим    | movie     | movie_direction |
|   1 к многим    | director  | movie_direction |
| многие к многим | director  | movie           |

