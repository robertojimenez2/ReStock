# ReStockMX

> **Inteligencia para convertir el excedente industrial en valor.**

ReStockMX es una plataforma B2B para la valorización y comercialización inteligente de excedentes industriales. El proyecto demuestra ingeniería de producto de extremo a extremo: frontend moderno, backend por capas con FastAPI, modelado de datos en PostgreSQL, lógica de matching explicable, autenticación segura, entornos Dockerizados y flujos de CI.

Como parte del entregable académico, el repositorio incorpora además un **CRUD de materiales sobre MongoDB** expuesto de dos formas equivalentes: **API REST** y **API GraphQL**. Ambas APIs comparten la misma colección y la misma capa de repositorio, lo que permite comparar las dos arquitecturas bajo las mismas condiciones.

Mercado inicial: **Guadalajara / El Salto, Jalisco**, con enfoque inicial en la industria de los plásticos.

## Ingeniero que presenta el proyecto

- **Roberto Jimenez**

## Contexto del proyecto

El objetivo es transformar la idea **“tengo material sobrante”** en **“sé qué tengo, quién puede usarlo, cuánto puede valer y qué alternativa conviene analizar”**.

```text
Excedente industrial
        +
Información técnica
        +
Compatibilidad
        +
Ubicación
        +
Logística
        +
Valorización
        ↓
Recomendación de alternativas
        ↓
Oferta → Negociación → Transacción
```

La plataforma permite:

- Catalogar materiales y especificaciones técnicas.
- Publicar excedentes industriales.
- Registrar necesidades de compra.
- Encontrar empresas técnicamente compatibles.
- Explicar por qué una oportunidad es compatible.
- Estimar logística y valor neto.
- Negociar mediante ofertas y contraofertas.
- Dar seguimiento a transacciones y notificaciones.
- Consultar métricas operativas desde un dashboard.

## Entregables del repositorio

| Entregable | Tecnología | Ubicación |
|---|---|---|
| Aplicación principal (REST) | FastAPI + PostgreSQL | `backend/` |
| Frontend | Next.js + React + TypeScript | `frontend/` |
| CRUD REST sobre MongoDB | FastAPI + MongoDB | `crud-mongo/` (puerto 8001) |
| CRUD GraphQL sobre MongoDB | FastAPI + Strawberry + MongoDB | `crud-mongo/` (puerto 8002) |
| Imagen MongoDB con datos iniciales | Docker + `mongo:7` | `mongodb/` |
| Despliegue en Kubernetes | Deployment + Service + StatefulSet | `k8s.yaml` |
| Pruebas de API | Postman | `postman/` |

## Arquitectura general

```text
┌──────────────────────────────────────────────┐
│ Frontend                                     │
│ Next.js · React · TypeScript                 │
└──────────────────┬───────────────────────────┘
                   │ REST / HTTP
                   ▼
┌──────────────────────────────────────────────┐
│ Backend principal                            │
│ FastAPI · API → Services → Repositories      │
│ → Models                                     │
└──────────────────┬───────────────────────────┘
                   │ SQLAlchemy
                   ▼
┌──────────────────────────────────────────────┐
│ PostgreSQL 17                                │
└──────────────────────────────────────────────┘

┌──────────────────────────────────────────────┐
│ CRUD MongoDB                                 │
│ REST (:8001)      GraphQL (:8002)            │
│        └──────┬────────┘                     │
│         Repository compartido                │
└───────────────┼──────────────────────────────┘
                │ Motor / PyMongo
                ▼
┌──────────────────────────────────────────────┐
│ MongoDB 7 (con seed inicial)                 │
└──────────────────────────────────────────────┘
```

## Estructura de archivos

```text
ReStock/
├── backend/                    # API principal FastAPI + PostgreSQL
│   ├── src/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   └── services/
│   ├── alembic/
│   ├── tests/
│   └── Dockerfile
│
├── frontend/                   # Aplicación Next.js
│   ├── app/
│   ├── components/
│   ├── hooks/
│   ├── lib/
│   └── Dockerfile
│
├── crud-mongo/                 # CRUD de materiales sobre MongoDB
│   ├── src/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── repository.py       # lógica CRUD compartida
│   │   ├── rest_app.py         # API REST (puerto 8001)
│   │   ├── graphql_schema.py   # esquema Strawberry
│   │   └── graphql_app.py      # API GraphQL (puerto 8002)
│   ├── pyproject.toml
│   ├── uv.lock
│   └── Dockerfile
│
├── mongodb/
│   ├── Dockerfile              # imagen mongo:7 + seed
│   └── seed/
│       └── materials.js        # datos iniciales
│
├── postman/
│   ├── ReStock-Mongo-CRUD.postman_collection.json
│   ├── local.postman_environment.json
│   └── kubernetes.postman_environment.json
│
├── k8s.yaml                    # Namespace, ConfigMap, StatefulSet y Deployments
├── docker-compose.yml
├── .env.example
└── README.md
```

## Stack

| Capa | Tecnología |
|---|---|
| Frontend | Next.js 16 · React 19 · TypeScript |
| UI | Tailwind CSS v4 |
| Backend principal | Python 3.13 · FastAPI |
| ORM | SQLAlchemy 2.x |
| Migraciones | Alembic |
| Base de datos principal | PostgreSQL 17 |
| CRUD alternativo | Python 3.13 · FastAPI · Strawberry GraphQL · Motor |
| Base de datos del CRUD | MongoDB 7 |
| Validación | Pydantic |
| Seguridad | JWT · httpOnly cookies · Argon2 |
| Infraestructura | Docker · Docker Compose |
| Pruebas de API | Postman |
| CI | GitHub Actions |

## Requisitos

- Docker Desktop (incluye Docker Engine y Docker Compose).
- Postman para ejecutar las pruebas.

No es necesario instalar Python ni Node para probar con Docker.

## Ejecución local con Docker Desktop (recomendado)

1. Abrir Docker Desktop y esperar a que el motor esté en ejecución.
2. Clonar el repositorio y entrar a la carpeta:

```bash
git clone https://github.com/robertojimenez2/ReStock
cd ReStock
```

3. Crear el archivo de variables de entorno:

```bash
cp .env.example .env
```

4. Construir y levantar todos los servicios:

```bash
docker compose up --build
```

5. Abrir en el navegador:

| Servicio | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend principal | http://localhost:8000 |
| Swagger del backend principal | http://localhost:8000/docs |
| CRUD REST (MongoDB) | http://localhost:8001 |
| Swagger del CRUD REST | http://localhost:8001/docs |
| CRUD GraphQL (MongoDB) | http://localhost:8002/graphql |
| PostgreSQL | localhost:5432 |
| MongoDB | localhost:27018 |

6. Detener los servicios:

```bash
docker compose down
```

7. Detener y borrar los datos (incluido el seed de MongoDB):

```bash
docker compose down -v
```

> El seed de MongoDB se ejecuta automáticamente la primera vez que se crea el volumen `mongo_data`. Si se necesita volver a sembrar, ejecutar `docker compose down -v` y levantar de nuevo.

### Servicios definidos en `docker-compose.yml`

| Servicio | Imagen | Contenedor | Puerto |
|---|---|---|---|
| `postgres` | `postgres:17` | `restock-postgres` | 5432 |
| `migrate` | build `./backend` | `restock-migrate` | — |
| `backend` | build `./backend` | `restock-backend` | 8000 |
| `frontend` | build `./frontend` | `restock-frontend` | 3000 |
| `mongodb` | `restock-mongodb` | `restock-mongodb` | 27018 (host) / 27017 (red interna) |
| `crud-rest` | `restock-crud-rest` | `restock-crud-rest` | 8001 |
| `crud-graphql` | `restock-crud-graphql` | `restock-crud-graphql` | 8002 |

## CRUD de materiales sobre MongoDB

### Modelo

```text
Material
├── id           (ObjectId serializado como string)
├── name         (único)
├── category
├── description
├── status       (ACTIVE | PENDING | REJECTED)
├── created_at
└── updated_at
```

La colección inicial es `restock_mongo.materials` y contiene 6 materiales de ejemplo (HDPE, LDPE, PP, PET, ABS y aluminio).

### API REST (puerto 8001)

```text
GET    /health
GET    /materials?category=&skip=&limit=
GET    /materials/{id}
POST   /materials
PATCH  /materials/{id}
DELETE /materials/{id}
```

Documentación interactiva: http://localhost:8001/docs

Ejemplo de creación:

```bash
curl -X POST http://localhost:8001/materials \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Material de ejemplo",
    "category": "Plásticos",
    "description": "Creado con curl",
    "status": "ACTIVE"
  }'
```

### API GraphQL (puerto 8002)

Endpoint único: http://localhost:8002/graphql (GraphiQL disponible en el navegador).

Consultas:

```graphql
query ListarMateriales {
  materials(limit: 20) {
    id
    name
    category
    description
    status
    createdAt
    updatedAt
  }
}

query ObtenerMaterial($id: ID!) {
  material(id: $id) {
    id
    name
    category
    description
    status
  }
}
```

Mutaciones:

```graphql
mutation CrearMaterial($input: MaterialCreateInput!) {
  createMaterial(input: $input) {
    id
    name
    category
    status
  }
}

mutation ActualizarMaterial($id: ID!, $input: MaterialUpdateInput!) {
  updateMaterial(id: $id, input: $input) {
    id
    name
    description
    status
  }
}

mutation EliminarMaterial($id: ID!) {
  deleteMaterial(id: $id)
}
```

Variables de ejemplo para crear:

```json
{
  "input": {
    "name": "Material de ejemplo",
    "category": "Plásticos",
    "description": "Creado desde GraphiQL",
    "status": "ACTIVE"
  }
}
```

## Pruebas en Postman

El repositorio incluye una colección y dos environments listos para importar:

```text
postman/
├── ReStock-Mongo-CRUD.postman_collection.json
├── local.postman_environment.json          # Docker Compose (8001 / 8002)
└── kubernetes.postman_environment.json     # Kubernetes NodePort (30001 / 30002)
```

Pasos:

1. Abrir Postman.
2. Importar la colección y el environment que corresponda (`File → Import`).
3. Seleccionar **ReStockMX Local** (Docker Compose) o **ReStockMX Kubernetes** (Kubernetes).
4. Verificar las variables:
   - `baseUrlRest` = `http://localhost:8001` (local) o `http://localhost:30001` (Kubernetes)
   - `baseUrlGraphQL` = `http://localhost:8002/graphql` (local) o `http://localhost:30002/graphql` (Kubernetes)
   - `materialId` = id de un material sembrado
5. Ejecutar las carpetas en orden:
   - **REST**: health → listar → obtener → crear → actualizar → eliminar.
   - **GraphQL**: listar → obtener → crear → actualizar → eliminar.

La colección guarda automáticamente el `id` del material creado en la variable `materialId`, por lo que las peticiones posteriores de obtener, actualizar y eliminar funcionan sin edición manual.

Las pruebas verifican códigos HTTP, ausencia de errores GraphQL y estructura de las respuestas.

## Alternativa sin Docker Compose: `docker network create/connect`

También se puede levantar el CRUD usando imágenes individuales y una red de Docker, tal como lo solicita la actividad.

1. Crear la red:

```bash
docker network create restock-net
```

2. Construir las imágenes:

```bash
docker build -t restock-mongodb ./mongodb
docker build -t restock-crud ./crud-mongo
```

3. Levantar MongoDB con el seed:

```bash
docker run -d \
  --name restock-mongodb \
  --network restock-net \
  -p 27017:27017 \
  -v restock-mongo-data:/data/db \
  restock-mongodb
```

4. Levantar la API REST:

```bash
docker run -d \
  --name restock-crud-rest \
  --network restock-net \
  -p 8001:8001 \
  -e MONGO_URL=mongodb://restock-mongodb:27017 \
  restock-crud \
  uvicorn rest_app:app --app-dir src --host 0.0.0.0 --port 8001
```

5. Levantar la API GraphQL:

```bash
docker run -d \
  --name restock-crud-graphql \
  --network restock-net \
  -p 8002:8002 \
  -e MONGO_URL=mongodb://restock-mongodb:27017 \
  restock-crud \
  uvicorn graphql_app:app --app-dir src --host 0.0.0.0 --port 8002
```

6. Verificar:

```bash
curl http://localhost:8001/health
curl http://localhost:8002/health
```

Los contenedores se comunican por nombre dentro de la red `restock-net`; por eso `MONGO_URL` apunta a `restock-mongodb` y no a `localhost`.

Para limpiar:

```bash
docker rm -f restock-crud-rest restock-crud-graphql restock-mongodb
docker network rm restock-net
docker volume rm restock-mongo-data
```

## Despliegue en Kubernetes (Docker Desktop)

El archivo [`k8s.yaml`](k8s.yaml) contiene todos los recursos necesarios para desplegar el CRUD de MongoDB en el clúster local de Docker Desktop.

### Recursos desplegados

| Recurso | Nombre | Réplicas | Acceso |
|---|---|---|---|
| Namespace | `restock` | — | — |
| ConfigMap | `crud-config` | — | Variables de conexión |
| StatefulSet | `mongodb` | 1 | `mongodb:27017` (interno) |
| Deployment | `crud-rest` | 2 | NodePort `30001` |
| Deployment | `crud-graphql` | 2 | NodePort `30002` |

MongoDB se modela como `StatefulSet` porque es una base de datos con estado y usa un `PersistentVolumeClaim`. Los dos Deployments de API cumplen con **2 réplicas cada uno**; el `StatefulSet` de MongoDB se mantiene en 1 réplica para evitar dos instancias escribiendo el mismo volumen de datos.

### Prerrequisitos

1. Docker Desktop con Kubernetes habilitado:

   `Settings → Kubernetes → Enable Kubernetes → Apply & Restart`

2. `kubectl` disponible y apuntando al contexto local:

   ```bash
   kubectl config use-context docker-desktop
   kubectl get nodes
   ```

3. Construir las imágenes localmente. Docker Desktop comparte las imágenes del daemon con el clúster:

   ```bash
   docker compose build mongodb crud-rest crud-graphql
   ```

### Desplegar

```bash
kubectl apply -f k8s.yaml
```

### Verificar

```bash
kubectl get pods -n restock
kubectl get services -n restock
kubectl rollout status deployment/crud-rest -n restock
kubectl rollout status deployment/crud-graphql -n restock
kubectl rollout status statefulset/mongodb -n restock
```

Resultado esperado:

```text
NAME                            READY   STATUS    RESTARTS
mongodb-0                       1/1     Running   0
crud-rest-xxxxxxxxxx-aaaaa      1/1     Running   0
crud-rest-xxxxxxxxxx-bbbbb      1/1     Running   0
crud-graphql-xxxxxxxxxx-ccccc   1/1     Running   0
crud-graphql-xxxxxxxxxx-ddddd   1/1     Running   0
```

### Probar las APIs

| API | URL |
|---|---|
| REST | http://localhost:30001 |
| Swagger REST | http://localhost:30001/docs |
| GraphQL / GraphiQL | http://localhost:30002/graphql |
| Health REST | http://localhost:30001/health |
| Health GraphQL | http://localhost:30002/health |

Verificar que el seed de MongoDB esté presente (debe devolver `6`):

```bash
kubectl exec -n restock statefulset/mongodb -- mongosh --quiet \
  --eval 'db.getSiblingDB("restock_mongo").materials.countDocuments()'
```

Ejemplo REST:

```bash
curl -s "http://localhost:30001/materials?limit=2"
```

Ejemplo GraphQL:

```bash
curl -s -X POST http://localhost:30002/graphql \
  -H "Content-Type: application/json" \
  -d '{"query":"query { materials(limit: 2) { id name category status } }"}'
```

### Probar con Postman

1. Importar `postman/ReStock-Mongo-CRUD.postman_collection.json`.
2. Importar el environment `postman/kubernetes.postman_environment.json`.
3. Seleccionar el environment **ReStockMX Kubernetes**.
4. Ejecutar las carpetas **REST** y **GraphQL** en el mismo orden que en Docker Compose.

Variables del environment:

```text
baseUrlRest      = http://localhost:30001
baseUrlGraphQL   = http://localhost:30002/graphql
materialId       = 66f100000000000000000001
```

### Si NodePort no responde en Docker Desktop para Linux

Usar `port-forward` y apuntar Postman a `localhost:8001` / `localhost:8002/graphql`:

```bash
kubectl port-forward -n restock svc/crud-rest 8001:8001
kubectl port-forward -n restock svc/crud-graphql 8002:8002
```

### Escalar, reiniciar y re-sembrar

```bash
# Escalar las APIs
kubectl scale deployment/crud-rest --replicas=2 -n restock
kubectl scale deployment/crud-graphql --replicas=2 -n restock

# Reiniciar los pods de una API
kubectl rollout restart deployment/crud-rest -n restock

# Re-sembrar MongoDB (elimina el PVC y vuelve a crear el pod)
kubectl delete statefulset mongodb -n restock
kubectl delete pvc -n restock -l app=mongodb
kubectl apply -f k8s.yaml
```

### Eliminar el despliegue

```bash
kubectl delete -f k8s.yaml
```

Si el namespace queda con recursos:

```bash
kubectl delete namespace restock
```

### Solución de problemas

| Síntoma | Causa probable | Solución |
|---|---|---|
| `ImagePullBackOff` / `ErrImageNeverPull` | Imágenes no construidas localmente | `docker compose build mongodb crud-rest crud-graphql` |
| PVC en `Pending` | Sin StorageClass predeterminada | Verificar `kubectl get storageclass` en Docker Desktop |
| Pods en `CrashLoopBackOff` | MongoDB no listo o variables incorrectas | `kubectl logs -n restock <pod>` |
| NodePort inaccesible | Restricción de red local | Usar `kubectl port-forward` |
| Datos no re-sembrados | El PVC de MongoDB ya existe | Borrar el PVC y recrear el StatefulSet |

## Comparación REST vs GraphQL

| Aspecto | REST | GraphQL |
|---|---|---|
| Endpoints | Varios (`/materials`, `/materials/{id}`) | Uno solo (`/graphql`) |
| Selección de datos | El servidor define la respuesta | El cliente elige los campos |
| Over/under-fetching | Puede ocurrir | Se reduce al pedir solo lo necesario |
| Operaciones | Métodos HTTP + rutas | `query` y `mutation` |
| Descubrimiento | Swagger / OpenAPI | Introspección / GraphiQL |
| Caché HTTP | Sencilla por URL | Requiere estrategias adicionales |
| Curva de aprendizaje | Baja | Media |
| Caso ideal | APIs simples y cacheables | Clientes con necesidades de datos variables |

En este proyecto ambas APIs usan la **misma colección de MongoDB** y la **misma capa de repositorio**, de modo que las diferencias observadas corresponden a la arquitectura de exposición y no a la lógica de negocio.

## Funcionalidades de la plataforma principal

### Matching explicable

```text
score =
    material × 0.40
  + quantity × 0.20
  + location × 0.20
  + price × 0.10
  + specifications × 0.10
```

### Valorización y logística

```text
valor bruto = cantidad × precio unitario

valor neto estimado
    = valor bruto − costo logístico
```

### Endpoints principales del backend PostgreSQL

```text
POST   /auth/register
POST   /auth/login
POST   /auth/logout
GET    /auth/me

GET    /materials
POST   /materials
GET    /materials/{id}
PATCH  /materials/{id}
DELETE /materials/{id}

GET    /surpluses
POST   /surpluses
GET    /surpluses/{id}
PATCH  /surpluses/{id}
DELETE /surpluses/{id}

GET    /needs
POST   /needs
GET    /needs/{id}
PATCH  /needs/{id}
DELETE /needs/{id}

GET    /matches/for-surplus/{id}
GET    /matches/for-need/{id}
GET    /valuation/surplus/{id}
GET    /valuation/surplus/{id}/buyers

POST   /offers
GET    /offers
GET    /offers/{id}
POST   /offers/{id}/accept
POST   /offers/{id}/reject
POST   /offers/{id}/counter
POST   /offers/{id}/cancel

GET    /transactions
GET    /transactions/{id}
PATCH  /transactions/{id}/status

GET    /notifications
GET    /notifications/count
PATCH  /notifications/{id}/read
PATCH  /notifications/read-all

GET    /dashboard
```

## Comandos útiles

Validar la configuración de Docker Compose:

```bash
docker compose config
```

Ver logs de un servicio:

```bash
docker compose logs -f crud-rest
docker compose logs -f crud-graphql
docker compose logs -f mongodb
```

Reconstruir solo el CRUD:

```bash
docker compose build crud-rest crud-graphql
docker compose up -d crud-rest crud-graphql
```

Abrir la shell de MongoDB y consultar el seed:

```bash
docker exec -it restock-mongodb mongosh
use restock_mongo
db.materials.find().pretty()
```

## Conclusiones del equipo

El desarrollo de este proyecto permitió comparar dos formas de exponer el mismo dominio y dos modelos de persistencia, además de llevar el CRUD a un entorno de orquestación con Kubernetes.

- **REST vs GraphQL:** REST resultó más directo de implementar, documentar y cachear; GraphQL ofreció un único endpoint y la posibilidad de que el cliente solicite exactamente los campos que necesita, reduciendo el over-fetching. Al compartir repositorio y colección, se confirmó que la lógica de negocio puede reutilizarse y que la diferencia principal está en la capa de exposición.
- **MongoDB vs PostgreSQL:** MongoDB facilitó un modelo flexible y rápido de iterar para el catálogo de materiales; PostgreSQL sigue siendo la mejor opción para las relaciones y transacciones del proyecto principal. La convivencia de ambos permitió entender cuándo conviene cada paradigma.
- **Docker Compose vs Kubernetes:** Compose simplificó el desarrollo local; Kubernetes aportó réplicas, auto-recuperación, descubrimiento mediante Services y una separación clara entre workloads stateless (`Deployment`) y stateful (`StatefulSet` + PVC). También evidenció que una base de datos requiere un tratamiento distinto al de una API.
- **Aprendizajes técnicos:** separación de capas, seed reproducible, comunicación por nombre de servicio, imágenes locales compartidas con Docker Desktop, probes de salud y límites reales de un clúster de un solo nodo.
- **Recomendaciones y trabajo futuro:** migrar MongoDB a un replica set o a MongoDB Atlas, incorporar Ingress con TLS, gestionar secretos con `Secret`/Sealed Secrets, añadir Helm o Kustomize, publicar imágenes en un registro, implementar observabilidad y automatizar el despliegue con CI/CD. También queda como siguiente paso integrar el frontend con las APIs desplegadas y ampliar las pruebas automatizadas.

En conjunto, el proyecto cumplió el objetivo de construir un CRUD funcional con dos arquitecturas de API, datos iniciales reproducibles, imágenes Docker y un despliegue orquestado en Kubernetes, manteniendo la aplicación principal sobre PostgreSQL sin afectar su funcionamiento.

**Equipo:** Roberto Jimenez.

## Documentación adicional

- [Backend principal](backend/README.md)
- [Frontend](frontend/README.md)

## Filosofía

> **El excedente no es necesariamente basura; puede ser un activo para otra empresa.**

ReStockMX busca convertir información industrial dispersa en decisiones operativas más claras, haciendo de la plataforma una herramienta de **inteligencia industrial, valorización y comercialización**, no solo un catálogo de materiales.
