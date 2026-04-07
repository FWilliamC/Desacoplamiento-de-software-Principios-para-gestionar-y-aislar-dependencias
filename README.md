
# Proyecto 1:  "NutriUTP" 
**Desacoplamiento de software: Principios para gestionar y aislar dependencias.**

* **Materia:** Programación 4
* **Docente:** Alejandro Rodas Vásquez
* **Universidad:** Universidad Tecnológica de Pereira (UTP)
* **Fecha:** 13 de marzo de 2026

**Autores:**
* [Franco William Cuastumal]
  

---

##  Descripción del Proyecto
NutriUTP es un software diseñado para la cafetería estudiantil, encargado de administrar la entrega de almuerzos diarios, la gestión de un menú dinámico y el procesamiento de subsidios socioeconómicos. 

El reto principal resuelto en este proyecto es el **desacoplamiento**. El sistema está diseñado para que los futuros cambios en las reglas de negocio (como nuevos ingredientes o diferentes porcentajes de subsidio) no obliguen a reescribir el código base, garantizando un software fácil de mantener y evolucionar.

---

##  Principios de Diseño Aplicados

Para lograr el nivel de desacoplamiento requerido, se implementaron los siguientes principios:

### 1. Principio de Responsabilidad Única (SRP)
Cada clase tiene una sola razón para cambiar:
* `Plato`: Solo maneja la información de la comida.
* `MenuDia`: Solo gestiona qué platos están disponibles hoy.
* `Comensal`: Solo maneja el perfil del usuario y aísla la lógica matemática compleja (*scary math*) del cálculo de descuentos.
* `ProcesadorVenta`: Solo coordina la transacción, delegando el formato visual del recibo a métodos privados específicos.

### 2. Inyección de Dependencias
En la clase `ProcesadorVenta`, el método `generar_tiquete(comensal, plato)` no instancia (no crea) objetos internamente. Recibe a los colaboradores `Estudiante` y `Plato` desde el exterior. Esto permite que el procesador de pagos funcione con cualquier objeto sin importar cómo fue creado, manteniendo el sistema **ligeramente acoplado**.

### 3. Encapsulamiento y Ocultación de Información
Se protegieron los datos internos de las clases para depender de su comportamiento y no de su estructura.
* La clase `MenuDia` oculta la lista de platos tras el atributo protegido `_opciones`.
* Para acceder al valor de un plato, se invoca el método `precio()` en lugar de acceder directamente a la variable `_precio_base`.

### 4. Aislamiento de Sistemas Externos
Se creó el método `validar_pago()` dentro del procesador de ventas como un *wrapper* (envoltorio). Si en el futuro la UTP cambia su API o sistema de tesorería, la lógica central de la cafetería no se verá afectada.

---

##  Cómo ejecutar el proyecto

1. Clona este repositorio en tu máquina local.
2. Asegúrate de tener Python 3.x instalado.
3. Ejecuta el archivo principal desde la terminal:
   ```bash
   


