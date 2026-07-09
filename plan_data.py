"""
Plan H.E.R.O. Gold IFBB Fitness Challenge - 16 semanas
Datos del plan programáticamente generados a partir del documento oficial.
Atleta: M, 32a, 72kg, 1.64m | Días: L, M, J, V, S | Enfoque Gold directo.
"""

WARMUPS = {
    "L": ["Movilidad torácica + Band pull-aparts 2x20", "Face pulls 2x20",
          "Rotación externa 2x15/lado", "Scapular pull-ups 2x8", "Dead hang 2x20s"],
    "M": ["Movilidad tobillo/cadera", "Sentadilla libre", "Goblet squat 2x10 ligero"],
    "J": ["Rotación externa banda 3x15", "Scapular push-ups 3x12", "Wall slides 3x10", "Face pulls 3x15"],
    "V": ["Bisagra cadera", "Movilidad hombro", "Burpee sin carga 5 reps", "Clean ligero 2x5"],
    "S": ["10 min movilidad general", "3 rounds: 10 squats + 5 push-ups + 5 pull-ups + 30s plank"]
}


def _ex(name, sets, reps, rest, cat="traccion", notes="", station_sec=None):
    e = {"name": name, "sets": sets, "reps": reps if isinstance(reps, str) else str(reps),
         "rest_sec": rest, "category": cat, "notes": notes}
    if station_sec:
        e["is_station"] = True
        e["station_sec"] = station_sec
    return e


def _rest_block():
    return {"name": "Descanso/transición", "sets": 1, "reps": "2:00", "rest_sec": 0,
            "category": "descanso", "is_rest": True, "notes": "Respira, hidrátate."}


def _mob_block():
    return {"name": "Movilidad + videoanálisis", "sets": 1, "reps": "10-15 min",
            "rest_sec": 0, "category": "recuperación", "notes": "Revisa video. Anota molestias."}


def _week(b, label, L, Ma, J, V, S):
    return {
        "block": b, "week_label": label,
        "days": [
            {"day": "Lunes", "focus": L.get("f", "Pull + Toes-to-Bar"), "warmup": WARMUPS["L"], "exercises": L["e"]},
            {"day": "Martes", "focus": Ma.get("f", "Piernas + Lunges"), "warmup": WARMUPS["M"], "exercises": Ma["e"]},
            {"day": "Jueves", "focus": J.get("f", "Push + Dips"), "warmup": WARMUPS["J"], "exercises": J["e"]},
            {"day": "Viernes", "focus": V.get("f", "KB + Devil Press + potencia"), "warmup": WARMUPS["V"], "exercises": V["e"]},
            {"day": "Sábado", "focus": S.get("f", "Simulación"), "warmup": WARMUPS["S"], "exercises": S["e"]},
        ]
    }


def _build():
    B1 = "Bloque 1 — Base Gold técnica y estructural"
    B2 = "Bloque 2 — Fuerza específica Gold"
    B3 = "Bloque 3 — Conversión a resistencia competitiva"
    B4 = "Bloque 4 — Precompetencia Gold"

    weeks = {}

    # SEM 1 (TEST INICIAL — ya detallada arriba, la pongo aquí como dict)
    weeks[1] = _week(B1, "Semana 1 — Test inicial HERO Baseline",
        L={"f": "Pull + TTB técnico (test pull-ups 2:00)", "e": [
            _ex("Pull-ups estrictos", 5, "5", 150, "traccion", "Codos bloqueados, barbilla clara, sin kip."),
            _ex("Pull-ups pausa abajo", 4, "4", 150, "traccion", "Pausa 1s colgadura."),
            _ex("Remo con barra", 4, "8-10", 120, "traccion"),
            _ex("Jalón/remo unilateral", 3, "12", 90, "traccion"),
            _ex("Hanging knee raises", 3, "10", 90, "core"),
            _ex("Toes-to-bar limpios", 6, "3-5", 90, "core", "Ambos pies simultáneo."),
            _ex("Hollow body hold", 4, "20-30s", 60, "core", "Espalda pegada al suelo."),
            _ex("HERO Baseline: Pull-ups 2:00", 1, "MAX", 0, "test", "Registra SOLO reps válidas.", 120),
        ]},
        Ma={"f": "Piernas + Lunges (base técnica)", "e": [
            _ex("Sentadilla frontal/trasera", 5, "5", 180, "pierna", "Profundidad completa."),
            _ex("Walking lunges barra (20-30kg)", 4, "20-30 pasos", 150, "pierna", "Rodilla toca suelo. Técnica primero."),
            _ex("Peso muerto rumano", 4, "8", 120, "pierna"),
            _ex("Bulgarian split squat", 3, "8/pierna", 90, "pierna"),
            _ex("Gemelos + tibial", 3, "20", 60, "pierna"),
            _ex("Zona 2 aeróbico", 1, "20-30 min", 0, "cardio", "Bici/remo/caminata. Respira nasal."),
        ]},
        J={"f": "Push + Dips (test dips 2:00 70%)", "e": [
            _ex("Dips estrictos", 5, "8", 150, "empuje", "Pausa 1s arriba. Piernas al frente. Sin balanceo."),
            _ex("Dips pausa arriba", 4, "6", 150, "empuje", "Bloqueo visible."),
            _ex("Press militar moderado", 4, "6", 120, "empuje", "Sin piernas. Codos ligeramente al frente."),
            _ex("Flexiones tempo 3-1-1", 3, "12-15", 90, "empuje", "Bajada 3s."),
            _ex("Tríceps cuerda/banda", 3, "15", 60, "empuje"),
            _ex("Test Dips 2:00 al 70%", 1, "MAX", 0, "test", "No al fallo. Ritmo sostenible.", 120),
        ]},
        V={"f": "KB + Devil Press (test Devil 2:00 60-70%)", "e": [
            _ex("Box jumps / squat jumps", 5, "3", 60, "potencia", "Aterriza suave."),
            _ex("KB Squat & Pull técnico (24kg)", 5, "8-10", 90, "metabólico", "Toca suelo + extensión + tirón pecho."),
            _ex("Devil Press segmentado (2x10kg)", 5, "5", 120, "metabólico", "No snatch directo."),
            _ex("KB swings", 5, "12", 60, "metabólico"),
            _ex("Farmer carry", 4, "30-40m", 60, "agarre"),
            _ex("Test Devil Press 2:00 al 60-70%", 1, "MAX", 0, "test", "Registra reps y sensación de hombros.", 120),
        ]},
        S={"f": "Simulación parcial A (Pull / KB / Dips)", "e": [
            _ex("TEST Pull-ups 2:00", 1, "MAX", 120, "test", "HERO BASELINE. Registra reps válidas.", 120),
            _rest_block(),
            _ex("TEST KB Squat & Pull 32kg 2:00", 1, "MAX", 120, "test", "Registra reps válidas.", 120),
            _rest_block(),
            _ex("TEST Dips 2:00", 1, "MAX", 0, "test", "Registra reps válidas.", 120),
            _mob_block(),
        ]})

    # SEM 2 — Test parcial B
    weeks[2] = _week(B1, "Semana 2 — Test parcial B (Lunges/TTB/Devil) + volumen técnico",
        L={"e": [
            _ex("Pull-ups estrictos", 5, "5", 150), _ex("Pull-ups pausa", 4, "4", 150),
            _ex("Remo pesado", 4, "6-8", 120), _ex("Toes-to-bar técnico", 6, "3-4", 90, "core"),
            _ex("Towel hang", 3, "25s", 60, "agarre"),
            _ex("Pull-ups 2:00 al 70%", 2, "MAX", 180, "test", "2 rondas con descanso. Sin fallo.", 120),
        ]},
        Ma={"e": [
            _ex("Sentadilla", 5, "5", 180), _ex("Walking lunges 30-40kg", 4, "30-40 pasos", 150, "pierna"),
            _ex("PM rumano", 4, "8", 120), _ex("Bulgarian", 3, "8/pierna", 90),
            _ex("Zona 2", 1, "25 min", 0, "cardio"),
        ]},
        J={"e": [
            _ex("Dips estrictos", 5, "8", 150), _ex("Dips pausa", 4, "6", 150),
            _ex("Press militar", 4, "6", 120), _ex("Flexiones plio suaves", 3, "3", 60, "potencia", "Solo si hombro OK."),
            _ex("Tríceps + rotadores", 3, "15", 60),
        ]},
        V={"e": [
            _ex("Squat jumps", 5, "3", 60, "potencia"),
            _ex("KB Squat & Pull (24-28kg)", 5, "8", 90, "metabólico"),
            _ex("Devil Press (2x10-12kg)", 6, "5", 120, "metabólico"),
            _ex("KB swings", 5, "12", 60, "metabólico"),
            _ex("Test KB Squat & Pull 2:00", 1, "MAX", 0, "test", "Marca de referencia.", 120),
        ]},
        S={"f": "Simulación parcial B (Lunges/TTB/Devil) — HERO Baseline Test 2", "e": [
            _ex("TEST Walking Lunges 50kg 2:00", 1, "MAX", 120, "test", "REGISTRA REPS. Rodilla toca suelo.", 120),
            _rest_block(),
            _ex("TEST Toes-to-Bar 2:00", 1, "MAX", 120, "test", "REGISTRA REPS VÁLIDAS.", 120),
            _rest_block(),
            _ex("TEST Devil Press 2x15kg 2:00", 1, "MAX", 0, "test", "REGISTRA. Anota técnica y hombros.", 120),
            _mob_block(),
        ]})

    # BLOQUE 1 cont. — SEM 3-4: técnica + volumen estable
    weeks[3] = _week(B1, "Semana 3 — Técnica + volumen estable",
        L={"e": [_ex("Pull-ups", 5, "5", 150), _ex("Pull-ups pausa", 4, "4", 150),
                 _ex("Remo pesado", 4, "6-8", 120), _ex("Toes-to-bar", 6, "4-5", 90, "core"),
                 _ex("Hollow hold", 3, "30s", 60, "core")]},
        Ma={"e": [_ex("Sentadilla", 5, "5", 180), _ex("Walking lunges 40kg", 4, "40 pasos", 150, "pierna"),
                  _ex("PM rumano", 4, "8", 120), _ex("Bulgarian", 3, "8/pierna", 90), _ex("Zona 2", 1, "25 min", 0, "cardio")]},
        J={"e": [_ex("Dips estrictos", 5, "8", 150), _ex("Dips pausa", 4, "6", 150), _ex("Press militar", 4, "6", 120),
                 _ex("Flexiones tempo", 3, "12", 90, "empuje"), _ex("Tríceps", 3, "15", 60)]},
        V={"e": [_ex("Box jumps", 5, "3", 60, "potencia"), _ex("KB Squat & Pull (28kg)", 5, "8", 90, "metabólico"),
                 _ex("Devil Press (2x12kg)", 6, "5", 120, "metabólico"), _ex("KB swings", 5, "12", 60, "metabólico"),
                 _ex("Farmer carry", 4, "40m", 60, "agarre")]},
        S={"f": "Simulación 3 estaciones (Pull/KB/Dips) 80%", "e": [
            _ex("Pull-ups 2:00 al 80%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00 al 80%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00 al 80%", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[4] = _week(B1, "Semana 4 — Consolidación técnica (Lunges/TTB/Devil) 80% + deload ligero",
        L={"e": [_ex("Pull-ups", 5, "5", 150), _ex("Pull-ups pausa", 4, "5", 150), _ex("Remo", 4, "8", 120),
                 _ex("Toes-to-bar", 8, "4", 90, "core"), _ex("Hang", 3, "30s", 60, "agarre")]},
        Ma={"e": [_ex("Sentadilla", 5, "5", 180), _ex("Lunges 50kg técnica", 4, "20 pasos", 150, "pierna"),
                  _ex("PM rumano", 4, "8", 120), _ex("Bulgarian", 3, "8/pierna", 90), _ex("Zona 2", 1, "30 min", 0, "cardio")]},
        J={"e": [_ex("Dips estrictos", 5, "8", 150), _ex("Dips pausa", 4, "6", 150), _ex("Press militar", 4, "6", 120),
                 _ex("Flexiones plio", 5, "3", 60, "potencia"), _ex("Rotadores", 3, "15", 60)]},
        V={"e": [_ex("Box jumps", 5, "3", 60, "potencia"), _ex("KB Squat & Pull 32kg", 5, "6", 90, "metabólico"),
                 _ex("Devil Press 2x15kg", 5, "5", 120, "metabólico"), _ex("KB swings", 5, "12", 60, "metabólico")]},
        S={"f": "Simulación 3 estaciones (Lunges/TTB/Devil) 80%", "e": [
            _ex("Walking Lunges 50kg 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2x15kg 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    # BLOQUE 2 — SEM 5-8: Fuerza específica
    L5 = {"e": [_ex("Pull-ups estrictos", 4, "6", 150), _ex("Dominada last (5-10kg)", 5, "3-5", 180),
                _ex("Pull-ups sin lastre", 3, "MAX-2", 150, "traccion", "Deja 2 reps en reserva."),
                _ex("Remo pesado", 4, "6-8", 120), _ex("Toes-to-bar", 8, "4-6", 90, "core"),
                _ex("Dead hang", 4, "30s", 60, "agarre")]}
    weeks[5] = _week(B2, "Semana 5 — Fuerza Pull (lastre) + circuito 4 estaciones",
        L5,
        Ma={"e": [_ex("Sentadilla", 5, "3-5", 180), _ex("Walking lunges 50kg", 5, "30-45s/bloque", 150, "pierna"),
                  _ex("Trap bar/PM rumano", 4, "5-8", 120), _ex("Step-ups pesados", 3, "8/pierna", 90),
                  _ex("Zona 2", 1, "25-35 min", 0, "cardio")]},
        J={"e": [_ex("Dips estrictos", 4, "10", 150), _ex("Fondos last (10kg)", 5, "3-5", 180),
                 _ex("Press militar", 4, "5", 120), _ex("Flexiones plio", 5, "3", 60, "potencia"),
                 _ex("Face pulls", 4, "20", 60), _ex("Rot externa", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 32kg", 6, "10-12", 90, "metabólico"),
                 _ex("Devil Press 2x15kg", 6, "6-8", 120, "metabólico"),
                 _ex("KB swing", 5, "15", 60, "metabólico"), _ex("Med ball slams", 5, "8", 60, "potencia"),
                 _ex("Farmer carry pesado", 5, "30m", 60, "agarre")]},
        S={"f": "Circuito 4 estaciones 80-85%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[6] = _week(B2, "Semana 6 — Fuerza Pull + circuito 4 (KB/Lunges/TTB/Devil)",
        L5,
        Ma={"e": [_ex("Sentadilla", 5, "5", 180), _ex("Walking lunges 50kg", 5, "30-45s/bloque", 150, "pierna"),
                  _ex("Trap bar/PM", 4, "5-8", 120), _ex("Bulgarian", 3, "8/pierna", 90), _ex("Zona 2", 1, "30 min", 0, "cardio")]},
        J={"e": [_ex("Dips estrictos", 4, "10", 150), _ex("Fondos last", 5, "3-5", 180), _ex("Press militar", 4, "5", 120),
                 _ex("Flexiones plio", 5, "3", 60, "potencia"), _ex("Face pulls", 4, "20", 60), _ex("Rot externa", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 32kg", 6, "10-12", 90, "metabólico"), _ex("Devil Press 2x15kg", 6, "6-8", 120, "metabólico"),
                 _ex("KB swing", 5, "15", 60, "metabólico"), _ex("Med ball slams", 5, "8", 60, "potencia"),
                 _ex("Farmer carry", 5, "30m", 60, "agarre")]},
        S={"f": "Circuito 4 estaciones (KB/Lunges/TTB/Devil) 80-85%", "e": [
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 50kg 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[7] = _week(B2, "Semana 7 — Fuerza Pull + circuito 4 (Pull/Dips/Lunges/Devil) 85%",
        L5,
        Ma={"e": [_ex("Sentadilla", 5, "3-5", 180), _ex("Walking lunges 50kg", 5, "30-45s/bloque", 150, "pierna"),
                  _ex("Trap bar", 4, "5-8", 120), _ex("Step-ups pesados", 3, "8/pierna", 90), _ex("Zona 2", 1, "30 min", 0, "cardio")]},
        J={"e": [_ex("Dips estrictos", 4, "10", 150), _ex("Fondos last", 5, "3-5", 180), _ex("Press militar", 4, "5", 120),
                 _ex("Flexiones plio", 5, "3", 60, "potencia"), _ex("Face pulls", 4, "20", 60)]},
        V={"e": [_ex("KB Squat & Pull 32kg", 6, "10-12", 90, "metabólico"), _ex("Devil Press 2x15kg", 6, "6-8", 120, "metabólico"),
                 _ex("KB swing", 5, "15", 60, "metabólico"), _ex("Med ball slams", 5, "8", 60, "potencia"),
                 _ex("Farmer carry", 5, "30m", 60, "agarre")]},
        S={"f": "Circuito 4 estaciones (Pull/Dips/Lunges/Devil) 85%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[8] = _week(B2, "Semana 8 — Deload relativo (3 estaciones 70%)",
        L={"e": [_ex("Pull-ups", 3, "5", 150), _ex("Remo", 3, "8", 120), _ex("Toes-to-bar", 5, "4", 90, "core"),
                 _ex("Prehab hombro", 3, "15", 60, "recuperación", "Face pulls + rotación externa")]},
        Ma={"e": [_ex("Sentadilla", 3, "5", 180), _ex("Lunges 40kg", 3, "20 pasos", 150, "pierna"),
                  _ex("PM rumano", 3, "8", 120), _ex("Zona 2", 1, "25 min", 0, "cardio")]},
        J={"e": [_ex("Dips", 3, "8", 150), _ex("Press militar ligero", 3, "6", 120), _ex("Rotadores", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 24kg", 3, "8", 90, "metabólico"), _ex("Devil Press 2x12kg", 3, "5", 120, "metabólico"),
                 _ex("KB swing", 3, "12", 60, "metabólico")]},
        S={"f": "Deload: 3 estaciones 70%, técnica pura", "e": [
            _ex("Pull-ups 2:00 al 70%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00 al 70%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00 al 70%", 1, "MAX", 0, "test", 120), _mob_block()]})

    # BLOQUE 3 — SEM 9-12: Conversión a resistencia
    weeks[9] = _week(B3, "Semana 9 — Conversión: EMOM + circuito 5 estaciones 85%",
        L={"e": [_ex("Pull-ups EMOM 10min", 1, "4-6/min", 600, "test", "10 min. 4-6 reps perfectas por minuto.", None),
                 _ex("Pull-ups 2:00", 1, "MAX", 0, "test", "Marca válida.", 120),
                 _ex("Toes-to-Bar EMOM 10min", 1, "4-6/min", 600, "test", None, None),
                 _ex("Toes-to-Bar 2:00", 1, "MAX", 0, "test", "Mini-series.", 120),
                 _ex("Remo ligero", 3, "12", 90, "traccion"), _ex("Prehab hombro", 3, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Walking lunges 50kg", 3, "2:00 bloques", 300, "test", "Descanso 4-5 min entre bloques.", 120),
                  _ex("Sentadilla ligera", 3, "5", 120, "pierna"),
                  _ex("Bike intervals", 8, "30s on/90s off", 120, "cardio", "8 x 30s fuerte."),
                  _ex("Core anti-rotación", 3, "12", 90, "core")]},
        J={"e": [_ex("Dips EMOM 10min", 1, "6-10/min", 600, "test", None, None),
                 _ex("Dips 2:00", 1, "MAX", 0, "test", "Marca válida.", 120),
                 _ex("Press militar ligero", 3, "8", 90), _ex("Flexiones plio", 5, "3", 60, "potencia"),
                 _ex("Rot externa + serrato", 3, "15", 60, "recuperación")]},
        V={"e": [_ex("KB Squat & Pull 2:00", 1, "MAX", 240, "test", 120),
                 _ex("Devil Press 2:00", 1, "MAX", 240, "test", 120),
                 _ex("KB Squat & Pull 2:00 (ronda 2)", 1, "MAX", 0, "test", "Solo si técnica limpia.", 120),
                 _ex("Farmer carry", 3, "40m", 60, "agarre")]},
        S={"f": "Circuito 5 estaciones 85%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[10] = _week(B3, "Semana 10 — Conversión: circuito 6 estaciones 85%",
        L=L5, Ma={"e": [_ex("Walking lunges 50kg", 4, "2:00", 240, "test", 120),
                        _ex("Sentadilla", 3, "5", 120), _ex("Bike", 1, "20 min zone2", 0, "cardio")]},
        J={"e": [_ex("Dips EMOM 10min", 1, "6-10/min", 600, "test", None, None), _ex("Dips 2:00", 1, "MAX", 0, "test", None, 120),
                 _ex("Press militar", 3, "8", 90), _ex("Rotadores", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 2:00", 1, "MAX", 240, "test", 120), _ex("Devil Press 2:00", 1, "MAX", 240, "test", 120),
                 _ex("KB swing", 3, "15", 60, "metabólico")]},
        S={"f": "Circuito 6 estaciones 85% — formato completo", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[11] = _week(B3, "Semana 11 — Circuito 6 estaciones 90%",
        L={"e": [_ex("Pull-ups EMOM 10min", 1, "4-6/min", 600, "test", None, None),
                 _ex("Toes-to-Bar EMOM 10min", 1, "4-6/min", 600, "test", None, None),
                 _ex("Remo", 3, "10", 90, "traccion"), _ex("Prehab", 3, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Walking lunges 50kg", 4, "2:00", 240, "test", 120), _ex("Sentadilla", 3, "5", 120),
                  _ex("Bike", 1, "20 min", 0, "cardio")]},
        J={"e": [_ex("Dips EMOM 10min", 1, "6-10/min", 600, "test", None, None), _ex("Dips 2:00", 1, "MAX", 0, "test", None, 120),
                 _ex("Press militar", 3, "8", 90), _ex("Rotadores", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 2:00", 1, "MAX", 240, "test", 120), _ex("Devil Press 2:00", 1, "MAX", 240, "test", 120),
                 _ex("KB swing", 3, "15", 60, "metabólico")]},
        S={"f": "Circuito 6 estaciones 90%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[12] = _week(B3, "Semana 12 — Deload (4 estaciones 70%)",
        L={"e": [_ex("Pull-ups", 3, "5", 150), _ex("Toes-to-bar", 3, "5", 90, "core"), _ex("Prehab", 3, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Lunges 40kg", 3, "1:30", 180, "test", 90), _ex("Sentadilla", 3, "5", 120), _ex("Zona 2", 1, "20 min", 0, "cardio")]},
        J={"e": [_ex("Dips", 3, "8", 150), _ex("Press militar ligero", 3, "6", 90), _ex("Rotadores", 3, "15", 60)]},
        V={"e": [_ex("KB Squat & Pull 24kg", 3, "8", 90, "metabólico"), _ex("Devil Press 2x12kg", 3, "8", 120, "metabólico")]},
        S={"f": "Deload: 4 estaciones 70%", "e": [
            _ex("Pull-ups 2:00 70%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00 70%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00 70%", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00 70%", 1, "MAX", 0, "test", 120), _mob_block()]})

    # BLOQUE 4 — SEM 13-16: Precompetencia
    weeks[13] = _week(B4, "Semana 13 — Técnica + circuito completo",
        L={"e": [_ex("Pull-ups explosivos estrictos", 5, "4", 120, "potencia"),
                 _ex("Dominada last ligera", 3, "3", 150), _ex("Toes-to-bar", 6, "5", 90, "core"),
                 _ex("Agarre corto", 3, "20s", 60, "agarre"), _ex("Prehab", 3, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Sentadilla", 3, "3", 180), _ex("Walking lunges 50kg", 2, "2:00", 300, "test", 120),
                  _ex("Zona 2", 1, "20 min", 0, "cardio"), _ex("Movilidad", 1, "10 min", 0, "recuperación")]},
        J={"e": [_ex("Dips", 5, "6", 150), _ex("Fondos last ligero", 3, "3", 150), _ex("Press militar ligero", 3, "5", 90),
                 _ex("Hombro saludable", 3, "15", 60, "recuperación")]},
        V={"e": [_ex("KB Squat & Pull 2:00", 1, "MAX", 240, "test", 120),
                 _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120)]},
        S={"f": "Simulación Gold completa 90%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[14] = _week(B4, "Semana 14 — Simulación Gold completa 90%",
        L=L5, Ma={"e": [_ex("Sentadilla", 3, "3", 180), _ex("Lunges 50kg", 2, "2:00", 300, "test", 120),
                        _ex("Zona 2", 1, "20 min", 0, "cardio")]},
        J={"e": [_ex("Dips", 5, "6", 150), _ex("Fondos last ligero", 3, "3", 150), _ex("Press militar", 3, "5", 90),
                 _ex("Hombro", 3, "15", 60, "recuperación")]},
        V={"e": [_ex("KB Squat & Pull 2:00", 1, "MAX", 240, "test", 120),
                 _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120)]},
        S={"f": "Simulación Gold completa 90%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[15] = _week(B4, "Semana 15 — Simulación Gold completa 95%",
        L={"e": [_ex("Pull-ups técnica", 4, "4", 120), _ex("Toes-to-bar", 5, "5", 90, "core"), _ex("Prehab", 3, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Sentadilla", 3, "3", 180), _ex("Lunges 50kg", 1, "2:00", 180, "test", 120), _ex("Zona 2", 1, "15 min", 0, "cardio")]},
        J={"e": [_ex("Dips", 4, "6", 150), _ex("Press militar ligero", 3, "5", 90), _ex("Hombro", 3, "15", 60, "recuperación")]},
        V={"e": [_ex("KB Squat & Pull 2:00 técnica", 1, "MAX", 180, "test", 120),
                 _ex("Devil Press 2:00 técnica", 1, "MAX", 0, "test", 120)]},
        S={"f": "Simulación Gold completa 95%", "e": [
            _ex("Pull-ups 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120), _mob_block()]})

    weeks[16] = _week(B4, "Semana 16 — Puesta a punto y test final / competencia",
        L={"e": [_ex("Pull-ups técnica ligera", 3, "4", 120), _ex("Toes-to-bar", 3, "4", 90, "core"),
                 _ex("Prehab", 2, "15", 60, "recuperación")]},
        Ma={"e": [_ex("Mobes + activación", 1, "10 min", 0, "recuperación")]},
        J={"e": [_ex("Mini circuito 60%", 1, "3 estaciones x 1:00", 60, "test", "Pull-ups + Dips + KB corto.", 60)]},
        V={"e": [_ex("Descanso activo", 1, "15 min", 0, "recuperación", "Movilidad suave.")]},
        S={"f": "TEST FINAL / COMPETENCIA GOLD", "e": [
            _ex("Pull-ups 2:00 COMPETENCIA", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("KB Squat & Pull 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Dips 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Walking Lunges 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Toes-to-Bar 2:00", 1, "MAX", 120, "test", 120), _rest_block(),
            _ex("Devil Press 2:00", 1, "MAX", 0, "test", 120),
            _mob_block()]})

    return weeks


PLAN = _build()


# Estaciones oficiales Gold para scoring
STATIONS = {
    "pull_ups": "Pull-ups estrictos",
    "kb_squat_pull": "KB Squat & Pull 32kg",
    "dips": "Dips",
    "walking_lunges": "Walking Lunges 50kg",
    "toes_to_bar": "Toes-to-Bar",
    "devil_press": "Devil Press 2x15kg"
}


BLOCKS = {
    1: {"name": "Bloque 1 — Base Gold técnica y estructural", "weeks": [1,2,3,4],
        "goal": "Medir marcas reales en 2 min. Limpiar técnica. Preparar hombros. Mejorar toes-to-bar."},
    2: {"name": "Bloque 2 — Fuerza específica Gold", "weeks": [5,6,7,8],
        "goal": "Subir fuerza en dominadas y fondos. Mejorar lunges con 50kg. Reforzar cadera, core y agarre."},
    3: {"name": "Bloque 3 — Conversión a resistencia competitiva", "weeks": [9,10,11,12],
        "goal": "Convertir fuerza en repeticiones de 2 minutos. Trabajr pacing. Reducir reps nulas."},
    4: {"name": "Bloque 4 — Precompetencia Gold", "weeks": [13,14,15,16],
        "goal": "Simular circuito completo. Definir estrategia. Llegar fuerte, rápido y sin dolor."}
}


# Metas de rendimiento por estación
STATION_GOALS = {
    "pull_ups": {"baseline": "12-15 en frío", "target": "22-30 válidas en 2:00", "competitive": "30+"},
    "kb_squat_pull": {"baseline": "Medir", "target": "35-50 válidas en 2:00", "competitive": "50+"},
    "dips": {"baseline": "30 en frío", "target": "35-45 válidas en 2:00", "competitive": "45+"},
    "walking_lunges": {"baseline": "Completar 2:00 sin soltar", "target": "Ritmo estable", "competitive": "Ritmo alto"},
    "toes_to_bar": {"baseline": "15 reps", "target": "25-35 válidas en 2:00", "competitive": "35+"},
    "devil_press": {"baseline": "Técnica", "target": "Ritmo constante", "competitive": "Cierre fuerte en últimos 30s"}
}


if __name__ == "__main__":
    total = 0
    for w in range(1, 17):
        n = sum(len(d["exercises"]) for d in PLAN[w]["days"])
        total += n
        print(f"Semana {w}: {len(PLAN[w]['days'])} días, {n} ejercicios")
    print(f"TOTAL: {total} ejercicios en 16 semanas")
