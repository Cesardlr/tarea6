# Tarea 6: Comparación de Rendimiento Redis vs MariaDB

Esta aplicación de consola en Python compara el rendimiento entre Redis y MariaDB durante operaciones de registro y autenticación de usuarios.

## 📂 Estructura del Proyecto

```
/tarea6/
  main.py                # Código principal de comparación
  requirements.txt       # Dependencias Python
  README.md              # Este archivo
```

## 📦 Dependencias

El archivo `requirements.txt` incluye:

- Flask==2.3.3
- flask-mysqldb==1.0.1
- redis==5.0.1
- bcrypt==4.0.1

## 🧰 Requisitos Previos

### 1. MariaDB

- **Base de datos**: `Libros`
- **Usuario**: `root`
- **Password**: `666`
- **Tabla Users**:

```sql
CREATE TABLE Users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL
);
```

### 2. Redis

Ejecutar Redis localmente:

```bash
redis-server
```

Verificar conexión:

```bash
redis-cli ping
```

Debe responder `PONG`.

## ⚙️ Instalación y Ejecución

### 1. Crear entorno virtual

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar la aplicación

```bash
python main.py
```

## 🖥️ Uso de la Aplicación

Al ejecutar la aplicación, verás un menú interactivo:

```
============================================================
INICIANDO SISTEMA DE COMPARACIÓN Redis vs MariaDB
============================================================
¿Por qué Redis es más rápido que MariaDB?
• Redis almacena datos en RAM (memoria)
• MariaDB escribe en disco con overhead de SQL y ACID
• Redis usa estructuras de datos optimizadas
• MariaDB tiene más overhead de transacciones
============================================================

📋 MENÚ PRINCIPAL
1. Registrar nuevo usuario
2. Iniciar sesión (autenticar usuario)
3. Salir
```

### Opciones del Menú

1. **Registrar nuevo usuario**: Crea un usuario en ambos sistemas y muestra los tiempos de inserción
2. **Iniciar sesión**: Autentica un usuario en ambos sistemas y muestra los tiempos de lectura
3. **Salir**: Termina la aplicación

## 📊 Ejemplo de Salida

```
============================================================
COMPARACIÓN DE RENDIMIENTO - REGISTRO
============================================================
Redis:    0.1234 ms
MariaDB:  0.6341 ms
Redis es 5.14x más rápido que MariaDB
============================================================
```

## 🔧 Características Técnicas

### Redis

- Usa **Hashes** para almacenar datos de usuario
- Estructura: `user:{username}` con campos `username`, `password_hash`, `created_at`
- Almacenamiento en RAM para máximo rendimiento

### MariaDB

- Tabla `Users` con campos `id`, `username`, `password_hash`
- Transacciones ACID completas
- Persistencia en disco

### Seguridad

- Contraseñas hasheadas con **bcrypt**
- Verificación segura de credenciales
- Manejo de errores robusto

## 🧪 Flujo de Prueba

1. Inicia **Redis** y **MariaDB**
2. Ejecuta `python main.py`
3. Selecciona opción `1` → Registra un usuario → Observa tiempos de inserción
4. Selecciona opción `2` → Inicia sesión → Observa tiempos de autenticación
5. Compara los resultados mostrados

## ⚡ ¿Por qué Redis es más rápido?

1. **Almacenamiento en RAM**: Acceso directo a memoria vs acceso a disco
2. **Sin overhead de SQL**: Estructuras de datos nativas vs parsing de consultas
3. **Sin transacciones ACID**: Menos overhead de consistencia
4. **Estructuras optimizadas**: Hashes, sets, listas vs tablas relacionales
5. **Menos capas**: Acceso directo vs múltiples capas de abstracción

## 🧼 Solución de Problemas

### Errores Comunes

- **ConnectionError Redis**: Asegúrate de que Redis esté ejecutándose (`redis-server`)
- **Error MariaDB**: Verifica que la base de datos `Libros` y la tabla `Users` existan
- **Error de dependencias**: Ejecuta `pip install -r requirements.txt`
- **Error de conexión**: Verifica que los hosts sean `localhost` y los puertos correctos

### Verificaciones

```bash
# Verificar Redis
redis-cli ping

# Verificar MariaDB
mysql -u libros_user -p666 -e "USE Libros; SHOW TABLES;"
```

## 📈 Métricas de Rendimiento

La aplicación mide y compara:

- **Tiempo de inserción**: Registro de nuevos usuarios
- **Tiempo de lectura**: Autenticación de usuarios existentes
- **Factor de diferencia**: Cuántas veces más rápido es un sistema vs el otro

## 🎯 Objetivos de la Tarea

- ✅ Comparación de rendimiento entre Redis y MariaDB
- ✅ Implementación de registro y autenticación
- ✅ Uso de Hashes en Redis
- ✅ Medición precisa de tiempos de ejecución
- ✅ Interfaz de consola interactiva
- ✅ Explicación técnica de las diferencias de rendimiento
