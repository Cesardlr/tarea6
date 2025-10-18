#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tarea 6: Comparación de Rendimiento Redis vs MariaDB
Sistema de registro y autenticación de usuarios
"""

import time
import hashlib
import redis
import pymysql

# Configuración de MariaDB
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Cesar8615',
    'database': 'Libros',
    'charset': 'utf8mb4'
}

# Configuración de Redis
redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def conectar_redis():
    """Verificar conexión a Redis"""
    try:
        redis_client.ping()
        print("✅ Conexión a Redis establecida correctamente")
        return True
    except redis.ConnectionError:
        print("❌ Error: No se pudo conectar a Redis. Asegúrate de que esté ejecutándose.")
        return False

def conectar_mariadb():
    """Verificar conexión a MariaDB"""
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        cursor.close()
        connection.close()
        print("✅ Conexión a MariaDB establecida correctamente")
        return True
    except Exception as e:
        print(f"❌ Error: No se pudo conectar a MariaDB: {e}")
        return False

def hash_password(password):
    """Generar hash de contraseña usando SHA-256"""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(password, hashed):
    """Verificar contraseña contra hash"""
    return hashlib.sha256(password.encode('utf-8')).hexdigest() == hashed

def registrar_usuario_redis(username, password):
    """Registrar usuario en Redis usando Hash"""
    start_time = time.time()
    
    try:
        # Verificar si el usuario ya existe
        if redis_client.hexists(f"user:{username}", "username"):
            return False, "El usuario ya existe"
        
        # Crear hash del usuario con sus datos
        password_hash = hash_password(password)
        user_data = {
            "username": username,
            "password_hash": password_hash,
            "created_at": str(int(time.time()))
        }
        
        # Guardar en Redis usando HSET
        redis_client.hset(f"user:{username}", mapping=user_data)
        
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000  # Convertir a milisegundos
        
        return True, execution_time
        
    except Exception as e:
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000
        return False, f"Error en Redis: {e}"

def registrar_usuario_mariadb(username, password):
    """Registrar usuario en MariaDB"""
    start_time = time.time()
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        # Verificar si el usuario ya existe
        cursor.execute("SELECT id FROM Users WHERE username = %s", (username,))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return False, "El usuario ya existe"
        
        # Crear hash de la contraseña
        password_hash = hash_password(password)
        
        # Insertar usuario en la base de datos
        cursor.execute(
            "INSERT INTO Users (username, password_hash) VALUES (%s, %s)",
            (username, password_hash)
        )
        connection.commit()
        
        cursor.close()
        connection.close()
        
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000  # Convertir a milisegundos
        
        return True, execution_time
        
    except Exception as e:
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000
        return False, f"Error en MariaDB: {e}"

def autenticar_usuario_redis(username, password):
    """Autenticar usuario en Redis"""
    start_time = time.time()
    
    try:
        # Obtener datos del usuario desde Redis
        user_data = redis_client.hgetall(f"user:{username}")
        
        if not user_data:
            return False, "Usuario no encontrado"
        
        # Verificar contraseña
        if verify_password(password, user_data["password_hash"]):
            end_time = time.time()
            execution_time = (end_time - start_time) * 1000
            return True, execution_time
        else:
            return False, "Contraseña incorrecta"
            
    except Exception as e:
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000
        return False, f"Error en Redis: {e}"

def autenticar_usuario_mariadb(username, password):
    """Autenticar usuario en MariaDB"""
    start_time = time.time()
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        # Buscar usuario en la base de datos
        cursor.execute(
            "SELECT password_hash FROM Users WHERE username = %s",
            (username,)
        )
        result = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if not result:
            return False, "Usuario no encontrado"
        
        # Verificar contraseña
        if verify_password(password, result[0]):
            end_time = time.time()
            execution_time = (end_time - start_time) * 1000
            return True, execution_time
        else:
            return False, "Contraseña incorrecta"
            
    except Exception as e:
        end_time = time.time()
        execution_time = (end_time - start_time) * 1000
        return False, f"Error en MariaDB: {e}"

def mostrar_comparacion(redis_time, mariadb_time, operacion):
    """Mostrar comparación de rendimiento"""
    print(f"\n{'='*60}")
    print(f"COMPARACIÓN DE RENDIMIENTO - {operacion.upper()}")
    print(f"{'='*60}")
    print(f"Redis:    {redis_time:.4f} ms")
    print(f"MariaDB:  {mariadb_time:.4f} ms")
    
    if redis_time < mariadb_time:
        factor = mariadb_time / redis_time
        print(f"Redis es {factor:.2f}x más rápido que MariaDB")
    else:
        factor = redis_time / mariadb_time
        print(f"MariaDB es {factor:.2f}x más rápido que Redis")
    
    print(f"{'='*60}")

def menu_principal():
    """Menú principal de la aplicación"""
    print("\n" + "="*60)
    print("INICIANDO SISTEMA DE COMPARACIÓN Redis vs MariaDB")
    print("="*60)
    print("¿Por qué Redis es más rápido que MariaDB?")
    print("• Redis almacena datos en RAM (memoria)")
    print("• MariaDB escribe en disco con overhead de SQL y ACID")
    print("• Redis usa estructuras de datos optimizadas")
    print("• MariaDB tiene más overhead de transacciones")
    print("="*60)
    
    while True:
        print("\n📋 MENÚ PRINCIPAL")
        print("1. Registrar nuevo usuario")
        print("2. Iniciar sesión (autenticar usuario)")
        print("3. Salir")
        
        opcion = input("\nSelecciona una opción (1-3): ").strip()
        
        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            autenticar_usuario()
        elif opcion == "3":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Por favor, selecciona 1, 2 o 3.")

def registrar_usuario():
    """Función para registrar un nuevo usuario"""
    print("\n" + "="*40)
    print("REGISTRO DE NUEVO USUARIO")
    print("="*40)
    
    username = input("Ingresa el nombre de usuario: ").strip()
    if not username:
        print("❌ El nombre de usuario no puede estar vacío.")
        return
    
    password = input("Ingresa la contraseña: ").strip()
    if not password:
        print("❌ La contraseña no puede estar vacía.")
        return
    
    print("\n🔄 Registrando usuario...")
    
    # Registrar en Redis
    success_redis, result_redis = registrar_usuario_redis(username, password)
    if not success_redis:
        print(f"❌ Error en Redis: {result_redis}")
        return
    
    # Registrar en MariaDB
    success_mariadb, result_mariadb = registrar_usuario_mariadb(username, password)
    if not success_mariadb:
        print(f"❌ Error en MariaDB: {result_mariadb}")
        return
    
    # Mostrar comparación
    mostrar_comparacion(result_redis, result_mariadb, "REGISTRO")
    print(f"\n✅ Usuario '{username}' registrado exitosamente en ambos sistemas")

def autenticar_usuario():
    """Función para autenticar un usuario"""
    print("\n" + "="*40)
    print("INICIO DE SESIÓN")
    print("="*40)
    
    username = input("Ingresa el nombre de usuario: ").strip()
    if not username:
        print("❌ El nombre de usuario no puede estar vacío.")
        return
    
    password = input("Ingresa la contraseña: ").strip()
    if not password:
        print("❌ La contraseña no puede estar vacía.")
        return
    
    print("\n🔄 Autenticando usuario...")
    
    # Autenticar en Redis
    success_redis, result_redis = autenticar_usuario_redis(username, password)
    if not success_redis:
        print(f"❌ Error en Redis: {result_redis}")
        return
    
    # Autenticar en MariaDB
    success_mariadb, result_mariadb = autenticar_usuario_mariadb(username, password)
    if not success_mariadb:
        print(f"❌ Error en MariaDB: {result_mariadb}")
        return
    
    # Mostrar comparación
    mostrar_comparacion(result_redis, result_mariadb, "AUTENTICACIÓN")
    print(f"\n✅ Usuario '{username}' autenticado exitosamente en ambos sistemas")

def main():
    """Función principal"""
    print("🚀 Iniciando aplicación de comparación Redis vs MariaDB...")
    
    # Verificar conexiones
    if not conectar_redis():
        return
    
    if not conectar_mariadb():
        return
    
    # Iniciar menú principal
    menu_principal()

if __name__ == "__main__":
    main()
