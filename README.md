# Proyecto 1: "NutriUTP" 
**Desacoplamiento de software: Principios para gestionar y aislar dependencias.**

* **Materia:** Programación 4
* **Docente:** Alejandro Rodas Vásquez
* **Universidad:** Universidad Tecnológica de Pereira (UTP)
* **Fecha:** 13 de marzo de 2026
* **Estudiante:** Franco William Cuastimal 

---

##  ¿De qué trata este proyecto?

Para este primer reto, desarrollé NutriUTP, un sistema para la cafetería de la universidad que organiza los almuerzos diarios, maneja un menú que cambia cada día (siempre con una opción vegetariana) y calcula los subsidios socioeconómicos. 

El verdadero objetivo de este diseño no era solo hacer que funcionara, sino lograr un buen **desacoplamiento**. Diseñé el sistema pensando en el futuro: si el día de mañana la universidad cambia las reglas de los subsidios o los ingredientes de un plato, no tendré que reescribir todo el código base. Todo está aislado para que el software sea fácil de mantener y evolucionar.

---

##  ¿Cómo apliqué los principios de diseño?

Para cumplir con los requerimientos del proyecto y lograr que el código fuera realmente mantenible, apliqué estos conceptos:

### 1. Principio de Responsabilidad Única (SRP)
Me aseguré de que cada clase tuviera una sola razón para cambiar, dándole un único trabajo a cada una:
* `Plato`: Se encarga exclusivamente de la información de la comida.
* `MenuDia`: Su único trabajo es organizar la oferta gastronómica de la fecha.
* `Comensal`: Administra el perfil del usuario. Aquí decidí aislar toda la lógica matemática de los descuentos (esa "scary math") para evitar que esos cálculos contaminen a otras clases.
* `ProcesadorVenta`: Solo coordina el pago y la generación del tiquete, delegando la parte visual (cómo se ve el recibo) a métodos privados.

### 2. Inyección de Dependencias
En mi clase `ProcesadorVenta`, el método `generar_tiquete` no crea a los estudiantes ni a los platos internamente. En su lugar, los recibe ya instanciados como colaboradores externos. Esto permite que mi procesador de pagos quede **ligeramente acoplado**: funciona perfectamente con cualquier objeto que entienda los mensajes de precio y descuento, sin importar cómo fue creado.

### 3. Encapsulamiento y Ocultación de Información
Protegí los datos internos para que el sistema dependa del comportamiento de las clases y no de cómo guardé la información. Por ejemplo, en `MenuDia`, la lista de platos está oculta bajo el atributo protegido `_opciones`. Además, para obtener el valor de un plato, el sistema invoca el método `precio()` en lugar de leer variables directamente.

### 4. Aislamiento de Sistemas Externos
Añadí un método `validar_pago()` que funciona como un escudo (*wrapper*). Si en el futuro la tesorería de la UTP cambia su sistema o su forma de validar pagos, solo tendré que modificar ese método en específico, dejando la lógica central de la cafetería totalmente intacta.

---

##  ¿Cómo ejecutar el proyecto?

Si quieres ver el sistema en acción:

1. Clona este repositorio en tu equipo local.
2. Asegúrate de tener Python 3.x instalado.
3. Ejecuta el archivo principal desde tu terminal:
   ```bash
   (https://github.com/FWilliamC/Desacoplamiento-de-software-Principios-para-gestionar-y-aislar-dependencias/blob/main/ProyectoIprograIV.py)
