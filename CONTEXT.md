# Gym Tracker MVP - Contexto del Proyecto

## 📋 Descripción General

MVP de aplicación para trackear progreso en el gimnasio con:
- Vista de ejercicios que vas a hacer
- Crear y gestionar rutinas
- Trackear peso y repeticiones
- Fijar metas y visualizar grupos musculares entrenados
- Análisis de progreso con gráficos

---

## 🛠️ Stack Tecnológico

### Backend
- **Framework**: FastAPI
- **ORM**: SQLAlchemy
- **Base de datos**: SQLite (desarrollo), escalable después
- **Validación**: Pydantic
- **Autenticación**: JWT + Passlib
- **CORS**: Habilitado para front

### Frontend
- **Framework**: React Native
- **Herramienta de desarrollo**: Expo (no necesita compilación nativa)
- **Navegación**: React Navigation
- **State Management**: Zustand o Context API
- **HTTP Client**: Axios
- **Plataformas**: iOS, Android, Web

### DevOps
- **Package Manager**: npm (frontend), pip (backend)
- **IDE Backend**: PyCharm / IntelliJ
- **IDE Frontend**: VS Code
- **Control de versiones**: Git

---

## 📅 Timeline: 4 Semanas

### **Semana 1: Backend Setup + Autenticación**

**Objetivos:**
- Servidor FastAPI corriendo
- Schema de BD lista
- Endpoints básicos de auth

**Tareas:**

1. Estructura del proyecto
   ```
   gym-tracker-backend/
   ├── main.py
   ├── requirements.txt
   ├── database.py
   ├── models/
   │   ├── __init__.py
   │   ├── user.py
   │   ├── exercise.py
   │   ├── routine.py
   │   └── workout.py
   ├── schemas/
   │   ├── __init__.py
   │   ├── user.py
   │   ├── exercise.py
   │   └── workout.py
   ├── crud/
   │   ├── __init__.py
   │   ├── users.py
   │   ├── exercises.py
   │   └── workouts.py
   ├── routes/
   │   ├── __init__.py
   │   ├── auth.py
   │   ├── exercises.py
   │   ├── routines.py
   │   └── workouts.py
   ├── .env
   └── .gitignore
   ```

2. Instalar dependencias
   ```bash
   pip install fastapi uvicorn sqlalchemy python-dotenv pydantic passlib python-jose
   ```

3. Modelos SQLAlchemy básicos:
   - **Users**: id, email, password_hash, created_at
   - **Exercises**: id, name, muscle_group, description, default_sets, default_reps
   - **Routines**: id, user_id, name, exercises_ids (JSON), created_at
   - **Workouts**: id, user_id, routine_id, date, exercises_data (JSON)

4. Endpoints Auth (protegidos con JWT):
   - `POST /auth/register` → crear usuario
   - `POST /auth/login` → retornar JWT token
   - `GET /auth/me` → validar token y datos usuario

---

### **Semana 2: Ejercicios + Rutinas**

**Objetivos:**
- CRUD completo de ejercicios
- Sistema de rutinas (crear, listar, editar, eliminar)
- Frontend conectado al backend

**Endpoints Backend:**

1. Ejercicios:
   - `GET /exercises` → listar todos (con query param: ?muscle_group=chest)
   - `POST /exercises` (admin) → agregar nuevo ejercicio
   - `GET /exercises/{id}` → detalles ejercicio

2. Rutinas:
   - `POST /routines` → crear rutina (body: {name, exercises_ids: [1,2,5]})
   - `GET /routines` → listar mis rutinas
   - `PUT /routines/{id}` → editar rutina
   - `DELETE /routines/{id}` → eliminar rutina
   - `GET /routines/{id}` → ver detalles con ejercicios

**Screens Frontend (React Native):**

1. `LoginScreen.js` → email + password
2. `RegisterScreen.js` → crear cuenta
3. `HomeScreen.js` → dashboard principal
4. `RoutinesListScreen.js` → listar rutinas + botón crear
5. `CreateRoutineScreen.js` → selector visual de ejercicios
6. `ProfileScreen.js` → datos usuario

**Seeding de Ejercicios:**
```
Muscle Groups: chest, back, shoulders, arms, legs, core, glutes

Ejemplos:
- Bench Press (chest)
- Barbell Row (back)
- Military Press (shoulders)
- Squat (legs)
- Pull-ups (back)
- Plank (core)
- Hip Thrusts (glutes)
```

---

### **Semana 3: Tracking + Visualización**

**Objetivos:**
- Tracking en tiempo real de sets/reps/peso
- Mapa visual de grupos musculares
- Gráficos de progreso

**Endpoints Backend:**

1. Workouts:
   - `POST /workouts` → iniciar workout con una rutina
   - `PUT /workouts/{id}` → guardar sets completados
   - `GET /workouts/history` → historial últimos 20
   - `GET /workouts/{id}/stats` → estadísticas por ejercicio
   - `GET /analytics/weekly` → resumen semanal

2. Estructura workout en BD:
```json
{
  "id": 1,
  "user_id": 1,
  "routine_id": 1,
  "date": "2025-01-15",
  "exercises_completed": [
    {
      "exercise_id": 1,
      "exercise_name": "Bench Press",
      "sets": [
        {"reps": 10, "weight": 20, "completed": true},
        {"reps": 10, "weight": 20, "completed": true},
        {"reps": 8, "weight": 20, "completed": true}
      ]
    }
  ]
}
```

**Screens Frontend:**

1. `WorkoutScreen.js`:
   - Mostrar ejercicios de la rutina actual
   - Formulario para cada ejercicio (sets, reps, weight)
   - Botón "Completar set"
   - Botón "Finalizar workout"
   - LocalStorage para guardar en progreso

2. `MuscleGroupVisual.js`:
   - SVG/Canvas con silueta de cuerpo
   - Mostrar grupos musculares en colores según uso
   - Actualizar al cambiar workout

3. `StatsScreen.js`:
   - Gráfico de progreso de peso por ejercicio
   - Tabla con Personal Records (PRs)
   - Historial de últimos 10 workouts

4. `WorkoutHistoryScreen.js`:
   - Listar workouts pasados
   - Expandir para ver detalles

---

### **Semana 4: Goals + Polish**

**Objetivos:**
- Sistema de metas
- UI/UX completa
- Testing básico
- Deployment

**Endpoints Backend:**

1. Goals:
   - `POST /goals` → crear meta (ej: "100kg en bench")
   - `GET /goals` → mis metas activas
   - `PUT /goals/{id}/progress` → actualizar progreso
   - `GET /goals/{id}` → detalles + progreso

2. Analytics:
   - `GET /analytics/muscle-groups` → qué grupos se entrenaron esta semana
   - `GET /analytics/personal-records` → top lifts

**Screens Frontend:**

1. `GoalsScreen.js`:
   - Crear meta (nombre, target weight/reps, ejercicio)
   - Ver progreso visual (barra de progreso)
   - Notificaciones cuando se alcanzan

2. `DashboardScreen.js` mejorado:
   - Resumen del día
   - Próxima sesión programada
   - Top 3 ejercicios más entrenados
   - Progreso hacia metas

**Pulido General:**
- Manejo de errores consistente
- Loading states en todas las operaciones
- Validaciones en formularios
- Diseño responsive
- Optimización de imágenes

---

## 📦 Estructura Detallada Backend

### `requirements.txt`
```
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
python-dotenv==1.0.0
pydantic==2.5.0
passlib==1.7.4
python-jose==3.3.0
python-multipart==0.0.6
```

### `.env` (ejemplo)
```
DATABASE_URL=sqlite:///./gym_tracker.db
SECRET_KEY=tu-secret-key-cambiar-en-produccion
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Modelos SQLAlchemy Completos

```python
# models/user.py
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    routines = relationship("Routine", back_populates="user")
    workouts = relationship("Workout", back_populates="user")
    goals = relationship("Goal", back_populates="user")

# models/exercise.py
class Exercise(Base):
    __tablename__ = "exercises"
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    muscle_group = Column(String)  # chest, back, shoulders, arms, legs, core, glutes
    description = Column(String, nullable=True)
    default_sets = Column(Integer, default=3)
    default_reps = Column(Integer, default=10)
    created_at = Column(DateTime, default=datetime.utcnow)

# models/routine.py
class Routine(Base):
    __tablename__ = "routines"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String)
    exercises_ids = Column(JSON)  # [1, 2, 5]
    created_at = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="routines")
    workouts = relationship("Workout", back_populates="routine")

# models/workout.py
class Workout(Base):
    __tablename__ = "workouts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    routine_id = Column(Integer, ForeignKey("routines.id"))
    date = Column(DateTime, default=datetime.utcnow)
    exercises_data = Column(JSON)  # datos sets/reps/weights
    completed_at = Column(DateTime, nullable=True)
    user = relationship("User", back_populates="workouts")
    routine = relationship("Routine", back_populates="workouts")

# models/goal.py
class Goal(Base):
    __tablename__ = "goals"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    exercise_id = Column(Integer, ForeignKey("exercises.id"))
    target_weight = Column(Float, nullable=True)
    target_reps = Column(Integer, nullable=True)
    current_progress = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="goals")
```

---

## 💪 Datos Pre-hechos (Seeding)

```python
EXERCISES = [
    # Pecho
    {"name": "Bench Press", "muscle_group": "chest", "default_sets": 4, "default_reps": 8},
    {"name": "Incline Dumbbell Press", "muscle_group": "chest", "default_sets": 3, "default_reps": 10},
    {"name": "Cable Flies", "muscle_group": "chest", "default_sets": 3, "default_reps": 12},
    
    # Espalda
    {"name": "Barbell Row", "muscle_group": "back", "default_sets": 4, "default_reps": 6},
    {"name": "Pull-ups", "muscle_group": "back", "default_sets": 3, "default_reps": 8},
    {"name": "Lat Pulldown", "muscle_group": "back", "default_sets": 3, "default_reps": 10},
    
    # Hombros
    {"name": "Military Press", "muscle_group": "shoulders", "default_sets": 3, "default_reps": 8},
    {"name": "Lateral Raises", "muscle_group": "shoulders", "default_sets": 3, "default_reps": 12},
    
    # Brazos
    {"name": "Barbell Curl", "muscle_group": "arms", "default_sets": 3, "default_reps": 10},
    {"name": "Tricep Dips", "muscle_group": "arms", "default_sets": 3, "default_reps": 8},
    
    # Piernas
    {"name": "Squat", "muscle_group": "legs", "default_sets": 4, "default_reps": 6},
    {"name": "Leg Press", "muscle_group": "legs", "default_sets": 3, "default_reps": 10},
    {"name": "Leg Curl", "muscle_group": "legs", "default_sets": 3, "default_reps": 12},
    
    # Core
    {"name": "Plank", "muscle_group": "core", "default_sets": 3, "default_reps": 60},
    {"name": "Ab Wheel", "muscle_group": "core", "default_sets": 3, "default_reps": 10},
    
    # Glúteos
    {"name": "Hip Thrusts", "muscle_group": "glutes", "default_sets": 3, "default_reps": 10},
    {"name": "Bulgarian Split Squat", "muscle_group": "glutes", "default_sets": 3, "default_reps": 8},
]
```

---

## 📱 Estructura Frontend (React Native + Expo)

```
gym-tracker-app/
├── App.js
├── app.json
├── package.json
├── navigation/
│   └── Navigation.js (Stack + Tab navigator)
├── screens/
│   ├── Auth/
│   │   ├── LoginScreen.js
│   │   └── RegisterScreen.js
│   ├── Home/
│   │   └── HomeScreen.js (Dashboard)
│   ├── Routines/
│   │   ├── RoutinesListScreen.js
│   │   ├── CreateRoutineScreen.js
│   │   └── RoutineDetailScreen.js
│   ├── Workouts/
│   │   ├── WorkoutScreen.js (Tracking actual)
│   │   ├── WorkoutHistoryScreen.js
│   │   └── StatsScreen.js
│   ├── Goals/
│   │   └── GoalsScreen.js
│   ├── Analytics/
│   │   ├── MuscleGroupVisual.js
│   │   ├── ProgressCharts.js
│   │   └── AnalyticsScreen.js
│   └── Profile/
│       └── ProfileScreen.js
├── components/
│   ├── ExerciseCard.js
│   ├── WorkoutForm.js
│   ├── MuscleGroupVisual.js
│   ├── ProgressBar.js
│   └── LoadingSpinner.js
├── api/
│   └── client.js (axios wrapper)
├── context/
│   ├── AuthContext.js
│   └── WorkoutContext.js
├── hooks/
│   ├── useAuth.js
│   └── useWorkout.js
├── utils/
│   ├── storage.js (AsyncStorage)
│   └── helpers.js
└── constants/
    └── colors.js
```

---

## 🎨 Colores para Grupos Musculares

```
- Pecho: #E74C3C (Rojo)
- Espalda: #3498DB (Azul)
- Hombros: #9B59B6 (Púrpura)
- Brazos: #F39C12 (Naranja)
- Piernas: #27AE60 (Verde)
- Core: #E67E22 (Naranja oscuro)
- Glúteos: #C0392B (Rojo oscuro)
```

---

## ✅ MVP Mínimo Viable (Semana 1-2)

**Focus para ir rápido:**

1. ✅ Auth (login/registro)
2. ✅ Ver lista de ejercicios
3. ✅ Crear una rutina
4. ✅ Iniciar workout + trackear sets/reps/peso
5. ✅ Ver historial de workouts

Gráficos y body map pueden esperar a versión 2.

---

## 🚀 Próximos Pasos

1. Crear estructura de carpetas
2. Instalar dependencias
3. Crear `.env`
4. Implementar modelos DB
5. Implementar auth endpoints
6. Conectar frontend
7. Iterar según feedback

---

## 📝 Notas Importantes

- **DB SQLite**: Cambiar a PostgreSQL en producción
- **JWT**: Cambiar SECRET_KEY en producción
- **CORS**: Configurar dominios permitidos según ambiente
- **Rate limiting**: Considerar agregar en semana 4
- **Testing**: Agregar pytest para endpoints críticos
- **Deployment**: Backend en Render/Railway, Frontend en Expo/Vercel

---

## 🎯 Decisiones de Diseño

- **JSON para ejercicios_ids en Routine**: Simplifica relación N:N
- **SQLite en desarrollo**: Facilita setup local sin dependencias externas
- **Expo**: No necesita compilación nativa, testea en múltiples plataformas
- **LocalStorage en app**: Permite seguir usando app sin conexión brevemente
- **Muscle groups como STRING**: Facilita filtros y visualización

