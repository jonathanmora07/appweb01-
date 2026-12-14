# Instrucciones para el proyecto. 
## Aplicacion web con python - Flask - Booststrap - PostgreSQL

### Dependencias a usar y bibliotecas.
Utilizar archivo requirements.txt 
Utilizar bibliotecas como:
blinker==1.9.0
click==8.5.0
dotenv==0.9.9
Flask==3.1.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.4
psycopg==3.3.9
psycopg-binary==3.3.9
python-dotenv==1.2.4
typing_extensions==4.16.0
tzdata==2026.6
Werkzeug==3.1.9

# Fase 1 del proyecto.
La creación del proyecto fue echa o mejor dicho fue realizada en proyecto ya existente, solo se ha adaptado para poder trabajar las especificaciones solicitadas. para hacer esto, se utilizo lo siguiente: "Te doy contexto de lo que necesito: Crea templates/base.html con Bootstrap 4.6 por CDN (CSS y JS). Debe incluir: una navbar
responsiva con la marca "Mi Empresa" y los enlaces Home, Servicios, Contacto y
Productos; a la derecha, si existe session['nickname'] muestra el nombre del usuario y un
botón "Cerrar sesión" que lleva a /logout, y si no existe muestra un botón "Iniciar sesión"
que lleva a /. Debajo de la navbar, una zona que muestre los mensajes flash como alertas de Bootstrap según su categoría (success, danger, info, warning). Después un
container con un bloque de contenido y un bloque de título. Luego modifica index.html,
servicios.html, contactos.html, productos.html y errorbd.html para que hereden de
base.html. Dame cada archivo completo. 
## Fase 2 del proyecto. 
(2A)	"Analiza mi clase ConexionBD y mi server.py. Explícame qué le falta a la clase para ejecutar procedimientos que modifican datos con psycopg 3 (commit/rollback) y capturar mensajes RAISE NOTICE. Revisa si server.py deja conexiones abiertas y dame la clase modificada sin quitar los métodos existentes."	Agregamos los métodos confirmar(), deshacer() y el manejador add_notice_handler para guardar los avisos RAISE NOTICE en ConexionBD. Además, en la ruta /conectar_bd de server.py guardamos la conexión en una variable para llamar a bd.desconectar() y evitar fugas de conexión.	Que psycopg 3 trabaja con transacciones explícitas (sin commit() no se guardan los cambios en PostgreSQL) y que los mensajes RAISE NOTICE de los procedimientos almacenados deben capturarse mediante un callback.
2 (2B y 2C)	"Crea modelo/dao/producto_dao.py con la clase ProductoDAO usando ConexionBD para llamar a fn_consultar_productos, fn_buscar_producto, sp_insertar_producto, sp_modificar_producto y sp_eliminar_producto, devolviendo los avisos NOTICE y limpiando espacios. Luego crea prueba_dao.py para probar el CRUD completo en consola."	Convertimos explícitamente el parámetro precio a Decimal y con casteo ::numeric::money en SQL para que PostgreSQL aceptara el tipo money, y aplicamos .strip() en _limpiar_fila() para eliminar los espacios sobrantes de las columnas char(6) y char(10).	Cómo separar la lógica de acceso a datos mediante el patrón DAO, asegurar el cierre de conexiones usando bloques try...finally y manejar tipos estrictos de PostgreSQL (money y char) desde Python. 
### Fase 3 del proyecto. 
app.secret_key (os.environ.get("SECRET_KEY", "clave_respaldo_desarrollo"))	Si el archivo .env no se carga o falta la variable SECRET_KEY, Flask usará una clave predecible escrita en el código fuente, lo que permitiría falsificar cookies de sesión (session['nickname']).	Validar al arrancar server.py que SECRET_KEY exista en os.environ y lanzar un RuntimeError si está vacía en lugar de usar un texto fijo en el código. 
#### Fase 4 del proyecto. 
4. Falta protección contra CSRF (Cross-Site Request Forgery) en formularios POST	Un sitio externo malicioso podría engañar a un usuario con sesión activa para enviar un formulario oculto a /productos/eliminar/<clave> o /productos/nuevo sin su consentimiento.	Integrar Flask-WTF (CSRFProtect) e incluir {{ csrf_token() }} dentro de los formularios de login, alta, edición y eliminación. 
##### Fase 5 del proyecto 
5. Los modales de edición y eliminación en productos.html se renderizan dentro de <tbody>.	 Aunque Bootstrap puede ocultarlos visualmente, colocar elementos <div class="modal"> directamente dentro de <tbody> produce HTML con una estructura inválida y puede ocasionar problemas de renderizado, accesibilidad o compatibilidad entre navegadores.	Mover cada modal fuera de <table> y <tbody>, después del contenedor table-responsive. Mantener dentro del modal el formulario POST asociado al producto y un campo oculto con su clave.

##### Fase 6 del proyecto
6. Integración final de la aplicación web con PostgreSQL.	El proyecto se encuentra conectado a PostgreSQL mediante psycopg 3 y las credenciales configuradas en el archivo .env. El inicio de sesión valida al usuario en la función fn_validar_usuario, las rutas protegidas comprueban la sesión activa y el catálogo consulta, agrega, modifica y elimina productos mediante los DAO y los procedimientos almacenados de la base de datos.	Se corrigieron las rutas y importaciones, se cerraron las conexiones de forma segura, se habilitaron mensajes flash y acciones POST, y se aplicó un diseño uniforme en blanco y negro con campos de texto y botones negros sobre fondo blanco. Se verificó que /login responda correctamente, /productos esté protegido y PostgreSQL aceptara una conexión de prueba.