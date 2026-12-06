#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cuaderno de entrenamiento: dialecto docente + razonamiento para el concurso."""

from pathlib import Path
from reportlab.lib.colors import Color, white
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "build" / "Entrenamiento_Dialecto_y_Concurso_Docente.pdf"
ART = Path("/opt/cursor/artifacts")

LILAC = Color(0.55, 0.42, 0.72)
LILAC_SOFT = Color(0.93, 0.90, 0.97)
BLUE = Color(0.40, 0.58, 0.78)
BLUE_SOFT = Color(0.90, 0.94, 0.98)
MINT = Color(0.45, 0.72, 0.65)
MINT_SOFT = Color(0.90, 0.97, 0.94)
ROSE = Color(0.93, 0.55, 0.65)
INK = Color(0.18, 0.16, 0.28)
INK2 = Color(0.35, 0.32, 0.42)
RULE = Color(0.82, 0.78, 0.88)
CARD = Color(0.99, 0.985, 0.995)

pdfmetrics.registerFont(TTFont("Body", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("BodyBold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"))


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle("H1", fontName="Serif", fontSize=16, leading=20, textColor=LILAC, spaceAfter=8))
    ss.add(ParagraphStyle("H2", fontName="BodyBold", fontSize=11, leading=14, textColor=BLUE, spaceBefore=8, spaceAfter=4))
    ss.add(ParagraphStyle("H3", fontName="BodyBold", fontSize=10, leading=13, textColor=INK, spaceBefore=6, spaceAfter=3))
    ss.add(ParagraphStyle("B", fontName="Body", fontSize=9.3, leading=12.8, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=4))
    ss.add(ParagraphStyle("S", fontName="Body", fontSize=8.5, leading=11.2, textColor=INK2, alignment=TA_JUSTIFY, spaceAfter=3))
    ss.add(ParagraphStyle("BulletBody", fontName="Body", fontSize=9.1, leading=12.4, textColor=INK, leftIndent=6, spaceAfter=2))
    ss.add(ParagraphStyle("Center", fontName="Body", fontSize=9.5, leading=12, textColor=INK, alignment=TA_CENTER))
    ss.add(ParagraphStyle("BannerTxt", fontName="BodyBold", fontSize=10, leading=12, textColor=white))
    return ss


def banner(text, color=LILAC):
    data = [[Paragraph(text, ParagraphStyle("bt", fontName="BodyBold", fontSize=10, textColor=white))]]
    t = Table(data, colWidths=[7.2 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), color),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("ROUNDEDCORNERS", [8, 8, 8, 8]),
    ]))
    return t


def vocab_table(rows, S):
    data = [[Paragraph("<b>Di al concurso</b>", S["S"]), Paragraph("<b>En lugar de…</b>", S["S"]), Paragraph("<b>Por qué importa</b>", S["S"])]]
    for a, b, c in rows:
        data.append([Paragraph(a, S["S"]), Paragraph(b, S["S"]), Paragraph(c, S["S"])])
    t = Table(data, colWidths=[2.3 * inch, 2.3 * inch, 2.6 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LILAC_SOFT),
        ("BACKGROUND", (0, 1), (-1, -1), CARD),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(LILAC_SOFT)
    canvas.rect(0, letter[1] - 16, letter[0], 16, fill=1, stroke=0)
    canvas.setFillColor(LILAC)
    canvas.setFont("Body", 7.5)
    canvas.drawString(0.65 * inch, letter[1] - 11, "Entrenamiento concurso docente · Matemáticas · Lenguaje técnico-pedagógico")
    canvas.setFillColor(MINT_SOFT)
    canvas.rect(0, 0, letter[0], 24, fill=1, stroke=0)
    canvas.setFillColor(INK2)
    canvas.setFont("Body", 8)
    canvas.drawCentredString(letter[0] / 2, 10, f"Material de estudio · Página {doc.page}")
    canvas.restoreState()


def build():
    S = styles()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUT), pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.5 * inch, bottomMargin=0.45 * inch,
        title="Entrenamiento dialecto y concurso docente",
    )
    story = []

    story.append(Paragraph("ENTRENAMIENTO DOCENTE", S["H1"]))
    story.append(Paragraph(
        "<b>Dialecto profesional + razonamiento para ganar el concurso</b><br/>Especialidad: Matemáticas · Colombia",
        S["Center"],
    ))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Este cuaderno te entrena a <b>hablar y pensar como la prueba espera</b>: técnico, pedagógico y jurídico, "
        "sin inventar porcentajes ni estructuras oficiales no publicadas. Úsalo junto con "
        "<i>Misión Docente — Edición Premium Definitiva</i>.",
        S["B"],
    ))
    story.append(Paragraph(
        "Fuentes de orientación: CNSC (Anexo técnico Docentes y Directivos Docentes 2026: lectura crítica, "
        "razonamiento cuantitativo, competencias blandas, conocimientos disciplinares y competencias pedagógicas "
        "para evaluar, formar y enseñar). Consulta siempre cnsc.gov.co / SIMO para tu convocatoria.",
        S["S"],
    ))
    story.append(PageBreak())

    # 1 Dialecto
    story.append(banner("1. El dialecto que debes manejar"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "En el concurso no gana quien “suena bonito”, sino quien <b>elige la decisión más pertinente</b> "
        "con vocabulario preciso. Habla en este registro:",
        S["B"],
    ))
    story.append(Paragraph("• Jurídico-educativo: prevalencia, corresponsabilidad, debido proceso, ruta, SIEE, PEI, PIAR, DUA.", S["BulletBody"]))
    story.append(Paragraph("• Pedagógico: evaluación formativa, evidencias de aprendizaje, mediación didáctica, ajustes razonables.", S["BulletBody"]))
    story.append(Paragraph("• Matemático: representaciones, errores conceptuales, resolución de problemas, pensamiento matemático.", S["BulletBody"]))
    story.append(Paragraph("• Ético-institucional: interés superior del NNA, confidencialidad, trabajo colaborativo, liderazgo pedagógico.", S["BulletBody"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Traductor rápido (de lenguaje cotidiano a lenguaje de concurso)", S["H2"]))
    story.append(vocab_table([
        ("Activar la Ruta de Atención Integral / clasificar Tipo I, II o III",
         "“Yo los regaño y ya” / “Eso es pelea de niños”",
         "La prueba premia protocolo y protección, no improvisación."),
        ("Aplicar ajustes razonables y DUA; registrar en el PIAR",
         "“Le bajo la nota porque no puede” / “Lo saco de la actividad”",
         "Inclusión = acceso con apoyo, no exclusión ni promoción automática."),
        ("Retroalimentar con evidencias según el SIEE",
         "“Reprobó porque sacó 2.0 en el parcial”",
         "La evaluación es formativa, continua e institucional."),
        ("Garantizar el interés superior del NNA",
         "“Primero la disciplina del salón”",
         "Ante tensión de derechos, prevalece el NNA."),
        ("Articular PEI, plan de estudios y Consejo Académico",
         "“Yo cambio el currículo como quiera”",
         "Autonomía didáctica ≠ omitir áreas fundamentales."),
        ("Tratamiento de datos con finalidad y autorización",
         "“Subo las fotos al estado para motivar”",
         "Foto identificable de menor = dato personal."),
        ("Ascenso / reubicación según requisitos y evaluación",
         "“Con la maestría ya subí de grado”",
         "El título es necesario, no suficiente."),
        ("Mediación didáctica del error matemático",
         "“No entiende porque es flojo”",
         "Diagnostica representaciones y barreras, no etiquetas."),
    ], S))
    story.append(PageBreak())

    # 2 Frases modelo
    story.append(banner("2. Frases modelo (memoriza el molde, no el adorno)", BLUE))
    story.append(Spacer(1, 6))
    molds = [
        ("Decisión + norma",
         "“Priorizo la protección del estudiante y activo el protocolo correspondiente a una situación Tipo II, "
         "conforme a la Ley 1620 y la reglamentación compilada en el Decreto 1075.”"),
        ("Inclusión matemática",
         "“Mantengo el objetivo de aprendizaje y modifico el medio de representación (DUA/PIAR), "
         "para eliminar barreras sin reducir injustificadamente la exigencia.”"),
        ("Evaluación",
         "“Recojo evidencias de proceso, aplico estrategias de apoyo y decido la promoción según el SIEE, "
         "no por una nota aislada ni por presión familiar.”"),
        ("Ética de datos",
         "“Antes de publicar imágenes identificables verifico finalidad, interés superior y autorización pertinente (Ley 1581).”"),
        ("Carrera docente",
         "“El ascenso cambia de grado y conserva el nivel; la reubicación avanza el nivel dentro del mismo grado; "
         "ambos exigen requisitos y evaluación, no automaticidad.”"),
    ]
    for t, f in molds:
        story.append(Paragraph(f"<b>{t}</b>", S["H3"]))
        story.append(Paragraph(f"<i>{f}</i>", S["B"]))

    story.append(Paragraph("Errores de dialecto que bajan puntaje", S["H2"]))
    for e in [
        "Absolutizar una sola norma cuando el caso exige varias (p. ej., solo 1290 y olvidar 1421/1620).",
        "Usar lenguaje punitivo o humillante (“es un problema”, “hay que castigar a la familia con multa”).",
        "Confundir evaluación de estudiantes con evaluación docente (1290 ≠ 1278/953).",
        "Responder con opiniones morales sin anclar norma + acción + justificación pedagógica.",
        "Elegir la opción más larga solo porque “suena oficial”.",
    ]:
        story.append(Paragraph(f"• {e}", S["BulletBody"]))
    story.append(PageBreak())

    # 3 Método PARA
    story.append(banner("3. Método PARA responder (técnico + pedagógico)", MINT))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "En cada situacional, escribe mentalmente estos cuatro pasos (30–45 segundos):",
        S["B"],
    ))
    steps = [
        ("P — Problema", "¿Qué está en riesgo? (aprendizaje, integridad, inclusión, datos, carrera, recursos)."),
        ("A — Ancla normativa", "¿Qué norma(s) y artículo(s)/conceptos aplican? Elige la más específica + la de marco."),
        ("R — Respuesta docente", "¿Qué hago yo como docente de matemáticas? Acción concreta, viable y ética."),
        ("A — Argumento", "¿Por qué esa opción es más pertinente que las otras? Descarta distractores típicos."),
    ]
    for t, b in steps:
        story.append(Paragraph(f"<b>{t}.</b> {b}", S["BulletBody"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph("Mapa rápido de anclas (para matemáticas)", S["H2"]))
    story.append(vocab_table([
        ("Exclusión / barreras en clase", "1618 + 1421 (+ arts. 13, 44, 67 CP)", "Acceso, DUA, PIAR, ajustes"),
        ("Burlas / hostigamiento por errores", "1620 + 1965 (en 1075)", "Clasificar Tipo I/II/III"),
        ("Maltrato revelado en tutoría", "1098 (+ ruta de protección)", "Proteger y remitir; no investigar solo"),
        ("Notas, promoción, fracciones", "1290 / SIEE", "Apoyos + evidencias"),
        ("Fotos de feria matemática", "1581 (+ 1098 interés superior)", "Finalidad y autorización"),
        ("Familias y talleres", "2025 (+ 459/2024)", "Sin sanciones pecuniarias"),
        ("Cambio curricular de álgebra", "115 + 1860/1075", "PEI y gobierno escolar"),
        ("Planta / municipio", "715", "Certificado vs no certificado"),
        ("Maestría y escalafón", "1278 + 953/2025", "Ascenso ≠ reubicación"),
    ], S))
    story.append(PageBreak())

    # 4 Simulacro guiado
    story.append(banner("4. Simulacro guiado (practica en voz alta)", ROSE))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Lee cada caso. Elige una opción. Luego di en voz alta tu PARA. Las respuestas modelo están al final.",
        S["B"],
    ))

    cases = [
        ("S1 · Nivel intermedio",
         "En octavo, un estudiante con discapacidad visual no accede a una gráfica de proporcionalidad. Un compañero se burla. No hay indicios de delito. ¿Qué decisión es más pertinente?",
         {
             "A": "Excluirlo de la actividad “para no incomodarlo” y sancionar verbalmente al compañero sin registro.",
             "B": "Garantizar acceso con representación alternativa (DUA/PIAR), proteger frente a la burla y atender la situación de convivencia según su clasificación, con registro y seguimiento.",
             "C": "Bajar la exigencia de todo el curso para “igualar”.",
             "D": "Llamar de inmediato a Policía Nacional como si fuera Tipo III, sin más análisis.",
         }),
        ("S2 · Nivel avanzado",
         "Una familia exige promoción automática porque la estudiante “se esfuerza” en fracciones, pese a evidencias de bajo desempeño y apoyos aún en curso. ¿Qué respondes?",
         {
             "A": "Promover para evitar conflicto.",
             "B": "Aplicar el SIEE: evidencias, apoyos y criterios institucionales; explicar que la promoción no es automática ni se decide por presión.",
             "C": "Reprobar solo con el último quiz, sin mirar el proceso.",
             "D": "Transferir la decisión únicamente al personero estudiantil.",
         }),
        ("S3 · Carrera docente",
         "Eres grado 2 nivel B y obtuviste maestría. ¿Cuál afirmación es correcta?",
         {
             "A": "Pasas automáticamente a grado 3 nivel A.",
             "B": "Puedes aspirar a ascenso o reubicación si cumples requisitos y evaluación; el ascenso a grado 3 conservaría el nivel B.",
             "C": "Con el visto bueno del rector basta para reubicarte.",
             "D": "La maestría elimina la evaluación de competencias.",
         }),
        ("S4 · Dialecto ético",
         "Quieres publicar en redes fotos identificables de la feria de estadística. ¿Qué verificación es indispensable?",
         {
             "A": "Ninguna: es actividad pedagógica.",
             "B": "Finalidad, interés superior, autorización cuando corresponda y circulación restringida/segura.",
             "C": "Solo pedir permiso a un estudiante “líder”.",
             "D": "Publicar primero y borrar si alguien se queja.",
         }),
    ]
    for title, stem, opts in cases:
        story.append(Paragraph(f"<b>{title}</b>", S["H3"]))
        story.append(Paragraph(stem, S["B"]))
        for k, v in opts.items():
            story.append(Paragraph(f"<b>{k}.</b> {v}", S["BulletBody"]))
        story.append(Paragraph("Tu PARA (escríbelo): P............... A............... R............... A...............", S["S"]))
        story.append(Spacer(1, 4))

    story.append(PageBreak())
    story.append(banner("Solucionario del simulacro"))
    story.append(Spacer(1, 6))
    sols = [
        ("S1", "B",
         "Concurren inclusión (1421/1618) y convivencia (1620/1965). La burla repetida/hostigamiento sin delito orienta a Tipo II; no se excluye ni se tipifica como delito sin elementos."),
        ("S2", "B",
         "Decreto 1290/SIEE: apoyos, evidencias y criterios institucionales. Esfuerzo importa, pero no convierte la promoción en automática."),
        ("S3", "B",
         "DL 1278 + Decreto 953/2025: sin automaticidad; ascenso conserva nivel."),
        ("S4", "B",
         "Ley 1581 arts. 4 y 7: datos de menores con protección reforzada."),
    ]
    for sid, ans, why in sols:
        story.append(Paragraph(f"<b>{sid} → {ans}.</b> {why}", S["B"]))

    story.append(PageBreak())
    # 5 Plan
    story.append(banner("5. Plan de 14 días para familiarizarte y competir", LILAC))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Rutina diaria (40–50 min). Habla en voz alta: el dialecto se automatiza pronunciándolo.",
        S["B"],
    ))
    plan = [
        ("Días 1–2", "Constitución + Ley 115. 10 tarjetas. 1 caso PARA."),
        ("Días 3–4", "1098 + 1620/1965. Clasifica 8 situaciones I/II/III."),
        ("Días 5–6", "1421 + 1618. Diseña 1 clase de matemáticas con DUA y un PIAR breve."),
        ("Día 7", "1290/SIEE + un caso de fracciones/proporcionalidad."),
        ("Días 8–9", "715 + 1075 + 1860 compilado. Mapa de competencias territoriales."),
        ("Días 10–11", "1278 + 953/2025 + 1581 + 2025. V/F estricto."),
        ("Día 12", "Lectura crítica: 2 textos educativos; marca tesis, argumento y falacia."),
        ("Día 13", "Razonamiento cuantitativo a mano: proporciones, %, tablas (sin calculadora)."),
        ("Día 14", "Simulacro integrado: 12 situacionales (normativa + pedagogía + ética) en 60–70 min."),
    ]
    for d, t in plan:
        story.append(Paragraph(f"<b>{d}:</b> {t}", S["BulletBody"]))

    story.append(Paragraph("Checklist de “respuesta ganadora”", S["H2"]))
    for c in [
        "Nombra el problema real (no el síntoma).",
        "Cita la norma más pertinente (y la secundaria si hay concurrencia).",
        "Propone una acción que tú puedes ejecutar como docente.",
        "Protege dignidad del NNA y evita humillación.",
        "En matemáticas: conserva el objetivo y cambia la representación/apoyo si hace falta.",
        "Descarta distractores: extremos, ilegalidades, omisiones de ruta, automaticidades.",
    ]:
        story.append(Paragraph(f"□ {c}", S["BulletBody"]))

    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<b>Próximo paso contigo:</b> en el chat puedes pedirme “entrena S5” y te lanzo un caso nuevo; "
        "tú respondes con PARA y yo corrijo tu dialecto y tu decisión.",
        S["B"],
    ))
    story.append(Paragraph(
        "No sustituye guías oficiales CNSC/MEN. Verifica siempre la guía de orientación de tu convocatoria en cnsc.gov.co.",
        S["S"],
    ))

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    ART.mkdir(parents=True, exist_ok=True)
    data = OUT.read_bytes()
    (ART / OUT.name).write_bytes(data)
    (ART / "Entrenamiento_Concurso_Docente_Dialecto.pdf").write_bytes(data)
    print("OK", OUT, "mb=", OUT.stat().st_size / 1024 / 1024)


if __name__ == "__main__":
    build()
