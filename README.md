# Simulación de Cruce Semafórico utilizando el Algoritmo del Banquero

## Introducción

Este proyecto implementa una **simulación de un cruce de cuatro carriles controlado por semáforos**, utilizando conceptos de concurrencia y control de recursos inspirados en el **Algoritmo del Banquero** propuesto por Edsger W. Dijkstra.

El objetivo de la simulación es **gestionar el paso de vehículos por una intersección** evitando situaciones inseguras (como saturación de carriles o conflictos de paso), garantizando que el sistema siempre se mantenga dentro de límites seguros de circulación.

La simulación representa un cruce con:

* **4 carriles**
* **4 semáforos**
* **distribución aleatoria de vehículos**
* **control de límites máximos de tráfico**

---

# Estructura del cruce

La intersección está compuesta por **cuatro carriles**, divididos en dos orientaciones:

### Carriles horizontales

* **H_LR** → Horizontal izquierda → derecha
* **H_RL** → Horizontal derecha → izquierda

### Carriles verticales

* **V_TB** → Vertical arriba → abajo
* **V_BT** → Vertical abajo → arriba

Cada carril posee su **propio semáforo** que controla cuándo pueden avanzar los vehículos.

---

# Funcionamiento de los semáforos

El sistema trabaja mediante **fases de tráfico**.

## Fase horizontal

Durante esta fase:

* Los semáforos **H_LR** y **H_RL** están en **VERDE**
* Los semáforos **V_TB** y **V_BT** están en **ROJO**

En esta etapa los vehículos solo pueden circular en dirección **horizontal**.

El sistema permite el paso de **hasta 10 vehículos por ciclo**, distribuidos de forma aleatoria entre los dos carriles horizontales.

Ejemplo de distribución:

```
3 carros → H_LR
7 carros → H_RL
```

---

## Fase vertical

Durante esta fase:

* Los semáforos **V_TB** y **V_BT** están en **VERDE**
* Los semáforos **H_LR** y **H_RL** están en **ROJO**

En esta etapa los vehículos solo pueden circular en dirección **vertical**.

De igual forma, se permite el paso de **hasta 10 vehículos por ciclo**, distribuidos aleatoriamente entre los dos carriles verticales.

---

# Restricciones del sistema

Para evitar la saturación del cruce, se establecen los siguientes límites máximos:

```
Total de vehículos horizontales ≤ 50
Total de vehículos verticales ≤ 30
```

Esto significa que la suma de:

```
H_LR + H_RL ≤ 50
V_TB + V_BT ≤ 30
```

El sistema controla constantemente estos valores y **nunca permite que se superen**.

Si el número restante de vehículos permitidos es menor que 10, el sistema ajusta automáticamente el número de vehículos que pueden pasar.

Ejemplo:

```
Horizontal actual = 47
Límite = 50
Restante = 3
```

En ese caso solo se permiten **3 vehículos**.

---

# Uso de aleatoriedad

La simulación incorpora **aleatoriedad para determinar cuántos vehículos pasan por cada carril**.

Esto se realiza utilizando el módulo `random` de Python.

Por ejemplo, si en un ciclo pasan **10 vehículos horizontales**, el sistema genera una distribución aleatoria como:

```
H_LR = random entre 0 y 10
H_RL = 10 - H_LR
```

Esto permite obtener diferentes resultados en cada ejecución de la simulación.

---

# Registro de vehículos por carril

El programa mantiene un **registro completo del número de vehículos que han pasado por cada carril**.

Por ejemplo:

```
H_LR : 12
H_RL : 18
V_TB : 14
V_BT : 16
```

También se muestran los **totales por orientación**:

```
Horizontal: 30 / 50
Vertical: 30 / 30
```

Este monitoreo permite observar el comportamiento del sistema a lo largo de la simulación.

---

# Aplicación del Algoritmo del Banquero

El algoritmo del banquero se utiliza en sistemas operativos para **evitar interbloqueos (deadlocks)** controlando la asignación de recursos.

La idea principal es que **un recurso solo se concede si el sistema puede permanecer en un estado seguro**.

En esta simulación se utiliza una lógica equivalente:

## Recursos del sistema

El recurso controlado es la **capacidad máxima de tráfico del cruce**.

Se consideran dos tipos de recursos:

```
Recurso horizontal → capacidad máxima 50 vehículos
Recurso vertical → capacidad máxima 30 vehículos
```

---

## Asignación segura

Antes de permitir el paso de vehículos, el sistema calcula:

```
restante = máximo - vehículos_actuales
```

Luego verifica:

```
vehículos_a_pasar ≤ restante
```

Si la solicitud supera el límite, el sistema reduce automáticamente la cantidad de vehículos permitidos.

Esto garantiza que el sistema **nunca entre en un estado inseguro**, principio fundamental del algoritmo del banquero.

---

# Salida de la simulación

Durante la ejecución, el sistema imprime:

* Estado de cada semáforo
* Vehículos que pasaron en el ciclo
* Registro total por carril
* Totales horizontales y verticales

Ejemplo de salida:

```
FASE HORIZONTAL
Pasaron 3 carros por H_LR
Pasaron 7 carros por H_RL

Estado de semáforos
H_LR : VERDE
H_RL : VERDE
V_TB : ROJO
V_BT : ROJO

Registro de carros por carril
H_LR : 3
H_RL : 7
V_TB : 0
V_BT : 0

Totales
Horizontal: 10 / 50
Vertical: 0 / 30
```

---

# Finalización de la simulación

La simulación termina cuando se alcanzan ambos límites:

```
Horizontal = 50 vehículos
Vertical = 30 vehículos
```

En ese momento el programa muestra el mensaje:

```
Simulación terminada
```

---

# Requisitos

Para ejecutar el proyecto se requiere:

* **Python 3.8 o superior**

El programa utiliza únicamente librerías estándar de Python:

```
time
random
```

Por lo tanto **no es necesario instalar dependencias externas**.

---

# Estructura del proyecto

```
proyecto/
│
├── main.py
└── README.md
```

---

# Ejecución del programa

Para ejecutar la simulación, primero ubíquese en la carpeta del proyecto y ejecute el siguiente comando:

```
python main.py
```

El sistema iniciará la simulación del cruce y mostrará en la consola el estado de los semáforos y el flujo de vehículos.

---

# Conclusión

Este proyecto demuestra cómo conceptos de **gestión de recursos y control de concurrencia** pueden aplicarse para modelar un sistema de tráfico.

El uso de una lógica inspirada en el algoritmo del banquero permite garantizar que:

* el sistema nunca exceda sus límites de capacidad
* el tráfico se gestione de manera segura
* se eviten estados inválidos en la simulación

Además, la incorporación de **aleatoriedad y registro detallado de vehículos** permite observar diferentes comportamientos del sistema en cada ejecución.
