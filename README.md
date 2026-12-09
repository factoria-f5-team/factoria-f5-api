<div align="center">

# 🔷 FACTORÍA F5
## Portal de Peticiones y Recursos de Marca

**Documentación general del proyecto**

[![Backend](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](#-tecnologías)
[![Frontend](https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react&logoColor=black)](#-tecnologías)
[![Base de datos](https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](#-tecnologías)
[![GitHub](https://img.shields.io/badge/Versionado-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](#-git-y-trabajo-colaborativo)

</div>

---

## 🚀 Sobre el proyecto

El **Portal de Peticiones y Recursos de Marca de Factoría F5** es un proyecto cuyo objetivo es desarrollar una plataforma para gestionar peticiones y recursos de marca.

La aplicación se dividirá en dos partes independientes:

- **Frontend:** interfaz desde la que las personas usuarias interactuarán con la aplicación.
- **Backend:** API REST encargada de recibir las peticiones, validar los datos, aplicar la lógica de negocio y comunicarse con la base de datos y los servicios externos.

La solución se organizará en dos repositorios dentro de una misma organización de GitHub.

## 🎯 Objetivos

- Desarrollar un portal para gestionar peticiones y recursos de marca.
- Mantener separadas las responsabilidades del frontend y el backend.
- Organizar el código mediante una arquitectura modular.
- Facilitar el trabajo simultáneo y coordinado de los cinco integrantes.
- Crear una base de código mantenible y fácil de comprender.

## 🗂️ Organización de los repositorios

El proyecto estará dividido en dos repositorios independientes:

| Repositorio | Responsabilidad |
|---|---|
| `factoria-f5-api` | Backend y API REST desarrollada con FastAPI. |
| `factoria-f5-frontend` | Interfaz de usuario desarrollada con React. |

> Cada repositorio tendrá también su propio `README.md` con instrucciones específicas de instalación, configuración y ejecución.

## 🧰 Tecnologías

| Tecnología / servicio | Uso en el proyecto |
|---|---|
| Python | Lenguaje del backend. |
| FastAPI | Desarrollo de la API REST. |
| Pydantic | Validación de datos. |
| PostgreSQL | Sistema de gestión de base de datos. |
| Supabase | Servicio que alojará PostgreSQL. |
| Render | Despliegue del backend. |
| Cloudinary | Almacenamiento de imágenes y archivos. |
| React | Desarrollo del frontend. |
| JavaScript | Lenguaje del frontend. |
| Tailwind CSS | Estilos de la aplicación. |
| Git y GitHub | Control de versiones y colaboración. |

## 🏗️ Arquitectura general

La aplicación seguirá una arquitectura cliente-servidor. El frontend se comunicará con el backend mediante peticiones HTTP y respuestas JSON.

```mermaid
flowchart TD
    U[Usuario] --> F[Frontend - React]
    F -->|HTTP / JSON| B[Backend - FastAPI]
    B --> DB[(PostgreSQL - Supabase)]
    B --> C[Cloudinary - Archivos e imágenes]
```

### Responsabilidades

- **Frontend (React):** presenta la información y permite interactuar con la aplicación.
- **Backend (FastAPI):** recibe las peticiones HTTP, valida los datos, ejecuta la lógica de negocio y coordina el acceso a servicios externos.
- **Supabase:** aloja la base de datos PostgreSQL, donde se guardará la información de solicitudes, miembros del equipo y recursos.
- **Render:** aloja la API desarrollada con FastAPI y proporciona una URL pública para el frontend.
- **Cloudinary:** almacena imágenes y archivos. El backend gestiona las operaciones de subida y eliminación.

> **Importante:** React no debe conectarse directamente a Supabase ni a Cloudinary. Las operaciones que requieran estos servicios pasarán por FastAPI.

## ☁️ Servicios externos

### Supabase

- Alojará la base de datos PostgreSQL.
- Guardará la información de solicitudes, miembros del equipo y recursos.
- La conexión a la base de datos se realizará exclusivamente desde el backend.

### Render

- Alojará la API desarrollada con FastAPI.
- Permitirá que el frontend acceda a los endpoints mediante una URL pública.
- Tendrá configuradas las variables de entorno necesarias para conectarse a Supabase y Cloudinary.

### Cloudinary

- Almacenará imágenes y archivos.
- El backend gestionará las operaciones de subida y eliminación.
- La información necesaria para recuperar los recursos se almacenará en la base de datos.

## 🐍 Estructura del backend

Repositorio: `factoria-f5-api`

```text
factoria-f5-api/
├── app/
│   ├── main.py
│   ├── config/
│   │   └── settings.py
│   ├── database/
│   │   └── connection.py
│   ├── routers/
│   │   ├── requests.py
│   │   ├── team_members.py
│   │   └── assets.py
│   ├── schemas/
│   │   ├── request.py
│   │   ├── team_member.py
│   │   └── asset.py
│   ├── services/
│   │   ├── request_service.py
│   │   ├── team_member_service.py
│   │   ├── asset_service.py
│   │   └── cloudinary_service.py
│   ├── repositories/
│   │   ├── request_repository.py
│   │   ├── team_member_repository.py
│   │   └── asset_repository.py
│   └── exceptions/
│       └── handlers.py
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── .python-version
└── README.md
```

### Responsabilidad de las capas

| Carpeta / archivo | Responsabilidad |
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

El backend utilizará una arquitectura modular inspirada en MVC, adaptada a una API REST. No se utilizará MVC clásico porque FastAPI no renderizará vistas HTML: su responsabilidad será gestionar peticiones HTTP y devolver respuestas JSON.

## ⚛️ Estructura del frontend

Repositorio: `factoria-f5-frontend`

```text
factoria-f5-frontend/
├── src/
│   ├── assets/
│   ├── components/
│   │   ├── common/
│   │   ├── forms/
│   │   ├── requests/
│   │   ├── assets/
│   │   └── team/
│   ├── layouts/
│   │   ├── PublicLayout.jsx
│   │   └── AdminLayout.jsx
│   ├── pages/
│   │   ├── public/
│   │   └── admin/
│   ├── routes/
│   │   └── AppRouter.jsx
│   ├── services/
│   │   └── api.js
│   ├── hooks/
│   ├── utils/
│   ├── styles/
│   │   └── index.css
│   ├── App.jsx
│   └── main.jsx
├── .env.example
├── .gitignore
├── package.json
└── README.md
```

### Responsabilidad de las carpetas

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

## 🔄 Flujos de comunicación

### Flujo de una petición en el backend

La comunicación entre las capas seguirá este recorrido:

```mermaid
flowchart TD
    A[Petición HTTP] --> B[Router]
    B --> C[Schema]
    C --> D[Service]
    D --> E[Repository]
    E --> F[(Supabase / PostgreSQL)]
    F --> G[Respuesta JSON]
```

1. **Router:** recibe la petición y devuelve la respuesta HTTP.
2. **Schema:** valida los datos de entrada y salida.
3. **Service:** aplica las reglas y la lógica de negocio.
4. **Repository:** ejecuta las consultas SQL necesarias.
5. **Database:** proporciona la conexión con PostgreSQL.

Las operaciones con Cloudinary se realizarán desde los servicios correspondientes, sin introducir llamadas a Cloudinary dentro de los routers.

### Comunicación del frontend con el backend

Todas las llamadas HTTP estarán centralizadas en:

```text
src/services/api.js
```

```mermaid
flowchart TD
    A[React] --> B[services/api.js]
    B --> C[FastAPI - Render]
    C --> D[Supabase]
    C --> E[Cloudinary]
```

Así evitaremos repetir llamadas `fetch()` en diferentes componentes y mantendremos centralizada la comunicación con el backend.

## ⚙️ Instalación y configuración

Esta sección recoge la preparación general del entorno. Los comandos definitivos y los pasos detallados de instalación deberán mantenerse en el README específico de cada repositorio.

### Requisitos previstos

- Python.
- Node.js y npm.
- Git.
- Acceso a los repositorios del proyecto.
- Variables de entorno de los servicios necesarios.

### Clonar los repositorios

```bash
git clone <URL_DEL_REPOSITORIO_BACKEND>
git clone <URL_DEL_REPOSITORIO_FRONTEND>
```

Sustituye los marcadores por las URL reales de los repositorios.

### Instalar dependencias

**Backend**

```bash
cd factoria-f5-api
pip install -r requirements.txt
```

**Frontend**

```bash
cd factoria-f5-frontend
npm install
```

> Comprueba los comandos y requisitos definitivos en los archivos de configuración de cada repositorio antes de utilizarlos.

## ▶️ Ejecución local

Los comandos concretos para iniciar cada aplicación deben documentarse en los README específicos del backend y del frontend.

| Aplicación | Directorio | Comando de inicio |
|---|---|---|
| Backend | `factoria-f5-api` | 
| Frontend | `factoria-f5-frontend` | 

URLs locales y puertos: **pendientes de definir**.

## 📏 Convenciones de código

Para mantener un código consistente entre los cinco integrantes, seguiremos estas convenciones.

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

## 🌿 Git y trabajo colaborativo

Trabajaremos con dos repositorios independientes y utilizaremos ramas para organizar el desarrollo.

### Organización de ramas

```text
main
  └── dev
       ├── feature/requests-crud
       ├── feature/team-members-crud
       ├── feature/cloudinary-upload
       ├── feature/public-home
       └── feature/admin-panel
```

### Flujo de trabajo

```mermaid
flowchart TD
    A[Issue] --> B[Rama feature]
    B --> C[Desarrollo]
    C --> D[Pull Request]
    D --> E[Revisión del código]
    E --> F[dev]
    F --> G[Pull Request]
    G --> H[main]
```

### Reglas de colaboración

- No trabajar directamente sobre `main` ni `dev`.
- Cada tarea tendrá su propia rama.
- Los cambios se integrarán mediante Pull Requests.
- Los Pull Requests deberán revisarse antes de fusionarse.
- Los nombres de ramas y commits serán descriptivos.
- No se subirán credenciales ni información sensible.

## 🔐 Seguridad y variables de entorno

Las credenciales reales nunca deben subirse a GitHub. Se utilizará un archivo `.env.example` para mostrar las variables necesarias sin publicar sus valores privados.

### Backend

Variables previstas:

```env
DATABASE_URL=
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

La conexión con PostgreSQL estará centralizada en:

```text
app/database/connection.py
```

La cadena de conexión se almacenará en `DATABASE_URL`.

### Frontend

La URL de la API se configurará mediante:

```env
VITE_API_URL=
```

### Buenas prácticas

- Mantener los archivos `.env` fuera del control de versiones.
- Incluir `.env.example` sin credenciales reales.
- Configurar los valores privados en los entornos locales y en Render.
- No compartir claves ni secretos en Issues, Pull Requests o documentación pública.

## 📚 Documentación y recursos

| Recurso | Enlace |
|---|---|
| Repositorio backend | https://github.com/factoria-f5-team/factoria-f5-api |
| Repositorio frontend | https://github.com/factoria-f5-team/factoria-f5-fronted |
| API / documentación FastAPI | https://supabase.com/dashboard/project/ecjrasxqcjonrmwnglvb/editor/17734?schema=public |
| Tablero de tareas del equip backend | https://github.com/orgs/factoria-f5-team/projects/8 |
| Tablero de tareas del equipo frontend | https://github.com/factoria-f5-team/factoria-f5-fronted
Documentación oficial de las tecnologías:

- [Python](https://docs.python.org/3/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [PostgreSQL](https://www.postgresql.org/docs/)
- [Supabase](https://supabase.com/docs)
- [Render](https://render.com/docs)
- [Cloudinary](https://cloudinary.com/documentation)
- [React](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Git](https://git-scm.com/doc)
- [GitHub](https://docs.github.com/)

## 👥 Equipo

El proyecto será desarrollado por un equipo de cinco integrantes.

| Integrante | Rol / responsabilidad | GitHub |
|---|---|---|
| Gabriel | Scrum Master | https://github.com/BrennanDzz |
| Fabián | Frontend | https://github.com/fabiancrisanto08 |
| Mario | Frontend | https://github.com/guycalledmario-glitch |
| Julio | Backend | https://github.com/jcccs |
| Alexander | Backend | https://github.com/alexanderandino377-creator |

## 🚧 Estado del proyecto

**Estado:** `PENDIENTE DE ACTUALIZAR`

En esta sección se reflejarán los avances, las tareas pendientes y las próximas fases de desarrollo.

- [ ] Completar la configuración de los repositorios.
- [ ] Preparar el entorno de desarrollo.
- [ ] Implementar y documentar los endpoints.
- [ ] Desarrollar los componentes y páginas del frontend.
- [ ] Integrar frontend y backend.
- [ ] Verificar el despliegue.

Actualiza esta lista según avance el equipo.

## 📄 Licencia

**Pendiente de definir.**

La licencia del proyecto se añadirá cuando el equipo haya acordado cuál utilizar.

---

<div align="center">

**FACTORÍA F5 · Portal de Peticiones y Recursos de Marca**

*Un proyecto colaborativo basado en código modular, comunicación clara y trabajo en equipo.*

</div>
