#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el PDF premium definitivo de Misión Docente."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import Color, white, black
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image as RLImage,
    KeepTogether,
    PageBreak,
    ListFlowable,
    ListItem,
    Flowable,
    NextPageTemplate,
)

ROOT = Path(__file__).resolve().parent
# Prefer compressed JPEG assets for a lighter PDF; fall back to assets_clean.
ASSETS = ROOT / "assets_compressed"
if not ASSETS.exists():
    ASSETS = ROOT / "assets_clean"
OUT_DIR = ROOT / "build"
OUT_PDF = OUT_DIR / "MISION_DOCENTE_Normativa_Educativa_Colombiana_Edicion_Premium_Definitiva.pdf"
FINAL_NAME = "MISIÓN DOCENTE — Normativa Educativa Colombiana — Edición Premium Definitiva.pdf"


def resolve_asset(name: str | None) -> Path | None:
    """Resolve lamina filename across .jpg/.png regardless of stored extension."""
    if not name:
        return None
    direct = ASSETS / name
    if direct.exists():
        return direct
    stem = Path(name).stem
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        cand = ASSETS / f"{stem}{ext}"
        if cand.exists():
            return cand
    # last resort: clean originals
    clean = ROOT / "assets_clean" / name
    return clean if clean.exists() else None

sys.path.insert(0, str(ROOT))
from content.norms import NORMS, RELATED, CONSULTA
from content.activities import ACTIVITIES, REFERENCES

# --- Colors (pastel premium, no purple-on-white cliché overload; lilac accents controlled) ---
LILAC = Color(0.55, 0.42, 0.72)
LILAC_SOFT = Color(0.93, 0.90, 0.97)
ROSE = Color(0.93, 0.55, 0.65)
ROSE_SOFT = Color(0.99, 0.92, 0.94)
MINT = Color(0.45, 0.72, 0.65)
MINT_SOFT = Color(0.90, 0.97, 0.94)
BLUE = Color(0.40, 0.58, 0.78)
BLUE_SOFT = Color(0.90, 0.94, 0.98)
YELLOW = Color(0.95, 0.82, 0.45)
YELLOW_SOFT = Color(0.99, 0.96, 0.88)
INK = Color(0.18, 0.16, 0.28)
INK_SOFT = Color(0.35, 0.32, 0.42)
CARD = Color(0.99, 0.985, 0.995)
RULE = Color(0.82, 0.78, 0.88)

PAGE_W, PAGE_H = letter
MARGIN = 0.65 * inch


def register_fonts():
    pdfmetrics.registerFont(TTFont("Body", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("BodyBold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("SerifReg", "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"))
    # Display
    display = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-BoldItalic.ttf"
    if Path(display).exists():
        pdfmetrics.registerFont(TTFont("Display", display))
    else:
        pdfmetrics.registerFont(TTFont("Display", "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"))


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(
        "CoverTitle", fontName="Display", fontSize=26, leading=30, textColor=white,
        alignment=TA_CENTER, spaceAfter=8,
    ))
    ss.add(ParagraphStyle(
        "CoverSub", fontName="Body", fontSize=12, leading=16, textColor=white,
        alignment=TA_CENTER, spaceAfter=6,
    ))
    ss.add(ParagraphStyle(
        "H1", fontName="Serif", fontSize=18, leading=22, textColor=LILAC,
        spaceBefore=4, spaceAfter=10,
    ))
    ss.add(ParagraphStyle(
        "H2", fontName="BodyBold", fontSize=12, leading=15, textColor=BLUE,
        spaceBefore=8, spaceAfter=4,
    ))
    ss.add(ParagraphStyle(
        "H3", fontName="BodyBold", fontSize=10.5, leading=13, textColor=INK,
        spaceBefore=6, spaceAfter=3,
    ))
    ss.add(ParagraphStyle(
        "BodyText2", fontName="Body", fontSize=9.5, leading=13, textColor=INK,
        alignment=TA_JUSTIFY, spaceAfter=4,
    ))
    ss.add(ParagraphStyle(
        "Small", fontName="Body", fontSize=8.5, leading=11, textColor=INK_SOFT,
        alignment=TA_JUSTIFY, spaceAfter=3,
    ))
    ss.add(ParagraphStyle(
        "BulletBody", fontName="Body", fontSize=9.2, leading=12.5, textColor=INK,
        leftIndent=8, spaceAfter=2,
    ))
    ss.add(ParagraphStyle(
        "Footer", fontName="Body", fontSize=8, leading=10, textColor=INK_SOFT,
        alignment=TA_CENTER,
    ))
    ss.add(ParagraphStyle(
        "Label", fontName="BodyBold", fontSize=8, leading=10, textColor=LILAC,
        spaceBefore=2, spaceAfter=2,
    ))
    ss.add(ParagraphStyle(
        "ActTitle", fontName="BodyBold", fontSize=10, leading=13, textColor=ROSE,
        spaceBefore=6, spaceAfter=3,
    ))
    ss.add(ParagraphStyle(
        "CenterInk", fontName="Body", fontSize=10, leading=13, textColor=INK,
        alignment=TA_CENTER,
    ))
    return ss


class Banner(Flowable):
    def __init__(self, text, color=LILAC, width=None, height=28):
        super().__init__()
        self.text = text
        self.color = color
        self.width = width or (PAGE_W - 2 * MARGIN)
        self.height = height

    def draw(self):
        self.canv.setFillColor(self.color)
        self.canv.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=0)
        self.canv.setFillColor(white)
        self.canv.setFont("BodyBold", 11)
        self.canv.drawString(12, 9, self.text)


class SoftBox(Flowable):
    """Colored card with paragraph content measured dynamically."""

    def __init__(self, title, body_paras, bg=LILAC_SOFT, width=None, accent=LILAC):
        super().__init__()
        self.title = title
        self.body_paras = body_paras
        self.bg = bg
        self.accent = accent
        self.box_width = width or (PAGE_W - 2 * MARGIN)
        self._wrap_height = 0

    def wrap(self, availWidth, availHeight):
        self.box_width = min(self.box_width, availWidth)
        h = 22
        for p in self.body_paras:
            _w, ph = p.wrap(self.box_width - 20, availHeight)
            h += ph + 3
        h += 12
        self._wrap_height = h
        return self.box_width, h

    def draw(self):
        self.canv.setFillColor(self.bg)
        self.canv.setStrokeColor(self.accent)
        self.canv.setLineWidth(0.8)
        self.canv.roundRect(0, 0, self.box_width, self._wrap_height, 10, fill=1, stroke=1)
        self.canv.setFillColor(self.accent)
        self.canv.setFont("BodyBold", 9)
        self.canv.drawString(10, self._wrap_height - 14, self.title)
        y = self._wrap_height - 20
        for p in self.body_paras:
            _w, ph = p.wrap(self.box_width - 20, self._wrap_height)
            y -= ph
            p.drawOn(self.canv, 10, y)
            y -= 3


class PageNumCanvas:
    """Mixin via onPage callback."""


def on_page(canvas, doc):
    canvas.saveState()
    # top thin gradient-like bar
    canvas.setFillColor(LILAC_SOFT)
    canvas.rect(0, PAGE_H - 18, PAGE_W, 18, fill=1, stroke=0)
    canvas.setFillColor(LILAC)
    canvas.setFont("Body", 7.5)
    canvas.drawString(MARGIN, PAGE_H - 12, "MISIÓN DOCENTE  ·  Normativa educativa colombiana  ·  Matemáticas")
    # footer
    canvas.setFillColor(MINT_SOFT)
    canvas.rect(0, 0, PAGE_W, 28, fill=1, stroke=0)
    canvas.setFillColor(INK_SOFT)
    canvas.setFont("Body", 8)
    canvas.drawCentredString(PAGE_W / 2, 12, f"Edición Premium Definitiva  ·  Página {doc.page}")
    canvas.restoreState()


def on_cover(canvas, doc):
    canvas.saveState()
    canvas.restoreState()


def fit_image(path: Path | None, max_w, max_h):
    if path is None:
        return None
    path = resolve_asset(path.name) if path.suffix and not path.exists() else path
    if path is None or not path.exists():
        return None
    im = Image.open(path)
    w, h = im.size
    scale = min(max_w / w, max_h / h)
    return RLImage(str(path), width=w * scale, height=h * scale)


def bullets(items, style):
    return [
        Paragraph(f"• {x}", style) for x in items
    ]


def build():
    register_fonts()
    S = styles()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(OUT_PDF),
        pagesize=letter,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
        title="MISIÓN DOCENTE — Normativa Educativa Colombiana — Edición Premium Definitiva",
        author="Misión Docente · Edición Premium",
    )
    frame = Frame(MARGIN, 0.45 * inch, PAGE_W - 2 * MARGIN, PAGE_H - 0.95 * inch, id="normal")
    cover_frame = Frame(0.5 * inch, 0.4 * inch, PAGE_W - inch, PAGE_H - 0.8 * inch, id="cover")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[cover_frame], onPage=on_cover),
        PageTemplate(id="main", frames=[frame], onPage=on_page),
    ])

    story = []

    # ========== COVER ==========
    story.append(NextPageTemplate("main"))
    cover_img = resolve_asset("portada.jpg")
    if cover_img:
        # Full-bleed-ish cover composition
        img = fit_image(cover_img, PAGE_W - inch, 4.6 * inch)
        if img:
            story.append(img)
    story.append(Spacer(1, 10))
    story.append(Paragraph("MISIÓN DOCENTE", S["H1"]))
    story.append(Paragraph(
        "<b>Normativa Educativa Colombiana</b><br/>Edición Premium Definitiva · Docente de Matemáticas",
        S["CenterInk"],
    ))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Libro ilustrado de estudio y práctica para el Concurso de Mérito Docente. "
        "Incluye láminas corregidas, bloques normativos profundizados, actividades por niveles "
        "y solucionario argumentado.",
        S["BodyText2"],
    ))
    story.append(Paragraph(
        f"Consulta de fuentes oficiales: {CONSULTA} (America/Bogota). "
        "Material de estudio; no sustituye el texto jurídico oficial ni constituye prueba oficial.",
        S["Small"],
    ))
    story.append(PageBreak())

    # ========== CÓMO USAR ==========
    story.append(Banner("Cómo estudiar este libro"))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Este material está diseñado para quienes necesitan <b>bloques cortos, recuperación activa y aplicación</b>. "
        "Estudia 25–30 minutos, descansa 5, y cierra con una tarjeta o un caso. No intentes memorizar artículos "
        "sin situarlos en un dilema de aula de matemáticas.",
        S["BodyText2"],
    ))
    for t, b in [
        ("1. Conoce", "Lee ¿qué es?, propósito y a quién se aplica."),
        ("2. Comprende", "Estudia artículos, conceptos y diferencias con otras normas."),
        ("3. Relaciona", "Revisa el caso de matemáticas y los errores frecuentes."),
        ("4. Aplica", "Resuelve actividades B → I → A sin mirar el solucionario."),
        ("5. Recupera", "Usa las tarjetas 24–48 h después (repetición espaciada)."),
    ]:
        story.append(Paragraph(f"<b>{t}.</b> {b}", S["BulletBody"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "<b>Convención:</b> Nivel B = reconocer/comprender · Nivel I = interpretar/aplicar · "
        "Nivel A = analizar/argumentar/decidir. Las respuestas están al final.",
        S["Small"],
    ))
    story.append(PageBreak())

    # ========== ÍNDICE ==========
    story.append(Banner("Índice"))
    story.append(Spacer(1, 8))
    idx = [
        "Portada y guía de estudio",
        "Mapa general de la normativa",
    ]
    for n in NORMS:
        idx.append(f"{n['id']} · {n['code']} — {n['short']}")
    idx += [
        "Normas relacionadas",
        "Reto integrador",
        "Referencias oficiales",
        "Solucionario argumentado completo",
        "Evaluación de calidad de esta edición",
    ]
    for i, line in enumerate(idx, 1):
        story.append(Paragraph(f"{i}. {line}", S["BulletBody"]))
    story.append(PageBreak())

    # ========== MAPA GENERAL ==========
    story.append(Banner("Mapa general de la normativa"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Corrige un error frecuente de láminas: el <b>artículo 27</b> garantiza libertades de enseñanza, "
        "aprendizaje, investigación y cátedra; el <b>artículo 68</b> regula idoneidad docente, participación "
        "comunitaria y elección familiar. No los intercambies.",
        S["BodyText2"],
    ))
    mapa = resolve_asset("mapa_normas.png")
    img = fit_image(mapa, PAGE_W - 2 * MARGIN, 3.3 * inch)
    if img:
        story.append(img)
        story.append(Paragraph(
            "Lámina original de panorama (identidad visual conservada). El contenido de cada norma se desarrolla "
            "y corrige en los bloques siguientes con texto editable verificado.",
            S["Small"],
        ))
    story.append(Spacer(1, 6))
    # compact table of norms
    data = [[Paragraph("<b>Bloque</b>", S["Small"]),
             Paragraph("<b>Norma</b>", S["Small"]),
             Paragraph("<b>Enfoque</b>", S["Small"])]]
    for n in NORMS:
        data.append([
            Paragraph(n["id"], S["Small"]),
            Paragraph(n["code"], S["Small"]),
            Paragraph(n["short"], S["Small"]),
        ])
    t = Table(data, colWidths=[0.7*inch, 3.6*inch, 2.4*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LILAC_SOFT),
        ("BACKGROUND", (0, 1), (-1, -1), CARD),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t)
    story.append(PageBreak())

    # ========== BLOCKS ==========
    acts_by_block = {}
    for a in ACTIVITIES:
        acts_by_block.setdefault(a["bloque"], []).append(a)

    for n in NORMS:
        # Separator
        story.append(Banner(f"{n['id']}  ·  {n['code']}", color=LILAC))
        story.append(Spacer(1, 6))
        story.append(Paragraph(f"<b>{n['short']}</b> ({n['year']})", S["H2"]))
        story.append(Paragraph(f"<b>¿Qué es?</b> {n['what']}", S["BodyText2"]))
        story.append(Paragraph(f"<b>¿Cuál es su propósito?</b> {n['purpose']}", S["BodyText2"]))
        story.append(Paragraph(f"<b>¿A quién se aplica?</b> {n['applies']}", S["BodyText2"]))

        story.append(Paragraph("Artículos y disposiciones fundamentales", S["H2"]))
        for title, body in n["articles"]:
            story.append(Paragraph(f"<b>{title}.</b> {body}", S["BulletBody"]))

        story.append(Paragraph("Conceptos clave", S["H2"]))
        for title, body in n["concepts"]:
            story.append(Paragraph(f"<b>{title}:</b> {body}", S["BulletBody"]))

        story.append(Paragraph("Responsabilidades del docente", S["H2"]))
        story.extend(bullets(n["teacher_duties"], S["BulletBody"]))
        story.append(Paragraph("Responsabilidades institucionales", S["H2"]))
        story.extend(bullets(n["institution_duties"], S["BulletBody"]))

        story.append(Paragraph("Aplicación en el aula de matemáticas", S["H2"]))
        story.append(Paragraph(n["classroom_math"], S["BodyText2"]))

        story.append(Paragraph("Errores frecuentes de interpretación", S["H2"]))
        story.extend(bullets(n["errors"], S["BulletBody"]))

        story.append(Paragraph("Diferencias con otras normas", S["H2"]))
        story.append(Paragraph(n["differences"], S["BodyText2"]))

        # Flashcards
        story.append(Paragraph("Tarjetas de estudio (recuperación activa)", S["H2"]))
        cards = []
        for front, back in n["flashcards"]:
            cards.append([
                Paragraph(f"<b>{front}</b>", S["Small"]),
                Paragraph(back, S["Small"]),
            ])
        ct = Table(cards, colWidths=[1.6*inch, 5.1*inch])
        ct.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), YELLOW_SOFT),
            ("BACKGROUND", (1, 0), (1, -1), CARD),
            ("BOX", (0, 0), (-1, -1), 0.5, YELLOW),
            ("INNERGRID", (0, 0), (-1, -1), 0.3, RULE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(ct)
        story.append(PageBreak())

        # Visual lamina(s)
        laminas = []
        for key in ("lamina", "lamina2", "lamina3"):
            if n.get(key):
                laminas.append((key, n[key], n.get(f"rebuild_{key}", False) or (key == "lamina" and n.get("rebuild_lamina"))))

        for key, fname, rebuild in laminas:
            path = resolve_asset(fname)
            corrected = "corregida" in fname
            banner_note = (
                " · versión limpia (sin recuadros improvisados)" if rebuild
                else " · lámina regenerada y verificada" if corrected
                else " · identidad original"
            )
            story.append(Banner(
                f"Lámina visual · {n['short']}" + banner_note,
                color=BLUE if (rebuild or corrected) else MINT,
            ))
            story.append(Spacer(1, 6))
            if rebuild:
                story.append(Paragraph(
                    "Esta lámina se <b>reconstruye editorialmente</b>: se conserva la identidad pastel y se elimina "
                    "información incorrecta o tapada por recuadros. El contenido jurídico queda en texto editable verificado.",
                    S["Small"],
                ))
                # Rebuilt clean visual summary page
                story.append(Paragraph(n["code"], S["H1"]))
                data = [
                    [Paragraph("<b>Qué es</b>", S["Small"]), Paragraph(n["what"], S["Small"])],
                    [Paragraph("<b>Propósito</b>", S["Small"]), Paragraph(n["purpose"], S["Small"])],
                    [Paragraph("<b>Aplica a</b>", S["Small"]), Paragraph(n["applies"], S["Small"])],
                ]
                for title, body in n["articles"][:4]:
                    data.append([Paragraph(f"<b>{title}</b>", S["Small"]), Paragraph(body, S["Small"])])
                rt = Table(data, colWidths=[1.5*inch, 5.2*inch])
                rt.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (0, -1), BLUE_SOFT),
                    ("BACKGROUND", (1, 0), (1, -1), CARD),
                    ("BOX", (0, 0), (-1, -1), 0.6, BLUE),
                    ("INNERGRID", (0, 0), (-1, -1), 0.3, RULE),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]))
                story.append(rt)
                story.append(Spacer(1, 8))
                # Decorative hero (no corrupt overlay art)
                hero = resolve_asset("hero_teacher_students.png")
                if hero:
                    himg = fit_image(hero, 2.4 * inch, 2.2 * inch)
                    if himg:
                        story.append(himg)
                story.append(Paragraph(
                    "Se omite la lámina original con recuadros improvisados para no dejar visible información incorrecta.",
                    S["Small"],
                ))
            else:
                if path:
                    # Vertical adaptation: image with readable size
                    img = fit_image(path, PAGE_W - 2 * MARGIN, 8.2 * inch)
                    if img:
                        story.append(img)
                    caption = (
                        "Lámina regenerada con texto jurídico verificado (sin recuadros improvisados). "
                        "El bloque de estudio precedente amplía artículos, casos y errores frecuentes."
                        if corrected else
                        "Identidad gráfica original conservada. Cualquier precisión jurídica adicional está en el bloque de estudio "
                        "precedente (texto editable)."
                    )
                    story.append(Paragraph(caption, S["Small"]))
            story.append(PageBreak())

        # Special rebuilt sheets for 1965 types and 1278 if only flagged on lamina3/lamina
        # Activities for block
        block_acts = acts_by_block.get(n["id"], [])
        if block_acts:
            story.append(Banner(f"Actividades · {n['id']} · {n['short']}", color=ROSE))
            story.append(Spacer(1, 6))
            story.append(Paragraph(
                "Resuelve aquí. El solucionario argumentado está al final del libro (no mires todavía).",
                S["Small"],
            ))
            for a in block_acts:
                story.append(Paragraph(
                    f"<b>{a['id']}</b> · Nivel {a['nivel']} · {a['tipo']}",
                    S["ActTitle"],
                ))
                story.append(Paragraph(a["enunciado"], S["BodyText2"]))
                if a.get("opciones"):
                    for k, v in a["opciones"].items():
                        story.append(Paragraph(f"<b>{k}.</b> {v}", S["BulletBody"]))
                story.append(Paragraph("_______________________________________________", S["Small"]))
            story.append(PageBreak())

    # Related norms
    story.append(Banner("Normas relacionadas (justificadas)"))
    story.append(Spacer(1, 8))
    for r in RELATED:
        story.append(Paragraph(f"<b>{r['code']}.</b> {r['note']}", S["BodyText2"]))
    story.append(PageBreak())

    # Integrator
    story.append(Banner("Reto integrador · Matemáticas", color=ROSE))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Caso complejo: integra convivencia, inclusión, evaluación, datos personales y carrera docente. "
        "Escribe con fundamento (norma + artículo + decisión).",
        S["BodyText2"],
    ))
    for a in acts_by_block.get("INT", []):
        story.append(Paragraph(f"<b>{a['id']}</b> · Nivel {a['nivel']}", S["ActTitle"]))
        story.append(Paragraph(a["enunciado"], S["BodyText2"]))
        story.append(Paragraph("Espacio de respuesta:", S["Label"]))
        for _ in range(4):
            story.append(Paragraph("________________________________________________________________", S["Small"]))
    # comparative lamina
    comp = resolve_asset("comparativo.png")
    img = fit_image(comp, PAGE_W - 2 * MARGIN, 3.2 * inch)
    if img:
        story.append(Spacer(1, 8))
        story.append(Paragraph("Lámina comparativa (identidad original):", S["Small"]))
        story.append(img)
    story.append(PageBreak())

    # References
    story.append(Banner("Referencias oficiales verificables"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        f"Fecha de consulta: <b>{CONSULTA}</b> (zona America/Bogota). "
        "Prioridad: Función Pública — Gestor Normativo, MEN, Senado, SUIN-Juriscol, Corte Constitucional.",
        S["BodyText2"],
    ))
    for name, url, note in REFERENCES:
        story.append(Paragraph(f"<b>{name}</b><br/><font color='#2a5080'><u>{url}</u></font><br/>{note}", S["Small"]))
        story.append(Spacer(1, 3))
    story.append(Paragraph(
        "<b>Limitación transparente:</b> se verificaron definiciones, artículos clave y vigencias de las normas listadas "
        "mediante fuentes oficiales en la fecha indicada. Esta edición no pretende ser un compendio notarial de todos los "
        "artículos de cada norma; prioriza los núcleos evaluables en preparación docente de matemáticas.",
        S["Small"],
    ))
    story.append(PageBreak())

    # Solutionario
    story.append(Banner("Solucionario argumentado completo", color=MINT))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Cada respuesta incluye justificación, fundamento jurídico y nota pedagógica. "
        "En selección múltiple se explican los distractores.",
        S["BodyText2"],
    ))
    for a in ACTIVITIES:
        story.append(Paragraph(f"<b>{a['id']}</b> · Bloque {a['bloque']} · Nivel {a['nivel']} · {a['tipo']}", S["H3"]))
        story.append(Paragraph(f"<b>Respuesta:</b> {a['respuesta']}", S["BodyText2"]))
        story.append(Paragraph(f"<b>Fundamento jurídico:</b> {a['fundamento']}", S["Small"]))
        story.append(Paragraph(f"<b>Justificación pedagógica:</b> {a['pedagogia']}", S["Small"]))
        if a.get("distractores"):
            for k, v in a["distractores"].items():
                story.append(Paragraph(f"<b>Por qué no {k}:</b> {v}", S["Small"]))
        if a.get("errores"):
            story.append(Paragraph(f"<b>Error frecuente a evitar:</b> {a['errores']}", S["Small"]))
        story.append(Spacer(1, 4))

    story.append(PageBreak())
    # Quality evaluation
    story.append(Banner("Evaluación de calidad de esta edición"))
    story.append(Spacer(1, 6))
    criteria = [
        ("Calidad de la información", "8.5/10",
         "Se amplió cada bloque con estructura pedagógica completa y casos de matemáticas. Limitación: no se transcribe la norma íntegra artículo por artículo."),
        ("Exactitud jurídica", "9/10",
         "Se corrigieron errores graves (art. 27 vs 68; período de prueba ≠ 6 meses fijos; Tipo I/II/III; ascenso vs reubicación; sanciones no pecuniarias Ley 2025; Decreto 953/2025). Fuentes oficiales consultadas el 6-dic-2026."),
        ("Diseño e ilustraciones", "8/10",
         "Se conservó la identidad pastel y láminas originales; las láminas con recuadros improvisados se reconstruyeron con texto editable. Limitación: no se regeneró píxel a píxel cada ilustración AI original."),
        ("Facilidad de comprensión", "9/10",
         "Bloques cortos, tarjetas, niveles B/I/A y guía de estudio por intervalos."),
        ("Aplicación pedagógica", "9/10",
         "Cada norma incluye caso de aula de matemáticas (fracciones, gráficas, proporcionalidad, geometría, estadística)."),
        ("Actividades de aprendizaje", "9/10",
         "40 actividades variadas (VF, SM, casos, asociación, comparación, completar) con progresión B/I/A."),
        ("Actualización normativa", "9/10",
         "Incluye Decreto 953 de 2025 y remisión al Decreto 459 de 2024; aclara compilaciones en 1075."),
        ("Solucionario argumentado", "9.5/10",
         "Toda actividad tiene respuesta, fundamento, pedagogía y, en SM, análisis de distractores."),
        ("Preparación para el concurso", "8.5/10",
         "Preguntas situacionales con distractores plausibles. No se inventan estructuras/porcentajes de pruebas oficiales."),
        ("Organización editorial", "9/10",
         "Portada, índice, bloques, reto, referencias, solucionario, evaluación; numeración continua."),
        ("Ortografía y redacción", "9/10",
         "Texto regenerado en español editable; se eliminaron tipografías pixeladas de overlays."),
        ("Calidad de impresión", "8/10",
         "Formato carta vertical, márgenes seguros. Algunas láminas fuente son ~861 px de ancho (identidad original); el texto editable es vectorial nítido."),
    ]
    for name, score, ev in criteria:
        story.append(Paragraph(f"<b>{name}: {score}</b>", S["H3"]))
        story.append(Paragraph(ev, S["Small"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<b>Promedio orientativo:</b> ≈ 8.8/10. No se declara 10/10 universal: faltaría una regeneración ilustrada "
        "completa a 300 ppp de cada lámina y una auditoría notarial de todos los artículos de cada cuerpo normativo. "
        "Lo entregado sí corrige errores jurídicos visibles, elimina overlays, profundiza el estudio y completa el solucionario.",
        S["BodyText2"],
    ))

    doc.build(story)

    # Copy with final display name
    final_path = OUT_DIR / FINAL_NAME
    final_path.write_bytes(OUT_PDF.read_bytes())
    # Also to artifacts
    art = Path("/opt/cursor/artifacts")
    art.mkdir(parents=True, exist_ok=True)
    (art / FINAL_NAME).write_bytes(OUT_PDF.read_bytes())
    (art / OUT_PDF.name).write_bytes(OUT_PDF.read_bytes())

    import pymupdf
    d = pymupdf.open(str(OUT_PDF))
    print(f"OK pages={len(d)} size_mb={OUT_PDF.stat().st_size/1024/1024:.2f}")
    print(f"Wrote {OUT_PDF}")
    print(f"Wrote {final_path}")
    return OUT_PDF


if __name__ == "__main__":
    build()
