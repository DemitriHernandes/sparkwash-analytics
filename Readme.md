# 📊 Proyecto Sparkwash - Análisis de Datos End-to-End

## 📌 Contexto

Como solución inicial, se desarrolló un sistema de registro en Google Sheets con entrada de datos desde AppSheet para el control operacional de servicios y comisiones.

El presente proyecto toma esta planilla como fuente de datos y evoluciona la solución hacia un modelo completo de Business Intelligence, aplicando arquitectura de datos, modelado dimensional y análisis estadístico.

---

## 🎯 Objetivo

Responder a una problemática de negocio real:

¿Cuál es la división correcta de las comisiones neta de cada empleado?

¿Existe diferencia en el valor generado entre servicios realizados por 1 o 2 empleados?

Y transformar datos operacionales en información analítica para la toma de decisiones.

---

## 🏗️ Arquitectura de Datos

El proyecto sigue una arquitectura tipo **Medallion**:

- **Bronze** → datos crudos (staging)  
- **Silver** → limpieza, tipado y estandarización  
- **Gold** → modelo dimensional orientado al análisis  

### 🔹 Capa Silver (transformación)
- Eliminación de columnas sin valor analítico 
- Limpieza de registros cancelados
- Estandarización de nomenclatura y tipos de datos  
- Normalización de nombres de columnas 

---

## 🧩 Modelado Dimensional (Kimball)

Se implementó un modelo estrella:

- **Tabla de hechos**: `fact_servicios`  
- **Dimensiones**:
  - tiempo  
  - centro  
  - tipo de servicio  
  - empleado  
- **Bridge table** para relación muchos-a-muchos (servicio ↔ empleados)

Se utilizó:
- surrogate key (`servicio_sk`)
- natural key (`albaran_id`) como atributo degenerado

---

## ⚙️ Tecnologías utilizadas

- Microsoft SQL Server  
- Microsoft SQL Server management studio
- Power BI (DAX + visualización)  
- Python (análisis estadístico)  
- Google Sheets / AppSheet  

---

## ⚙️ Archivos SQL y Python

- Los archivos utilizados para manipulación de los datos em management studio
están en la carpeta /SQL 
- Los archvios utilizados para creación de gráficos em Power BI en Python están
en la carpeta /Python

---

## 📂 Estructura del proyecto

---

## 📊 Análisis y Visualización

El análisis se estructura en 5 niveles:

### 1. Resumen Ejecutivo
- Facturación total  
- Total de servicios  
- Ticket medio

---

### 2. Análisis de Servicio
- Ingresos por tipo de servicio  
- Comparación por turno

---

### 3. Rendimiento por Empleado
- Comisión total  
- Servicios realizados  
- Contribución individual

---

### 4. Análisis Temporal
- Tendencias de facturación  
- Días más productivos  
- Estacionalidad  

---

### 5. Análisis Estadístico (diferencial del proyecto)

Se aplicaron múltiples enfoques:

- t-test (paramétrico)  
- Mann-Whitney U (no paramétrico)  

También se analizaron:

- distribución de datos  
- outliers (IQR) 
- asimetría 

---

## 🔍 Hallazgos

- La distribución de precios presenta **asimetría con cola a la derecha**  
- Existen **outliers asociados a servicios de mayor tamaño**  
- El test t tradicional no detecta diferencias significativas  
- El test Mann-Whitney muestra evidencia de que:

- Los serviciois realizados por 2 empleados tiende a generar mayor valor

- La diferencia está concentrada en valores altos (no uniforme)

---

## 💡 Insights de negocio

- Los servicios de mayor valor requieren más empleados  
- La diferencia no está en el promedio general, sino en casos específicos  
- La asignación de recursos debe considerar el tipo de servicio  

---

## 🚀 Conclusión

Este proyecto demuestra un flujo completo de datos:

➡️ Problema operacional real  
➡️ Modelado de datos (Kimball + Medallion)  
➡️ Transformación y limpieza  
➡️ Análisis estadístico  
➡️ Generación de insights accionables  

---

## 🔐 Anonimización de datos

Para preservar la confidencialidad:

- Nombres de empresa, empleados y centros modificados  
- Valores transformados mediante un factor constante  
- Identificadores alterados  

Se mantuvieron las propiedades estadísticas para garantizar la validez del análisis.

---

## 📌 Autor

Demitri Hernandes