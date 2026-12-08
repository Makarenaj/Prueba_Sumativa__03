# Tienda de Cómics

Taller final de TI3041 Programación Back End: tienda de cómics con cuentas de usuario, API REST pública, API privada con JWT y despliegue en internet.

**URL pública:** https://cliente1.pythonanywhere.com

**Integrantes:** Makarena Del Carmen Jelvez Maldonado y Fernando Antonio Nicolas Enrique Villagran Rivera.

## Ejecutar en local

```bash
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Luego abrir http://127.0.0.1:8000/. La base de datos (`db.sqlite3`) y las portadas (`media/`) vienen incluidas en el repositorio. En local `DEBUG` es `True` por defecto.

## Variables de entorno (servidor)

| Variable | Ejemplo | Para qué |
|---|---|---|
| `SECRET_KEY` | clave larga y aleatoria | Clave secreta (obligatoria con `DEBUG=False`) |
| `DEBUG` | `False` | Modo depuración |
| `ALLOWED_HOSTS` | `cliente1.pythonanywhere.com` | Dominio publicado (se suma a `localhost`) |
| `CSRF_TRUSTED_ORIGINS` | `https://cliente1.pythonanywhere.com` | Origen https para los formularios |

La clave secreta del servidor no está en el repositorio: se define en el archivo WSGI del servidor.

## Usuarios de prueba

| Usuario | Contraseña | Grupo | Staff | Superusuario |
|---|---|---|---|---|
| admin | Inacap.2026 | Ninguno | Sí | Sí |
| tienda | Inacap.2026 | Tienda | Sí | No |
| cliente1 | Inacap.2026 | Ninguno | No | No |
| cliente2 | Inacap.2026 | Ninguno | No | No |

`cliente1` y `cliente2` tienen al menos 2 reservas cada uno.

## Sitio

| Ruta | Descripción |
|---|---|
| `/` | Catálogo (búsqueda y filtro por editorial) |
| `/comic/<id>/` | Detalle y reserva (la reserva exige sesión) |
| `/registro/` | Crear cuenta (correo único) |
| `/login/` y `/logout/` | Iniciar y cerrar sesión |
| `/mis-reservas/` | Reservas de la cuenta con sesión |
| `/reserva/<código>/` | Comprobante (solo del dueño; el de otra cuenta responde 404) |
| `/admin/` | Panel de administración |

## API REST

Base: `https://cliente1.pythonanywhere.com/api/`. En los ejemplos, `URL` es esa dirección base del sitio y `<access>` es el token de acceso que entrega `/api/token/` (dura 30 minutos).

| Método | Ruta | Token | Qué hace | Ejemplo |
|---|---|---|---|---|
| POST | `/api/token/` | No | Entrega token de acceso y de renovación | `curl -X POST URL/api/token/ -H "Content-Type: application/json" -d '{"username":"cliente1","password":"Inacap.2026"}'` |
| POST | `/api/token/refresh/` | No | Renueva el token de acceso | `curl -X POST URL/api/token/refresh/ -H "Content-Type: application/json" -d '{"refresh":"<refresh>"}'` |
| GET | `/api/editoriales/` | No | Lista las editoriales | `curl URL/api/editoriales/` |
| GET | `/api/comics/` | No | Cómics disponibles; filtros `editorial` (id) y `buscar` (título), combinables | `curl "URL/api/comics/?editorial=2&buscar=batman"` |
| GET | `/api/comics/<id>/` | No | Detalle de un cómic disponible (404 si no existe o no está disponible) | `curl URL/api/comics/3/` |
| GET | `/api/reservas/` | Sí | Lista solo las reservas propias | `curl URL/api/reservas/ -H "Authorization: Bearer <access>"` |
| GET | `/api/reservas/<id>/` | Sí | Detalle de una reserva propia (una ajena responde 404) | `curl URL/api/reservas/1/ -H "Authorization: Bearer <access>"` |
| POST | `/api/reservas/` | Sí | Crea una reserva a nombre de la cuenta del token | `curl -X POST URL/api/reservas/ -H "Authorization: Bearer <access>" -H "Content-Type: application/json" -d '{"comic":3,"rut":"12.345.678-5","cantidad":1}'` |
| PATCH | `/api/comics/<id>/` | Sí, solo staff | Modifica `precio`, `stock` o `disponible` | `curl -X PATCH URL/api/comics/3/ -H "Authorization: Bearer <access>" -H "Content-Type: application/json" -d '{"stock":20}'` |

### Respuestas de error

- `401`: sin token o con token vencido.
- `403`: una cuenta sin permiso de staff intenta modificar un cómic.
- `404`: registro inexistente, no disponible (para el público) o de otra cuenta.
- `400`: datos inválidos al reservar (cantidad fuera de 1 a 3, RUT inválido, stock insuficiente, cómic agotado o no disponible), con un mensaje que explica el error.
- `405`: eliminar (`DELETE`) no está permitido en ninguna ruta, y las reservas no se modifican por la API.

El staff con token también ve y puede modificar los cómics no disponibles; el público solo ve los disponibles.
