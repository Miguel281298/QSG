# Desarrollo de Software Administrativo para Quetza Sport Gym.

GymControl es un sistema de escritorio desarrollado en Python utilizando PyQt6 para la interfaz gráfica y SQLite como base de datos local.

Está diseñado para administrar de forma eficiente la operación diaria de un gimnasio, incluyendo gestión de clientes, control de membresías, inventario, registro de ventas y generación de cortes mensuales.

El sistema está pensado para gimnasios pequeños y medianos que buscan organizar su operación sin necesidad de soluciones en la nube o servidores externos.

## 🚀 Funcionalidades Principales
### 👥 Gestión de Clientes
- Registro de nuevos clientes
- Clasificación por tipo:
  - General
  - Estudiante
  - Miembro Quetzal
    -  Padre de familia
    -  Deportista / Estudiante
- Configuración de precios por tipo de cliente
- Fecha de inscripción
- Control de fecha de último pago
- Marcado automático de clientes con membresía vencida
- Historial completo de pagos

## 💰 Registro de Ventas y Pagos
Permite registrar distintos tipos de ingresos:
- Pago por visita
- Pago semanal
- Pago mensual
- Venta de suplementos y bebidas
Cada venta incluye:
- Fecha
- Producto
- Piezas
- Monto

## 📦 Control de Inventario
- Registro de productos (suplementos, bebidas, etc.)
- Precio configurable
- Control de stock disponible
- Validación para evitar ventas con stock insuficiente
- Actualización automática del inventario al realizar una venta

El sistema impide vender más artículos de los disponibles, garantizando control real del inventario.

## 🔐 Sistema de Usuarios y Roles
Opcionalmente incluye:
Login de acceso
Roles:
- Administrador
- Empleado
Permisos del administrador:
- Alta, baja y modificación de productos
- Configuración de precios
- Gestión de empleados
- Generación de cortes
Permisos del empleado:
- Registro de ventas
- Registro de pagos
- Consulta de clientes

## 📊 Corte Mensual
- Generación de reporte mensual en formato Excel (.xlsx) o CSV
- Listado completo de ventas del mes:
  - Listado por miembresias
  - Listado por productos    
- Sumatoria total de ingresos
- Marcado de ventas como “cerradas” (sin eliminar registros)
- Posibilidad de envío por correo electrónico
- Respaldo automático del archivo generado

El sistema mantiene el historial completo de transacciones para fines administrativos y contables.

## 🗄 Base de Datos
El sistema utiliza SQLite como motor de base de datos local.
Ventajas:
- No requiere servidor
- Portabilidad total
- Fácil respaldo
- Bajo consumo de recursos

La información se almacena en un archivo .db independiente del ejecutable.

## 📦 Generación de Ejecutable
El sistema puede compilarse a archivo ejecutable (.exe) mediante:

pyinstaller --onefile --windowed main.py

## 📈 Estado del Proyecto
En desarrollo.

Versión actual: 1.0 (Fase inicial)

## 👨‍💻 Autor
Desarrollado por: 

Miguel Angel Vázquez Ornelas