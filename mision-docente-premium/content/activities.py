# -*- coding: utf-8 -*-
"""Actividades y solucionario argumentado — Misión Docente Premium."""

# Cada actividad: id, bloque, nivel (B/I/A), tipo, enunciado, opciones (opcional),
# respuesta, fundamento, pedagogia, distractores (opcional), errores_frecuentes

ACTIVITIES = [
    # --- B01 Constitución ---
    {
        "id": "A01", "bloque": "B01", "nivel": "B", "tipo": "VF",
        "enunciado": "El artículo 68 de la Constitución garantiza las libertades de enseñanza, aprendizaje, investigación y cátedra.",
        "respuesta": "Falso",
        "fundamento": "Esa garantía está en el artículo 27. El artículo 68 trata de establecimientos privados, participación de la comunidad educativa, idoneidad docente, profesionalización y derecho de los padres a escoger el tipo de educación.",
        "pedagogia": "Separar artículos evita confusiones en preguntas situacionales del concurso.",
        "errores": "Memorizar 'libertad de enseñanza = art. 68'."
    },
    {
        "id": "A02", "bloque": "B01", "nivel": "I", "tipo": "Caso",
        "enunciado": "Una estudiante es excluida de una actividad de proporcionalidad por su discapacidad. ¿Qué principios constitucionales aplicas y qué decisión tomas?",
        "respuesta": "Aplicar igualdad material (art. 13), prevalencia de derechos de la niñez (art. 44) y derecho a la educación (art. 67). Eliminar barreras y garantizar participación con apoyos; no excluir.",
        "fundamento": "Arts. 13, 44 y 67 CP. Se articula con Ley 1618 y Decreto 1421 para la vía operativa.",
        "pedagogia": "La decisión correcta combina garantía de derechos y diseño accesible de la actividad matemática.",
        "errores": "Justificar la exclusión por 'seguridad' o 'ritmo del grupo' sin agotar ajustes."
    },
    {
        "id": "A03", "bloque": "B01", "nivel": "A", "tipo": "SM",
        "enunciado": "En una IE oficial se discute si un docente puede negarse a enseñar un eje de estadística del plan de estudios alegando 'libertad de cátedra'. La opción más pertinente es:",
        "opciones": {
            "A": "Puede omitirlo porque el art. 27 protege la libertad de cátedra de forma absoluta.",
            "B": "La libertad de cátedra (art. 27) se ejerce dentro del marco constitucional, legal y del PEI/plan de estudios; no autoriza desconocer áreas y aprendizajes obligatorios.",
            "C": "Solo el Consejo Directivo puede autorizar omisiones curriculares sin límite legal.",
            "D": "El art. 68 permite a cada docente definir libremente qué áreas enseña."
        },
        "respuesta": "B",
        "fundamento": "Art. 27 CP (libertades) en tensión armónica con arts. 67–68 y Ley 115 (fines, áreas, PEI). La libertad no es absoluta frente a la función social de la educación.",
        "pedagogia": "En matemáticas, la autonomía didáctica existe para el cómo, no para eliminar el qué fundamental.",
        "distractores": {
            "A": "Absolutiza el art. 27.",
            "C": "Excede funciones del Consejo Directivo.",
            "D": "Malinterpreta el art. 68."
        },
        "errores": "Confundir autonomía didáctica con omisión curricular."
    },
    # --- B02 Ley 115 ---
    {
        "id": "A04", "bloque": "B02", "nivel": "B", "tipo": "Asociacion",
        "enunciado": "Asocia: (1) Art. 23  (2) Art. 73  (3) Art. 142  con: PEI / Matemáticas como área fundamental / Rector–Consejo Directivo–Consejo Académico.",
        "respuesta": "1→Matemáticas área fundamental; 2→PEI; 3→Gobierno escolar (rector, CD, CA).",
        "fundamento": "Ley 115 de 1994, arts. 23, 73 y 142.",
        "pedagogia": "Recuperación activa de anclajes numéricos.",
        "errores": "Asignar el gobierno escolar solo al rector."
    },
    {
        "id": "A05", "bloque": "B02", "nivel": "I", "tipo": "Caso",
        "enunciado": "El colegio quiere modificar su propuesta curricular de álgebra. ¿Qué instrumentos y actores debe considerar?",
        "respuesta": "PEI (art. 73), currículo y autonomía (76–77), plan de estudios (79), Consejo Académico y demás órganos del gobierno escolar (142), con participación de la comunidad según sus funciones.",
        "fundamento": "Ley 115 arts. 73, 76–77, 79, 142; reglamentación compilada en Decreto 1075 (origen Decreto 1860).",
        "pedagogia": "El cambio curricular es institucional, no individual.",
        "errores": "Modificar el plan solo con acuerdo informal entre docentes."
    },
    {
        "id": "A06", "bloque": "B02", "nivel": "A", "tipo": "SM",
        "enunciado": "Una IE sostiene que, por autonomía, puede eliminar matemáticas en básica para reforzar lectura. ¿Cuál análisis es correcto?",
        "opciones": {
            "A": "Es válido si lo aprueba el Consejo de Padres.",
            "B": "Es inválido: matemáticas es área fundamental (art. 23); la autonomía opera dentro de la ley.",
            "C": "Es válido si el PEI lo declara.",
            "D": "Solo el MEN puede definir áreas; la IE no tiene margen didáctico alguno."
        },
        "respuesta": "B",
        "fundamento": "Ley 115 art. 23 (áreas fundamentales) y arts. 76–77 (autonomía limitada).",
        "pedagogia": "Autonomía = cómo enseñar con calidad, no qué áreas borrar.",
        "distractores": {
            "A": "El Consejo de Padres no deroga el art. 23.",
            "C": "El PEI no puede contradecir la ley.",
            "D": "Niega indebidamente la autonomía didáctica legítima."
        },
        "errores": "Creer que el PEI está por encima de la ley."
    },
    # --- B03 Ley 1098 ---
    {
        "id": "A07", "bloque": "B03", "nivel": "B", "tipo": "VF",
        "enunciado": "El interés superior del niño (art. 8, Ley 1098) obliga a elegir la decisión que más favorece su desarrollo integral.",
        "respuesta": "Verdadero",
        "fundamento": "Ley 1098 de 2006, artículo 8.",
        "pedagogia": "Úsalo como criterio cuando hay tensión entre disciplina, evaluación y protección.",
        "errores": "Reducirlo a 'lo que digan los padres'."
    },
    {
        "id": "A08", "bloque": "B03", "nivel": "I", "tipo": "Caso",
        "enunciado": "Un estudiante revela maltrato en casa al justificar por qué no resolvió problemas de fracciones. ¿Cómo debe actuar la docente?",
        "respuesta": "Proteger, escuchar sin revictimizar, activar la ruta institucional de protección ante autoridades competentes; no investigar por cuenta propia. Separar el apoyo académico del proceso de restablecimiento de derechos.",
        "fundamento": "Ley 1098 arts. 7–10, 18, 42–44; articulación con rutas de convivencia/protección según el caso.",
        "pedagogia": "El rol docente es de detección y remisión protectora, no de investigador penal.",
        "errores": "Citar a la familia agresora para 'confirmar' antes de reportar."
    },
    {
        "id": "A09", "bloque": "B03", "nivel": "A", "tipo": "SM",
        "enunciado": "Para 'motivar', un docente hace que un estudiante lea en voz alta ante el curso todos sus errores de un examen de geometría y lo etiqueta como 'el que nunca entiende'. El análisis más correcto es:",
        "opciones": {
            "A": "Es una estrategia formativa válida de evaluación entre pares.",
            "B": "Vulnera la prohibición de sanciones crueles, humillantes o degradantes (art. 45, Ley 1098) y afecta la dignidad del NNA.",
            "C": "Solo es irregular si los padres protestan por escrito.",
            "D": "Está permitido si está en el Manual de Convivencia."
        },
        "respuesta": "B",
        "fundamento": "Ley 1098 art. 45; también arts. 42–44 sobre obligaciones educativas.",
        "pedagogia": "La retroalimentación matemática debe preservar dignidad y confianza.",
        "distractores": {
            "A": "No es formativa: es exposición humillante.",
            "C": "La vulneración no depende de la protesta familiar.",
            "D": "El Manual no puede validar tratos degradantes."
        },
        "errores": "Normalizar la humillación como 'exigencia académica'."
    },
    # --- B04 Convivencia ---
    {
        "id": "A10", "bloque": "B04", "nivel": "B", "tipo": "Asociacion",
        "enunciado": "Clasifica: (1) insulto esporádico sin daño a salud; (2) ciberacoso repetido sin delito; (3) agresión con presunto delito sexual.",
        "respuesta": "1→Tipo I; 2→Tipo II; 3→Tipo III.",
        "fundamento": "Decreto 1965 art. 40 (compilado en Decreto 1075 art. 2.3.5.4.2.6).",
        "pedagogia": "La clasificación correcta determina el protocolo.",
        "errores": "Tratar todo conflicto como Tipo I."
    },
    {
        "id": "A11", "bloque": "B04", "nivel": "I", "tipo": "Caso",
        "enunciado": "Un grupo hostiga repetidamente a un compañero por redes por sus errores en matemáticas, sin indicios de delito. ¿Cómo clasificas y atiendes?",
        "respuesta": "Tipo II: protección inmediata, documentar, informar acudientes, activar ruta/comité según protocolo, seguimiento. No minimizar por ser virtual.",
        "fundamento": "Ley 1620; Decreto 1965 art. 40 (Tipo II: acoso/ciberacoso reiterado sin delito).",
        "pedagogia": "Priorizar protección y registro; trabajar clima de aula en matemáticas sin revictimizar.",
        "errores": "Llamar de inmediato a Policía Nacional como si fuera Tipo III sin elementos de delito."
    },
    {
        "id": "A12", "bloque": "B04", "nivel": "A", "tipo": "SM",
        "enunciado": "Ocurre una agresión escolar con indicios de delito. ¿Cuál es la decisión más pertinente?",
        "opciones": {
            "A": "Mediar primero durante una semana y solo luego informar.",
            "B": "Clasificar como Tipo I para evitar 'alarma'.",
            "C": "Activar protocolo de Tipo III: atender salud si procede, proteger, informar a acudientes, comunicar inmediatamente a las autoridades competentes (p. ej. Policía Nacional), registrar y hacer seguimiento.",
            "D": "Expulsar de inmediato sin activar ruta ni autoridades."
        },
        "respuesta": "C",
        "fundamento": "Decreto 1965: situaciones Tipo III = presuntos delitos; protocolo exige actuación inmediata con autoridades competentes.",
        "pedagogia": "La mediación no sustituye el deber de activar autoridades ante delito.",
        "distractores": {
            "A": "Retrasa protección y denuncia.",
            "B": "Clasificación falsa.",
            "D": "Omite debido proceso y ruta integral."
        },
        "errores": "Priorizar la 'imagen institucional' sobre la protección."
    },
    # --- B05 Inclusión ---
    {
        "id": "A13", "bloque": "B05", "nivel": "B", "tipo": "VF",
        "enunciado": "El PIAR reemplaza al DUA y exime al estudiante de ser evaluado en matemáticas.",
        "respuesta": "Falso",
        "fundamento": "El PIAR complementa el DUA (Decreto 1421). Los ajustes habilitan aprendizaje, participación, permanencia y promoción; no equivalen a exoneración general ni promoción automática.",
        "pedagogia": "DUA para todos; PIAR para barreras que persisten.",
        "errores": "Usar el PIAR como 'bajada general de listón'."
    },
    {
        "id": "A14", "bloque": "B05", "nivel": "I", "tipo": "Caso",
        "enunciado": "Un alumno con discapacidad visual no puede leer gráficas de funciones. ¿Qué propones?",
        "respuesta": "Descripción accesible, material táctil/relieve, tecnología de apoyo, evaluación del mismo objetivo con medio alternativo; registrar en PIAR; planear con DUA para el grupo.",
        "fundamento": "Decreto 1421 (DUA, ajustes razonables, PIAR); Ley 1618 arts. 11 y 14.",
        "pedagogia": "Accesibilidad ≠ eliminar el pensamiento gráfico; transformar la representación.",
        "errores": "Excluir al estudiante de la actividad 'para no complicarlo'."
    },
    {
        "id": "A15", "bloque": "B05", "nivel": "A", "tipo": "SM",
        "enunciado": "Un directivo ordena promover automáticamente a todo estudiante con discapacidad 'por inclusión'. La respuesta docente más sólida es:",
        "opciones": {
            "A": "Cumplir la orden porque inclusión implica promoción automática.",
            "B": "Explicar que inclusión exige DUA/PIAR y evaluación con ajustes; la promoción sigue criterios del SIEE y del PIAR, no la exoneración general.",
            "C": "Negar cualquier ajuste y aplicar la misma prueba sin cambios.",
            "D": "Remitir al estudiante a educación especial segregada sin análisis."
        },
        "respuesta": "B",
        "fundamento": "Decreto 1421; Decreto 1290 (SIEE); Ley 1618. Inclusión no es promoción automática.",
        "pedagogia": "Argumentar con normas y evidencias de aprendizaje.",
        "distractores": {
            "A": "Confunde inclusión con automatismo.",
            "C": "Niega ajustes razonables.",
            "D": "Contraría el enfoque inclusivo."
        },
        "errores": "Aceptar consignas administrativas contrarias a la norma sin argumentar."
    },
    # --- B06 Evaluación ---
    {
        "id": "A16", "bloque": "B06", "nivel": "B", "tipo": "Completar",
        "enunciado": "La escala nacional de desempeños del Decreto 1290 es: ____, ____, ____ y ____.",
        "respuesta": "Superior, Alto, Básico y Bajo.",
        "fundamento": "Decreto 1290 de 2009 (compilado en Decreto 1075).",
        "pedagogia": "Ancla de memoria de 4 niveles.",
        "errores": "Usar escalas extranjeras (A–F) como si fueran la nacional."
    },
    {
        "id": "A17", "bloque": "B06", "nivel": "I", "tipo": "Caso",
        "enunciado": "Una estudiante tiene bajo desempeño en fracciones y la familia pide promoción automática. ¿Cómo decides?",
        "respuesta": "Diagnosticar, retroalimentar, aplicar estrategias de apoyo y seguimiento; decidir conforme al SIEE con evidencias; no por presión ni por una nota aislada.",
        "fundamento": "Decreto 1290: propósitos de evaluación, apoyos y promoción institucional.",
        "pedagogia": "Documentar procesos (concreto→representación→simbólico) fortalece la decisión.",
        "errores": "Promover solo para evitar conflicto familiar."
    },
    {
        "id": "A18", "bloque": "B06", "nivel": "A", "tipo": "SM",
        "enunciado": "¿Cuál afirmación sobre el SIEE es correcta?",
        "opciones": {
            "A": "Lo define unilateralmente cada docente en su cuaderno.",
            "B": "Es el sistema institucional de evaluación, con criterios y promoción aprobados e incorporados al PEI.",
            "C": "Es una prueba nacional única del MEN que reemplaza la evaluación de aula.",
            "D": "Solo aplica a docentes del Escalafón 1278."
        },
        "respuesta": "B",
        "fundamento": "Decreto 1290: SIEE institucional en el marco del PEI.",
        "pedagogia": "El docente aplica el SIEE; no lo inventa en solitario.",
        "distractores": {
            "A": "Niega el carácter institucional.",
            "C": "Confunde con pruebas externas.",
            "D": "Confunde 1290 con 1278."
        },
        "errores": "Mezclar evaluación estudiantil y carrera docente."
    },
    # --- B07 Ley 715 ---
    {
        "id": "A19", "bloque": "B07", "nivel": "B", "tipo": "VF",
        "enunciado": "En un municipio no certificado, la planta docente la administra el propio municipio.",
        "respuesta": "Falso",
        "fundamento": "Ley 715 art. 6: el departamento presta el servicio y administra la planta en municipios no certificados. El municipio no certificado tiene otras competencias (p. ej. calidad/infraestructura según art. 8).",
        "pedagogia": "Pregunta clásica de competencias territoriales.",
        "errores": "Asignar siempre la planta al municipio."
    },
    {
        "id": "A20", "bloque": "B07", "nivel": "I", "tipo": "Caso",
        "enunciado": "¿Quién administra la planta docente de un municipio no certificado?",
        "respuesta": "El departamento, en el marco de sus competencias (Ley 715 art. 6).",
        "fundamento": "Ley 715 de 2001 arts. 5–8.",
        "pedagogia": "Útil para entender novedades de personal y traslados.",
        "errores": "Responder 'la institución educativa' o 'el MEN directamente'."
    },
    {
        "id": "A21", "bloque": "B07", "nivel": "A", "tipo": "SM",
        "enunciado": "Para comprar material manipulativo de geometría con recursos del Fondo de Servicios Educativos, el análisis correcto es:",
        "opciones": {
            "A": "El rector/IE administra el FSE según normas y el PEI; no implica que la IE administre la planta docente.",
            "B": "Solo la Nación compra materiales escolares.",
            "C": "El FSE permite contratar docentes de planta.",
            "D": "En municipio certificado la IE deja de existir jurídicamente."
        },
        "respuesta": "A",
        "fundamento": "Ley 715 arts. 10–11 (rector y fondos) y arts. 5–8 (competencias).",
        "pedagogia": "Separar gestión de recursos institucionales de administración de planta.",
        "distractores": {
            "B": "Falso: hay competencias territoriales e institucionales.",
            "C": "Confunde FSE con planta.",
            "D": "Absurdo jurídico."
        },
        "errores": "Creer que quien maneja el FSE maneja la planta."
    },
    # --- B08 Decreto 1075 ---
    {
        "id": "A22", "bloque": "B08", "nivel": "B", "tipo": "VF",
        "enunciado": "El Decreto 1075 de 2015 sustituye la Ley 115 de 1994.",
        "respuesta": "Falso",
        "fundamento": "El 1075 es Decreto Único Reglamentario: compila reglamentos del sector; no sustituye leyes.",
        "pedagogia": "Jerarquía normativa básica para el concurso.",
        "errores": "Tratar todo lo educativo como 'contenido del 1075' sin distinguir leyes."
    },
    {
        "id": "A23", "bloque": "B08", "nivel": "I", "tipo": "Caso",
        "enunciado": "¿Por qué consultar el Decreto 1075 además de la Ley 115?",
        "respuesta": "Porque reúne y organiza la reglamentación sectorial (PEI/gobierno escolar, evaluación, convivencia, inclusión, etc.) y se actualiza con reformas; debe leerse el texto vigente.",
        "fundamento": "Naturaleza del DUR 1075; compilaciones de 1860, 1290, 1965, 1421; reformas como 953/2025.",
        "pedagogia": "Evita citar decretos derogados o desactualizados.",
        "errores": "Consultar solo resúmenes sin verificar vigencia."
    },
    {
        "id": "A24", "bloque": "B08", "nivel": "A", "tipo": "SM",
        "enunciado": "Sobre el Decreto Ley 1278 y el Decreto 1075, ¿qué es correcto?",
        "opciones": {
            "A": "El 1075 compiló el 1278 y lo convirtió en simple reglamento.",
            "B": "El 1278 es estatuto (decreto ley) de carrera docente; el 1075 compila reglamentos y puede desarrollar procedimientos (p. ej. evaluación de ascenso), sin transformar el 1278 en 'mera compilación'.",
            "C": "El 1278 quedó derogado en 2015.",
            "D": "El 1075 solo aplica a educación superior."
        },
        "respuesta": "B",
        "fundamento": "DL 1278 de 2002 vigente como estatuto; DUR 1075 reglamenta aspectos del sector; Decreto 953/2025 modifica la sección de evaluación de ascenso/reubicación en el 1075.",
        "pedagogia": "Distinguir fuerza de ley y reglamento evita errores graves.",
        "distractores": {
            "A": "Confunde compilación reglamentaria con estatuto.",
            "C": "Falso: sigue vigente.",
            "D": "Falso: es del sector educación en sentido amplio reglamentario."
        },
        "errores": "Decir 'todo está derogado por el 1075'."
    },
    # --- B09 / B13 Carrera docente ---
    {
        "id": "A25", "bloque": "B09", "nivel": "B", "tipo": "VF",
        "enunciado": "El período de prueba docente del DL 1278 dura siempre seis meses.",
        "respuesta": "Falso",
        "fundamento": "Arts. 12 y 31 del DL 1278: se evalúa al finalizar el año académico si laboró al menos cuatro meses; si no, al año siguiente. No fija duración universal de seis meses.",
        "pedagogia": "Error frecuente en láminas y simulacros.",
        "errores": "Importar la lógica de carrera administrativa general sin leer el 1278."
    },
    {
        "id": "A26", "bloque": "B09", "nivel": "I", "tipo": "Caso",
        "enunciado": "Una docente obtiene una maestría. ¿Cambia automáticamente su nivel salarial?",
        "respuesta": "No. Debe cumplir requisitos y procedimientos. Ascenso cambia de grado; reubicación cambia de nivel dentro del grado. El título no basta.",
        "fundamento": "DL 1278 arts. 20–21 y 35–36; Decreto 953 de 2025.",
        "pedagogia": "Separar formación, evaluación y acto administrativo.",
        "errores": "Asumir automaticidad por título."
    },
    {
        "id": "A27", "bloque": "B13", "nivel": "A", "tipo": "SM",
        "enunciado": "Docente en grado 2 nivel B con maestría aspira a mejorar su carrera. ¿Cuál afirmación es correcta según el Decreto 953 de 2025 y el DL 1278?",
        "opciones": {
            "A": "Pasa automáticamente a grado 3 nivel A.",
            "B": "Si asciende de 2 a 3 tras cumplir requisitos y evaluación, conserva el nivel B; si se reubica, pasa a 2C.",
            "C": "La evaluación es obligatoria y su resultado define la estabilidad laboral.",
            "D": "Con maestría basta el visto bueno del rector para reubicarse."
        },
        "respuesta": "B",
        "fundamento": "Decreto 953/2025: ascenso conserva nivel; reubicación avanza nivel en el mismo grado. Requisitos: carrera, 3 años efectivos, ≥60% en dos últimas evaluaciones de desempeño, y superar la evaluación de competencias.",
        "pedagogia": "Caso típico de discriminación fina entre ascenso y reubicación.",
        "distractores": {
            "A": "No hay automaticidad ni reinicio a A.",
            "C": "La participación es voluntaria; no afecta estabilidad en los términos del decreto.",
            "D": "El rector no sustituye el proceso del MEN/ETC."
        },
        "errores": "Creer que ascender reinicia el nivel salarial."
    },
    {
        "id": "A28", "bloque": "B09", "nivel": "B", "tipo": "VF",
        "enunciado": "El escalafón del DL 1278 tiene tres grados (1, 2, 3) y cada uno cuatro niveles (A, B, C, D).",
        "respuesta": "Verdadero",
        "fundamento": "DL 1278 art. 20.",
        "pedagogia": "Estructura básica de carrera.",
        "errores": "Confundir con el escalafón del 2277."
    },
    # --- B10 Ley 1618 ---
    {
        "id": "A29", "bloque": "B10", "nivel": "I", "tipo": "Caso",
        "enunciado": "Una escuela niega matrícula por discapacidad. ¿Qué enfoque debe adoptar?",
        "respuesta": "Garantizar acceso sin discriminación, identificar barreras y disponer apoyos/ajustes; articula Ley 1618 art. 11 y Decreto 1421.",
        "fundamento": "Ley 1618 arts. 3, 11 y 14; Decreto 1421.",
        "pedagogia": "La puerta de entrada es el derecho; el cómo se desarrolla con 1421.",
        "errores": "Condicionar matrícula a 'cupo de inclusión' inexistente como barrera absoluta."
    },
    {
        "id": "A30", "bloque": "B10", "nivel": "A", "tipo": "SM",
        "enunciado": "Relación correcta entre Ley 1618 y Decreto 1421:",
        "opciones": {
            "A": "Son normas excluyentes: si aplicas una, no aplica la otra.",
            "B": "1618 garantiza derechos; 1421 reglamenta la atención educativa inclusiva (DUA/PIAR).",
            "C": "1421 deroga la 1618.",
            "D": "1618 solo aplica al sector salud."
        },
        "respuesta": "B",
        "fundamento": "Ley 1618 (derechos) + Decreto 1421 (reglamentación educativa).",
        "pedagogia": "Pensar en capas: derecho → reglamentación → práctica de aula.",
        "distractores": {
            "A": "Falsas como excluyentes.",
            "C": "No deroga.",
            "D": "Ámbito transversal, incluye educación."
        },
        "errores": "Estudiar solo una de las dos."
    },
    # --- B11 Datos ---
    {
        "id": "A31", "bloque": "B11", "nivel": "B", "tipo": "VF",
        "enunciado": "Una fotografía identificable de un estudiante es un dato personal.",
        "respuesta": "Verdadero",
        "fundamento": "Ley 1581: dato personal = información vinculada o vinculable a una persona.",
        "pedagogia": "Ancla simple para decisiones sobre redes y carteleras.",
        "errores": "Creer que solo el documento de identidad es dato personal."
    },
    {
        "id": "A32", "bloque": "B11", "nivel": "I", "tipo": "Caso",
        "enunciado": "El colegio quiere publicar fotos identificables de la feria matemática. ¿Qué verifica antes?",
        "respuesta": "Finalidad legítima, interés superior del menor (art. 7), autorización cuando corresponda, seguridad y circulación restringida; escuchar al NNA según madurez. No divulgar indiscriminadamente.",
        "fundamento": "Ley 1581 arts. 4, 7, 8, 9–10.",
        "pedagogia": "La difusión educativa no es licencia absoluta.",
        "errores": "Publicar en redes personales del docente 'para motivar'."
    },
    {
        "id": "A33", "bloque": "B11", "nivel": "A", "tipo": "SM",
        "enunciado": "Un docente comparte en un grupo de WhatsApp externo la planilla con nombres, documentos y notas de estadística. La valoración más adecuada es:",
        "opciones": {
            "A": "Correcto, porque es material pedagógico.",
            "B": "Riesgo alto de tratamiento indebido: vulnera principios de finalidad, circulación restringida, seguridad y confidencialidad, con especial cuidado de datos de menores.",
            "C": "Permitido si el grupo tiene más de 10 docentes.",
            "D": "Solo irregular si hay ánimo de lucro."
        },
        "respuesta": "B",
        "fundamento": "Ley 1581 art. 4 (principios) y art. 7 (menores).",
        "pedagogia": "Usar canales institucionales seguros.",
        "distractores": {
            "A": "Pedagógico no implica cualquier circulación.",
            "C": "El tamaño del grupo no habilita.",
            "D": "No se exige lucro para la irregularidad."
        },
        "errores": "Normalizar fugas de información 'entre colegas'."
    },
    # --- B12 Ley 2025 ---
    {
        "id": "A34", "bloque": "B12", "nivel": "B", "tipo": "VF",
        "enunciado": "Ante inasistencia injustificada a escuelas de padres, la IE puede imponer multas económicas.",
        "respuesta": "Falso",
        "fundamento": "Ley 2025 art. 4: únicamente sanciones pedagógicas no pecuniarias, previstas en Manual de Convivencia, con derecho de defensa y definidas en el PEI.",
        "pedagogia": "Distinguir pedagógico vs pecuniario.",
        "errores": "Cobrar 'cuotas' disfrazadas de sanción."
    },
    {
        "id": "A35", "bloque": "B12", "nivel": "I", "tipo": "Caso",
        "enunciado": "Hay escaso acompañamiento familiar y conflictos. ¿Qué estrategia institucional propones?",
        "respuesta": "Diseñar escuelas de padres pertinentes, participativas, articuladas al PEI; abordar convivencia y acompañamiento del aprendizaje matemático en casa; seguimiento sin sanciones económicas.",
        "fundamento": "Ley 2025 arts. 2–5; articulación con Decreto 459 de 2024 (Alianza Familias-Escuela).",
        "pedagogia": "La familia es aliada; el estudiante no se castiga por la ausencia del adulto.",
        "errores": "Sancionar la nota del estudiante por inasistencia de los padres."
    },
    {
        "id": "A36", "bloque": "B12", "nivel": "A", "tipo": "SM",
        "enunciado": "La escuela quiere sancionar con multa a familias que no asisten a talleres y, además, publicar fotos de menores sin control. ¿Análisis correcto?",
        "opciones": {
            "A": "Ambas medidas son válidas si están en una circular.",
            "B": "La multa vulnera el art. 4 de la Ley 2025; la publicación de fotos exige verificar Ley 1581 (finalidad, autorización, interés superior).",
            "C": "Solo la multa es irregular; las fotos siempre se pueden publicar.",
            "D": "Solo las fotos son irregulares; las multas están autorizadas por la Ley 715."
        },
        "respuesta": "B",
        "fundamento": "Ley 2025 art. 4; Ley 1581 arts. 4 y 7.",
        "pedagogia": "Caso integrado de dos normas frecuentes en el aula.",
        "distractores": {
            "A": "Una circular no convalida ilegalidad.",
            "C": "Las fotos no son libres.",
            "D": "715 no autoriza multas por escuelas de padres."
        },
        "errores": "Resolver solo una ilegalidad y dejar la otra."
    },
    # --- Integradores ---
    {
        "id": "A37", "bloque": "INT", "nivel": "A", "tipo": "Caso",
        "enunciado": "Un estudiante con discapacidad visual no accede a una gráfica y recibe burlas repetidas sin indicios de delito. ¿Qué acciones priorizas y qué normas aplicas?",
        "respuesta": "1) Protección y protocolo Tipo II (Ley 1620 / D.1965 en 1075). 2) Accesibilidad con DUA/PIAR (D.1421) y derechos (Ley 1618). 3) Apoyo/evaluación según SIEE (D.1290). Priorizar cese del hostigamiento y acceso al aprendizaje.",
        "fundamento": "Concurrencia de normas de convivencia, inclusión y evaluación.",
        "pedagogia": "Ordenar por urgencia: integridad y participación primero.",
        "errores": "Atender solo lo académico e ignorar el acoso, o viceversa."
    },
    {
        "id": "A38", "bloque": "INT", "nivel": "A", "tipo": "Caso",
        "enunciado": "En sexto hay dificultades en proporcionalidad, hostigamiento repetido y un estudiante con discapacidad que necesita apoyos. La escuela desea publicar fotos de la feria. Identifica normas, ordena acciones y justifica.",
        "respuesta": "Normas: 1290 (apoyos/SIEE), 1620/1965 (Tipo II), 1421+1618 (ajustes), 1581 (fotos). Orden: proteger frente al hostigamiento; garantizar ajustes y acceso; plan de refuerzo en proporcionalidad; verificar condiciones legales antes de publicar imágenes.",
        "fundamento": "Integración de bloques B04, B05, B06, B10, B11.",
        "pedagogia": "Simula toma de decisiones de concurso situacional.",
        "errores": "Empezar por las fotos y postergar la protección."
    },
    {
        "id": "A39", "bloque": "INT", "nivel": "I", "tipo": "Comparacion",
        "enunciado": "Compara: Ley 1098 vs Ley 1620; Ley 1618 vs Decreto 1421; Decreto 1290 vs DL 1278; Ley 115 vs Decreto 1075; Ley 715 vs Ley 2025.",
        "respuesta": "1098=protección integral NNA / 1620=sistema de convivencia. 1618=derechos discapacidad / 1421=atención educativa DUA-PIAR. 1290=evaluación estudiantes / 1278=carrera docentes. 115=ley general / 1075=reglamentos compilados. 715=competencias y recursos / 2025=escuelas de padres.",
        "fundamento": "Lectura sistemática del marco educativo colombiano.",
        "pedagogia": "Mapa mental de contrastes reduce confusiones.",
        "errores": "Estudiar normas como islas sin relaciones."
    },
    {
        "id": "A40", "bloque": "B14", "nivel": "I", "tipo": "VF",
        "enunciado": "Para consultar hoy las reglas de PEI y gobierno escolar del Decreto 1860 de 1994, lo correcto es remitirse a su compilación en el Decreto 1075 de 2015 (texto actualizado).",
        "respuesta": "Verdadero",
        "fundamento": "El 1860 fue compilado en el DUR 1075; citar ambos es válido si se aclara la compilación.",
        "pedagogia": "Buena práctica de actualización normativa.",
        "errores": "Buscar solo PDF sueltos de 1994 sin verificar modificaciones."
    },
]

REFERENCES = [
    ("Constitución Política de Colombia", "https://www.corteconstitucional.gov.co/inicio/Constitucion%20Politica%20de%20Colombia%20-%202024.pdf", "Consulta alternativa: SIDN Rama Judicial / Presidencia"),
    ("Ley 115 de 1994", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=292", "Gestor Normativo Función Pública"),
    ("Ley 1098 de 2006", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=22106", "Gestor Normativo"),
    ("Ley 1620 de 2013", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=52982", "Gestor Normativo"),
    ("Decreto 1965 de 2013 (compilado)", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=54537", "Ver también artículos compilados en Decreto 1075"),
    ("Decreto 1421 de 2017", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=87040", "Gestor Normativo"),
    ("Decreto 1290 de 2009 (compilado)", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=36828", "Ver compilación en Decreto 1075"),
    ("Ley 715 de 2001", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4452", "Gestor Normativo"),
    ("Decreto 1075 de 2015", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=77913", "DUR Sector Educación"),
    ("Decreto Ley 1278 de 2002", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=5353", "Gestor Normativo"),
    ("Ley 1618 de 2013", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=52081", "Gestor Normativo"),
    ("Ley 1581 de 2012", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981", "Gestor Normativo"),
    ("Ley 2025 de 2020", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=136893", "Gestor Normativo"),
    ("Decreto 953 de 2025", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=263357", "Evaluación ascenso/reubicación"),
    ("Decreto 459 de 2024", "https://www.mineducacion.gov.co/1780/articles-420277_archivo_pdf.pdf", "Alianza Familias-Escuela / MEN"),
    ("Decreto 1860 de 1994 (compilado en 1075)", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=77913", "Consultar PEI y gobierno escolar en DUR 1075"),
]
