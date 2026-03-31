# API Spotify con Django REST Framework

## Descripcion
API REST desarrollada con Django y Django REST Framework que gestiona usuarios y sus preferencias musicales en SQLite e integra Spotify para consultar informacion del artista o la cancion favorita de cada usuario.

Actualmente las preferencias musicales se guardan como listas:
- varios artistas favoritos por usuario
- varias canciones favoritas por usuario

La documentacion interactiva se genera con `drf-spectacular` y se expone con Swagger UI.

## Estructura
- `backend/manage.py`: punto de entrada de Django para arrancar el servidor, ejecutar migraciones y lanzar tests.
- `backend/api_server/settings.py`: configuracion global del proyecto, DRF, Swagger, SQLite y carga de credenciales de Spotify.
- `backend/api_server/urls.py`: rutas principales del proyecto.
- `backend/api_server/views.py`: endpoint raiz `/` con informacion basica de la API.
- `backend/users/models.py`: modelo `User`.
- `backend/users/serializer.py`: validacion y serializacion de usuarios.
- `backend/users/views.py`: endpoints CRUD de usuarios.
- `backend/users/urls.py`: rutas de usuarios.
- `backend/music/models.py`: modelo `MusicPreference` asociado a cada usuario.
- `backend/music/serializer.py`: validacion, ejemplos de Swagger y serializers de respuestas de Spotify.
- `backend/music/views.py`: endpoints de preferencias y consultas a Spotify.
- `backend/music/urls.py`: rutas del modulo musical.
- `backend/music/services/spotify.py`: cliente hacia Spotify usando Client Credentials.
- `backend/music/migrations/0004_musicpreference_lists.py`: migracion que transforma las preferencias antiguas de un solo valor en listas.
- `backend/db.sqlite3`: base de datos SQLite del proyecto.
- `backend/.env.example`: archivo de ejemplo para credenciales locales.

## Endpoints principales
- `GET /`: respuesta JSON simple para comprobar que la API esta levantada.
- `GET /api/schema/`: esquema OpenAPI generado por `drf-spectacular`.
- `GET /api/docs/`: interfaz Swagger UI.
- `GET /api/users/`: lista de usuarios.
- `POST /api/users/`: crea usuario (`username`, `email`).
- `GET /api/users/<id>/`: obtiene un usuario.
- `PUT /api/users/<id>/`: actualiza un usuario.
- `DELETE /api/users/<id>/`: elimina un usuario.
- `GET /api/users/<id>/preferences/`: obtiene las preferencias musicales del usuario.
- `POST /api/users/<id>/preferences/`: crea preferencias musicales (`favorite_artists`, `favorite_songs`).
- `PUT /api/users/<id>/preferences/`: reemplaza las preferencias del usuario.
- `PATCH /api/users/<id>/preferences/`: actualiza parcialmente las preferencias del usuario.
- `DELETE /api/users/<id>/preferences/`: elimina las preferencias del usuario.
- `GET /api/users/<id>/spotify/artist/`: busca en Spotify el artista favorito en la posicion `index` de la lista.
- `GET /api/users/<id>/spotify/song/`: busca en Spotify la cancion favorita en la posicion `index` de la lista.
- `GET /api-users/users/`: alias de compatibilidad para usuarios.
- `GET /api-music/users/<id>/preferences/`: alias de compatibilidad para preferencias.

## Requisitos
- Python 3.11 recomendado.
- Instalar dependencias:
  `pip install -r requirements.txt`
- Credenciales de Spotify:
  - `SPOTIFY_CLIENT_ID`
  - `SPOTIFY_CLIENT_SECRET`

## Configuracion de Spotify
Puedes guardar tus credenciales en `backend/.env`:

```text
SPOTIFY_CLIENT_ID=tu_client_id
SPOTIFY_CLIENT_SECRET=tu_client_secret
```

El proyecto tambien lee `backend/.env.example` como respaldo. Para un proyecto real es mejor usar `backend/.env`.

## Ejecucion
1. Desde la raiz del repositorio, activa el entorno virtual:
   `.\venv\Scripts\Activate.ps1`
2. Entra en la carpeta del proyecto Django:
   `cd backend`
3. Aplica migraciones:
   `python manage.py migrate`
4. Arranca el servidor:
   `python manage.py runserver`
5. Abre:
   - `http://127.0.0.1:8000/` para comprobar que la API esta funcionando.
   - `http://127.0.0.1:8000/api/docs/` para abrir Swagger UI.
   - `http://127.0.0.1:8000/api/users/` para probar el endpoint principal.

## Swagger
Una vez arrancado el servidor:
- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

En Swagger puedes pulsar `Try it out` para probar directamente cada endpoint con los ejemplos incluidos.

## Datos de ejemplo actuales
La base de datos incluye usuarios y preferencias ya cargadas:

- `inigo`
  - artistas: `["Vetusta Morla", "Juan Luis Guerra"]`
  - canciones: `["Copenhague", "La Deriva", "Ojala que llueva cafe"]`
- `lucia`
  - artistas: `["Txarango", "Els Amics de les Arts"]`
  - canciones: `["Benvinguts", "Una lluna a l'aigua", "Jean-Luc"]`
- `mateo`
  - artistas: `["Juan Luis Guerra", "Vetusta Morla"]`
  - canciones: `["La Bilirrubina", "Bachata Rosa", "Consejo de sabios"]`
- `sofia`
  - artistas: `["Els Amics de les Arts", "Txarango"]`
  - canciones: `["4-3-3", "Louisiana o els camps de cotó", "Quan tot s'enlaira"]`

## Ejemplos de uso
Crear usuario:

```http
POST /api/users/
Content-Type: application/json

{
  "username": "laura",
  "email": "laura@example.com"
}
```

Crear preferencias musicales con listas:

```http
POST /api/users/1/preferences/
Content-Type: application/json

{
  "favorite_artists": ["Vetusta Morla", "Txarango"],
  "favorite_songs": ["Copenhague", "Benvinguts", "La Bilirrubina"]
}
```

Consultar preferencias ya cargadas:

```text
GET http://127.0.0.1:8000/api/users/1/preferences/
```

Buscar en Spotify el primer artista favorito:

```text
GET http://127.0.0.1:8000/api/users/1/spotify/artist/
```

Buscar en Spotify el segundo artista favorito:

```text
GET http://127.0.0.1:8000/api/users/1/spotify/artist/?index=1
```

Buscar en Spotify la tercera cancion favorita:

```text
GET http://127.0.0.1:8000/api/users/1/spotify/song/?index=2
```

## Validaciones importantes
- `username` no puede estar vacio.
- `email` se normaliza a minusculas.
- Cada usuario solo puede tener un registro de preferencias musicales.
- `favorite_artists` y `favorite_songs` aceptan listas.
- Debe existir al menos un artista o una cancion favorita.
- En los endpoints de Spotify, `index` debe ser un entero valido dentro del rango de la lista.

## Pruebas
- Comprobacion rapida de configuracion:
  `cd backend`
  `python manage.py check`
- Ejecutar tests:
  `cd backend`
  `python manage.py test`

## Verificado localmente
Se ha comprobado el proyecto con:
- `python manage.py migrate`
- `python manage.py check`
- `python manage.py test`
