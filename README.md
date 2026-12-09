# Arquitectura y estándares de desarrollo

## 1. Objetivo del proyecto

El objetivo es desarrollar un portal de peticiones y recursos de marca para Factoría F5.

El proyecto estará dividido en dos repositorios independientes dentro de una misma organización de GitHub:

- `factoria-f5-api`: backend y API REST.
- `factoria-f5-frontend`: interfaz de usuario.

La arquitectura busca mantener el código modular, separar responsabilidades y facilitar el trabajo simultáneo de los cinco integrantes del equipo.

## 2. Tecnologías y servicios

| Tecnología / Servicio | Responsabilidad |
|---|---|
| Python | Lenguaje del backend |
| FastAPI | Desarrollo de la API REST |
| Pydantic | Validación de datos |
| PostgreSQL | Sistema de gestión de base de datos |
| Supabase | Servicio que alojará PostgreSQL |
| Render | Despliegue del backend |
| Cloudinary | Almacenamiento de imágenes y archivos |
| React | Desarrollo del frontend |
| JavaScript | Lenguaje del frontend |
| Tailwindcss | Estilos de la aplicación |
| Git y GitHub | Control de versiones y colaboración |

## 3. Arquitectura general

La aplicación estará dividida en dos partes:

- **Frontend:** presenta la información y permite al usuario interactuar con la aplicación.
- **Backend:** recibe las peticiones HTTP, valida los datos, ejecuta la lógica de negocio y se comunica con los servicios externos.

### Flujo general

```text
              USUARIO
                 |
                 v
          FRONTEND (React)
                 |
                 | HTTP / JSON
                 v
          BACKEND (FastAPI)
                 |
          +------+------+
          |             |
          v             v
     PostgreSQL      Cloudinary
     (Supabase)      (Archivos)
```

### Responsabilidades de cada servicio

**Supabase**
- Alojará nuestra base de datos PostgreSQL.
- Guardará la información de solicitudes, miembros del equipo y recursos.
- La conexión a la base de datos se realizará exclusivamente desde el backend.

**Render**
- Alojará nuestra API desarrollada con FastAPI.
- Permitirá que el frontend acceda a los endpoints mediante una URL pública.
- Tendrá configuradas las variables de entorno necesarias para conectarse a Supabase y Cloudinary.

**Cloudinary**
- Se encargará de almacenar las imágenes y archivos.
- El backend gestionará las operaciones de subida y eliminación.
- La información necesaria para recuperar los recursos se almacenará en la base de datos.

**Importante:** React no debe conectarse directamente a Supabase ni a Cloudinary. Las operaciones que requieran estos servicios pasarán por FastAPI.

## 4. Backend | Arquitectura por capas

El backend utilizará una arquitectura modular inspirada en MVC, adaptada a una API REST.

No utilizaremos MVC clásico porque FastAPI no renderizará vistas HTML. Su responsabilidad será gestionar peticiones HTTP y devolver respuestas JSON.

### Estructura propuesta

```text
factoria-f5-api/
│
├── app/
│   ├── main.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── database/
│   │   └── connection.py
│   │
│   ├── routers/
│   │   ├── requests.py
│   │   ├── team_members.py
│   │   └── assets.py
│   │
│   ├── schemas/
│   │   ├── request.py
│   │   ├── team_member.py
│   │   └── asset.py
│   │
│   ├── services/
│   │   ├── request_service.py
│   │   ├── team_member_service.py
│   │   ├── asset_service.py
│   │   └── cloudinary_service.py
│   │
│   ├── repositories/
│   │   ├── request_repository.py
│   │   ├── team_member_repository.py
│   │   └── asset_repository.py
│   │
│   └── exceptions/
│       └── handlers.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── .python-version
└── README.md
```

### Responsabilidad de cada carpeta

| Carpeta / Archivo | Responsabilidad |
|---|---|
| `main.py` | Crear la aplicación FastAPI e incluir los routers. |
| `config/` | Gestionar la configuración y las variables de entorno. |
| `database/` | Gestionar la conexión con PostgreSQL en Supabase. |
| `routers/` | Definir los endpoints y gestionar las peticiones HTTP. |
| `schemas/` | Definir los esquemas Pydantic y validar los datos. |
| `services/` | Contener la lógica de negocio. |
| `repositories/` | Centralizar las consultas SQL y el acceso a la base de datos. |
| `exceptions/` | Centralizar el tratamiento de errores. |
| `tests/` | Contener las pruebas del backend. |

### Flujo de una petición

La comunicación entre las capas seguirá este recorrido:

```text
Petición HTTP
     |
     v
   Router
     |
     v
   Schema
     |
     v
   Service
     |
     v
 Repository
     |
     v
  Supabase
     |
     v
Respuesta JSON
```

La responsabilidad de cada capa será:

1. **Router:** recibe la petición y devuelve la respuesta HTTP.
2. **Schema:** valida los datos de entrada y salida.
3. **Service:** aplica las reglas y la lógica de negocio.
4. **Repository:** ejecuta las consultas SQL necesarias.
5. **Database:** proporciona la conexión con PostgreSQL.

Las operaciones con Cloudinary se realizarán desde los servicios correspondientes, sin introducir llamadas a Cloudinary dentro de los routers.

## 5. Conexión con Supabase

Supabase proporcionará la base de datos PostgreSQL.

El backend será el único responsable de conectarse a ella.

La cadena de conexión se almacenará en una variable de entorno:

```env
DATABASE_URL=postgresql://...
```

La conexión estará centralizada en:

```text
app/database/connection.py
```

Las credenciales reales nunca se subirán a GitHub.

Se incluirá un archivo `.env.example` para mostrar las variables necesarias sin publicar sus valores privados.

## 6. Despliegue del backend en Render

El backend se desplegará en Render.

Render ejecutará la aplicación FastAPI y expondrá una URL pública para que el frontend pueda consumir sus endpoints.

La configuración de Render incluirá las variables de entorno necesarias:

```env
DATABASE_URL=
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

Los valores reales se configurarán directamente en Render y en los entornos locales correspondientes.

No se subirán credenciales ni archivos `.env` al repositorio.

## 7. Frontend — Arquitectura modular

El frontend estará desarrollado con React y separado por responsabilidades.

### Estructura propuesta

```text
factoria-f5-frontend/
│
├── src/
│   ├── assets/
│   │
│   ├── components/
│   │   ├── common/
│   │   ├── forms/
│   │   ├── requests/
│   │   ├── assets/
│   │   └── team/
│   │
│   ├── layouts/
│   │   ├── PublicLayout.jsx
│   │   └── AdminLayout.jsx
│   │
│   ├── pages/
│   │   ├── public/
│   │   └── admin/
│   │
│   ├── routes/
│   │   └── AppRouter.jsx
│   │
│   ├── services/
│   │   └── api.js
│   │
│   ├── hooks/
│   │
│   ├── utils/
│   │
│   ├── styles/
│   │   └── index.css
│   │
│   ├── App.jsx
│   └── main.jsx
│
├── .env.example
├── .gitignore
├── package.json
└── README.md
```

### Responsabilidad de cada carpeta

| Carpeta | Responsabilidad |
|---|---|
| `assets/` | Recursos estáticos del frontend. |
| `components/` | Componentes reutilizables de la interfaz. |
| `layouts/` | Estructuras generales de las diferentes zonas. |
| `pages/` | Páginas principales de la aplicación. |
| `routes/` | Configuración de las rutas. |
| `services/` | Comunicación con la API. |
| `hooks/` | Lógica reutilizable mediante hooks de React. |
| `utils/` | Funciones auxiliares. |
| `styles/` | Estilos globales. |

### Comunicación con el backend

Todas las llamadas HTTP estarán centralizadas en:

```text
src/services/api.js
```

El flujo será:

```text
React
  |
  v
services/api.js
  |
  v
FastAPI (Render)
  |
  v
Supabase / Cloudinary
```

De esta forma evitaremos repetir llamadas `fetch()` por diferentes componentes y mantendremos centralizada la comunicación con el backend.

La URL de la API se configurará mediante una variable de entorno:

```env
VITE_API_URL=
```

## 8. Convenciones de código

Para mantener un código consistente entre los cinco integrantes, seguiremos estas convenciones:

### Backend

- Archivos y funciones en `snake_case`.
- Clases en `PascalCase`.
- Nombres descriptivos para funciones y variables.
- Separar la lógica de negocio de las consultas SQL.
- Utilizar consultas SQL parametrizadas.
- Evitar `SELECT *`; indicar explícitamente las columnas necesarias.
- Validar los datos mediante Pydantic.
- Utilizar códigos HTTP adecuados.

### Frontend

- Componentes y archivos de componentes en `PascalCase`.
- Variables y funciones en `camelCase`.
- Separar componentes, páginas y servicios.
- Evitar duplicar lógica.
- Reutilizar componentes cuando tenga sentido.
- Mantener la comunicación HTTP centralizada.

## 9. Git y flujo de trabajo

Trabajaremos con dos repositorios independientes y utilizaremos ramas para organizar el desarrollo.

### Ramas principales

```text
main
  |
  └── dev
       |
       ├── feature/requests-crud
       ├── feature/team-members-crud
       ├── feature/cloudinary-upload
       ├── feature/public-home
       └── feature/admin-panel
```

### Flujo de trabajo

```text
Issue
  |
  v
Rama feature
  |
  v
Desarrollo
  |
  v
Pull Request
  |
  v
Revisión del código
  |
  v
dev
  |
  v
Pull Request
  |
  v
main
```

Reglas:

- No trabajar directamente sobre `main` ni `dev`.
- Cada tarea tendrá su propia rama.
- Los cambios se integrarán mediante Pull Requests.
- Los Pull Requests deberán revisarse antes de fusionarse.
- Los nombres de ramas y commits serán descriptivos.
- No se subirán credenciales ni información sensible.

## 10. Documentación

Cada repositorio tendrá su propio `README.md`.

### README del backend

Incluirá:

- Descripción de la API.
- Tecnologías utilizadas.
- Requisitos e instalación.
- Configuración de variables de entorno.
- Conexión con Supabase.
- Endpoints disponibles.
- Métodos HTTP y códigos de respuesta.
- Ejemplos de peticiones y respuestas.
- Ejecución local.
- Despliegue en Render.

### README del frontend

Incluirá:

- Descripción de la aplicación.
- Tecnologías utilizadas.
- Requisitos e instalación.
- Configuración de variables de entorno.
- URL de la API.
- Ejecución local.
- Despliegue del frontend.
- Enlace al repositorio del backend.

## 11. Principios del equipo

Durante el desarrollo seguiremos estos principios:

1. Cada carpeta y archivo debe tener una responsabilidad clara.
2. Evitaremos mezclar lógica de negocio, consultas SQL y endpoints.
3. Mantendremos las conexiones externas centralizadas.
4. No duplicaremos código innecesariamente.
5. Priorizaremos soluciones sencillas y mantenibles.
6. Todos los integrantes deben comprender la arquitectura y poder explicar el código desarrollado.

---

**Objetivo final:** construir una aplicación modular, mantenible y fácil de entender, donde frontend, backend, base de datos y servicios externos estén correctamente separados.