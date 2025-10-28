# Sistema de Inicio de Sesión y Registro con Flask y MySQL

## 🎯 Objetivos de la Actividad

- ✅ Crear una aplicación que requiera inicio de sesión y registro
- ✅ Practicar la conexión de una aplicación Flask a una base de datos MySQL
- ✅ Familiarizarse con la lógica necesaria para validar el registro de un usuario
- ✅ Familiarizarse con la lógica necesaria para validar el inicio de sesión
- ✅ Generar el cierre de sesión de un usuario en una aplicación
- ✅ Practicar el uso de sesiones

## 🚀 Características Implementadas

### Registro de Usuario
- **Campos requeridos:**
  - Nombre (solo letras, mínimo 2 caracteres)
  - Apellido (solo letras, mínimo 2 caracteres)
  - Email (formato válido, único en la base de datos)
  - Contraseña (mínimo 8 caracteres, al menos un número y una mayúscula)
  - Confirmación de contraseña
  - Fecha de nacimiento (mayor de 18 años)
  - Género (select con opciones)
  - Aceptación de términos y condiciones

### Inicio de Sesión
- Validación de email y contraseña
- Verificación contra la base de datos
- Creación de sesión segura

### Seguridad
- Hash de contraseñas con Werkzeug
- Validación de sesiones
- Protección de rutas privadas
- Validaciones del lado del servidor

### Bonus Implementados
- 🥈 **Bonus de Plata:** Contraseña debe contener al menos un número y una mayúscula
- 🥇 **Bonus de Oro:** Campos adicionales (fecha de nacimiento, género, términos)

## 🛠️ Requisitos Previos

- Python 3.8 o superior
- MySQL Server
- pip (gestor de paquetes de Python)

## 📦 Instalación

### 1. Clonar o descargar el proyecto
```bash
cd Inicio_de_sesion_y_registro
```

### 2. Crear entorno virtual (recomendado)
```bash
python -m venv venv
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar la base de datos
Edita el archivo `config.env` con tus credenciales de MySQL:
```env
MYSQL_HOST=localhost
MYSQL_USER=tu_usuario
MYSQL_PASSWORD=tu_contraseña
MYSQL_DB=flask_login_db
SECRET_KEY=tu_clave_secreta_muy_segura_aqui
```

### 5. Crear la base de datos
```bash
python setup_database.py
```

### 6. Ejecutar la aplicación
```bash
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

## 🗄️ Estructura de la Base de Datos

La tabla `usuarios` contiene:
- `id`: Identificador único (AUTO_INCREMENT)
- `nombre`: Nombre del usuario
- `apellido`: Apellido del usuario
- `email`: Email único del usuario
- `password_hash`: Hash de la contraseña
- `fecha_nacimiento`: Fecha de nacimiento
- `genero`: Género (masculino/femenino/otro)
- `acepta_terminos`: Aceptación de términos
- `fecha_registro`: Timestamp de registro

## 🔐 Funcionalidades de Seguridad

### Validaciones del Lado del Servidor
- **Nombre/Apellido:** Solo letras, mínimo 2 caracteres
- **Email:** Formato válido, único en la base de datos
- **Contraseña:** Mínimo 8 caracteres, número + mayúscula
- **Edad:** Mayor de 18 años
- **Género:** Opciones predefinidas
- **Términos:** Debe aceptar para continuar

### Gestión de Sesiones
- Almacenamiento seguro del ID de usuario
- Verificación de autenticación en rutas protegidas
- Cierre de sesión con limpieza completa

## 🎨 Características de la Interfaz

- **Diseño Responsivo:** Funciona en dispositivos móviles y de escritorio
- **Validación en Tiempo Real:** Feedback visual para requisitos de contraseña
- **Mensajes Flash:** Notificaciones de éxito y error
- **Animaciones CSS:** Transiciones suaves y efectos visuales
- **Iconos FontAwesome:** Interfaz moderna y atractiva

## 📱 Rutas de la Aplicación

- `/` - Página principal con formularios de registro e inicio de sesión
- `/registro` - Procesamiento del formulario de registro (POST)
- `/login` - Procesamiento del inicio de sesión (POST)
- `/exito` - Página de bienvenida (requiere autenticación)
- `/logout` - Cierre de sesión

## 🧪 Pruebas

### Casos de Prueba para Registro
1. **Registro exitoso:** Datos válidos completos
2. **Nombre inválido:** Menos de 2 caracteres o números
3. **Email inválido:** Formato incorrecto
4. **Contraseña débil:** Sin números o mayúsculas
5. **Contraseñas no coinciden:** Diferentes valores
6. **Usuario menor de edad:** Fecha de nacimiento reciente
7. **Email duplicado:** Ya existe en la base de datos

### Casos de Prueba para Login
1. **Login exitoso:** Credenciales correctas
2. **Email inexistente:** Usuario no registrado
3. **Contraseña incorrecta:** Email válido, contraseña errónea
4. **Campos vacíos:** Validación de formulario

## 🔧 Personalización

### Agregar Nuevos Campos
Para agregar campos adicionales al registro:

1. **Modificar la base de datos:**
   ```sql
   ALTER TABLE usuarios ADD COLUMN nuevo_campo VARCHAR(100);
   ```

2. **Actualizar `app.py`:**
   - Agregar validación en la función `registro()`
   - Incluir el campo en la consulta INSERT

3. **Actualizar `index.html`:**
   - Agregar el campo en el formulario
   - Incluir validación JavaScript si es necesario

### Cambiar Estilos
Los estilos están en CSS personalizado dentro de cada plantilla HTML. Puedes modificar:
- Colores del tema
- Tipografías
- Animaciones
- Layout responsivo

## 🚨 Solución de Problemas

### Error de Conexión a MySQL
- Verificar que MySQL esté ejecutándose
- Confirmar credenciales en `config.env`
- Verificar que el usuario tenga permisos para crear bases de datos

### Error de Módulos
- Asegurar que el entorno virtual esté activado
- Verificar que todas las dependencias estén instaladas
- Revisar versiones de Python y Flask

### Problemas de Sesión
- Verificar que `SECRET_KEY` esté configurada
- Limpiar cookies del navegador
- Verificar configuración de sesiones en Flask

## 📚 Recursos Adicionales

- [Documentación de Flask](https://flask.palletsprojects.com/)
- [Flask-MySQLdb](https://flask-mysqldb.readthedocs.io/)
- [Werkzeug Security](https://werkzeug.palletsprojects.com/en/2.0.x/security/)
- [Bootstrap 5](https://getbootstrap.com/docs/5.0/)

## 👥 Contribuciones

Este proyecto es parte de una actividad de aprendizaje. Las mejoras y sugerencias son bienvenidas.

## 📄 Licencia

Este proyecto es para fines educativos.

---

**¡Disfruta aprendiendo sobre autenticación web con Flask y MySQL!** 🎉