# H.E.R.O. Gold Fitness Challenge App

App de seguimiento para el método **H.E.R.O. Gold** orientado a IFBB Fitness Challenge.

## Funciones principales

- Plan personalizado de 16 semanas.
- 80 sesiones y más de 400 ejercicios.
- Checklist por ejercicio.
- Registro de reps reales y notas.
- Temporizador con sonido para estaciones de 2:00, descansos y EMOM.
- Registro de tests oficiales por estación.
- HERO Score: reps válidas menos reps inválidas.
- Diseño premium oscuro tipo sport-tech.
- Base PWA: manifest, service worker e ícono.
- Modo local-first con backup/exportación para progreso.

## Ejecutar localmente

```bash
pip install -r requirements.txt
python app.py
```

Abrir en el navegador:

```text
http://localhost:5000
```

## Estructura

```text
app.py                    Backend Flask/API local
plan_data.py              Generador del plan H.E.R.O.
static/index.html         Frontend premium de la app
static/plan.json          Plan estático para modo PWA/deploy
static/manifest.webmanifest
static/sw.js
static/icon.svg
```

## Progreso y datos

En local Flask, el archivo `hero_data.json` puede guardar progreso de prueba. Ese archivo está excluido de Git por privacidad.

En la app/PWA, el progreso se orienta a almacenamiento local del dispositivo (`localStorage`/`IndexedDB`) con exportación/importación de backup.

## Deploy futuro

Para Vercel/Netlify/GitHub Pages, la app puede evolucionar hacia frontend estático usando `static/plan.json`. Para sincronización multi-dispositivo se recomienda Supabase/Firebase en una fase posterior.

## Método H.E.R.O.

- **H** — High-Performance Hybrid Strength
- **E** — Efficiency Under Fatigue
- **R** — Reactive Power & Resilience
- **O** — Operational Competition Mastery
