"""
main.py
Sistema Experto Médico - Hipertensión
Este módulo implementa una interfaz gráfica de usuario (GUI) utilizando Flet para el diagnóstico de 
hipertensión arterial, integrando reconocimiento de voz, historial clínico, árbol de decisión visual 
y comunicación con servicios externos (Node-RED y Telegram) para la consulta y envío de diagnósticos. 
Incluye helpers de UI, manejo de temas oscuros, y lógica para la interacción con el usuario y el backend.

Funciones principales:
- main(page_: ft.Page): Función principal que inicializa y configura la interfaz de usuario, los estilos, 
la lógica de consulta, el reconocimiento de voz y el servidor Flask embebido.
- limpiar_interfaz(): Limpia los campos de diagnóstico y explicación, y reinicia las opciones.
- mostrar_mensaje(texto, color): Muestra mensajes en el historial de diagnósticos.
- toggle_grabacion(e): Inicia o detiene la grabación de voz para ingresar síntomas.
- iniciar_grabacion(): Captura y transcribe voz a texto usando SpeechRecognition.
- detener_grabacion(): Placeholder para detener la grabación (no implementado).
- consultar_diagnostico(e): Envía los síntomas al backend para obtener un diagnóstico.
- procesar_respuesta(datos): Procesa la respuesta del backend y actualiza la UI.
- mostrar_detalle_opcion(e): Muestra la explicación de la opción seleccionada.
Componentes UI:
- Campo de texto para síntomas (manual o por voz).
- Botón para activar/desactivar reconocimiento de voz.
- Botón para consultar diagnóstico.
- Panel de historial clínico.
- Panel de diagnóstico y explicación.
- Opciones de diagnóstico seleccionables.
- Árbol de decisión visual para hipertensión.
Integraciones:
- Reconocimiento de voz (SpeechRecognition).
- Comunicación HTTP con Node-RED para diagnóstico y envío a Telegram.
- Servidor Flask embebido para posibles integraciones futuras.
Requiere:
- flet
- requests
- speech_recognition
- flask
"""
import flet as ft
import requests
from datetime import datetime
import speech_recognition as sr
from flask import Flask
import threading


def main(page_: ft.Page):
    # =================== CONFIG PÁGINA (solo estilo) ===================
    global page, campo_sintomas
    page = page_
    page.title = "Sistema Experto Médico - Hipertensión"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 0

    # Paleta 
    C_BG_1 = "#0b0b0c"
    C_BG_2 = "#111827"
    C_CARD = "#1f2937"
    C_BORDER = "#374151"
    C_TXT = ft.colors.WHITE
    C_MUTED = "#9CA3AF"
    C_PRIMARY = "#2563EB"
    C_PRIMARY_HOVER = "#1D4ED8"

    # ----------------------- Helpers UI -----------------------
    def card(content, *, padding=16, height=None, width=None):
        return ft.Container(
            content,
            bgcolor=C_CARD,
            border=ft.border.all(1, C_BORDER),
            border_radius=16,
            padding=padding,
            height=height,
            width=width,
        )

    def subtle_container(content, *, padding=12, height=None):
        return ft.Container(
            content,
            bgcolor=C_BG_2,
            border=ft.border.all(1, C_BORDER),
            border_radius=12,
            padding=padding,
            height=height,
        )

    def primary_button(text, on_click=None, icon=None, padding=18):
        return ft.ElevatedButton(
            text,
            icon=icon,
            on_click=on_click,
            style=ft.ButtonStyle(
                padding=padding,
                bgcolor={
                    ft.ControlState.DEFAULT: C_PRIMARY,
                    ft.ControlState.HOVERED: C_PRIMARY_HOVER,
                },
                color=C_TXT,
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
        )

    # ================== Limpieza / mensajes ===================
    def limpiar_interfaz():
        diagnostico_actual.value = ""
        explicacion_actual.value = ""
        grupo_radios.content.controls = []
        page.update()

    def mostrar_mensaje(texto, color):
        historial_diagnosticos.controls.append(ft.Text(texto, color=color, size=14))
        page.update()

    # ======================= Voz ==============================
    reconocedor = sr.Recognizer()
    grabando = False
    boton_voz: ft.ElevatedButton | None = None

    def toggle_grabacion(e):
        nonlocal grabando
        if not grabando:
            iniciar_grabacion()
            boton_voz.text = "🛑 Detener Voz"
            boton_voz.style = ft.ButtonStyle(
                bgcolor={ft.ControlState.DEFAULT: "#DC2626", ft.ControlState.HOVERED: "#B91C1C"},
                color=C_TXT,
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=18,
            )
        else:
            detener_grabacion()
            boton_voz.text = "🎤 Comandos por Voz"
            boton_voz.style = ft.ButtonStyle(
                bgcolor={ft.ControlState.DEFAULT: C_PRIMARY, ft.ControlState.HOVERED: C_PRIMARY_HOVER},
                color=C_TXT,
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=18,
            )
        grabando = not grabando
        page.update()

    def iniciar_grabacion():
        def grabacion_thread():
            with sr.Microphone() as source:
                reconocedor.adjust_for_ambient_noise(source)
                audio = reconocedor.listen(source)
                try:
                    texto = reconocedor.recognize_google(audio, language="es-ES")
                    campo_sintomas.value = texto
                    page.update()
                except Exception as e:
                    mostrar_mensaje(f"❌ Error de voz: {str(e)}", ft.colors.RED)

        threading.Thread(target=grabacion_thread, daemon=True).start()

    def detener_grabacion():
        pass  # sin manejo extra

    # ================== UI base (estética) ====================
    header_icon = ft.Icon(name=ft.icons.HEART_BROKEN, size=64, color="#60A5FA")
    header_title = ft.Text(
        "Diagnóstico de Hipertensión",
        size=32,
        weight=ft.FontWeight.BOLD,
        color=C_TXT,
        text_align=ft.TextAlign.CENTER,
    )

    campo_sintomas = ft.TextField(
        label="Describe síntomas o usa voz…",
        multiline=True,
        min_lines=3,
        border_color=C_BORDER,
        bgcolor=C_BG_2,
        color=C_TXT,
        cursor_color=C_TXT,
        hint_style=ft.TextStyle(color=C_MUTED),
        border_radius=12,
    )

    # =================== Árbol (visual) ======================
    def crear_arbol_hipertension():
        return ft.Column(
            [
                ft.ExpansionTile(
                    title=ft.Text("1. Síntomas Primarios", weight="bold", color=ft.colors.RED),
                    controls=[
                        ft.ListTile(title=ft.Text("Cefalea, mareos, visión borrosa, epistaxis")),
                        ft.ExpansionTile(
                            title=ft.Text("2. Clasificación TA", weight="bold"),
                            controls=[
                                ft.ListTile(title=ft.Text("Normal: <120/<80, Elevada: 120-129/<80")),
                                ft.ListTile(title=ft.Text("Hipertensión Etapa 1: 130-139/80-89")),
                                ft.ListTile(title=ft.Text("Hipertensión Etapa 2: ≥140/90")),
                                ft.ExpansionTile(
                                    title=ft.Text("3. Factores de Riesgo", weight="bold"),
                                    controls=[
                                        ft.ListTile(title=ft.Text("Edad >65, obesidad, sedentarismo")),
                                        ft.ListTile(title=ft.Text("AF familiares, dieta alta en sodio")),
                                        ft.ExpansionTile(
                                            title=ft.Text("4. Comorbilidades", weight="bold"),
                                            controls=[
                                                ft.ListTile(title=ft.Text("Diabetes, ERC, dislipidemia, AOS")),
                                                ft.ExpansionTile(
                                                    title=ft.Text("5. Evaluación Inicial", weight="bold"),
                                                    controls=[
                                                        ft.ListTile(title=ft.Text("Historia clínica completa")),
                                                        ft.ListTile(title=ft.Text("Examen físico: peso, talla, IMC")),
                                                        ft.ExpansionTile(
                                                            title=ft.Text("6. Exámenes de Laboratorio", weight="bold"),
                                                            controls=[
                                                                ft.ListTile(title=ft.Text("Hemograma, glucosa, lípidos, creatinina")),
                                                                ft.ListTile(title=ft.Text("EGO, K+, Na+, TSH (según caso)")),
                                                            ],
                                                        ),
                                                    ],
                                                ),
                                            ],
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
            ],
            spacing=4,
        )

    arbol_hipertension = crear_arbol_hipertension()

    # ==================== Estado UI ==========================
    diagnostico_actual = ft.Text("", size=16, weight="bold", color=C_TXT)
    explicacion_actual = ft.Text("", size=14, color=C_TXT)
    grupo_radios = ft.RadioGroup(content=ft.Column([]))
    historial_diagnosticos = ft.Column([], scroll=ft.ScrollMode.AUTO)

    # ================== Lógica de consulta ===================
    def consultar_diagnostico(e):
        sintomas = campo_sintomas.value.strip()
        if not sintomas:
            mostrar_mensaje("⚠️ Describe síntomas o usa voz", ft.colors.RED)
            return

        limpiar_interfaz()
        mostrar_mensaje("🔍 Analizando...", ft.colors.BLUE)

        try:
            response = requests.post(
                "http://127.0.0.1:1880/pregunta",
                json={"pregunta": sintomas, "tipo": "hipertension"},
                timeout=15,
            )

            if response.status_code == 200:
                procesar_respuesta(response.json())
            else:
                mostrar_mensaje(f"❌ Error del servidor: {response.status_code}", ft.colors.RED)

        except Exception as e:
            mostrar_mensaje(f"❌ Error de conexión: {str(e)}", ft.colors.RED)

    def procesar_respuesta(datos):
        if "error" in datos:
            mostrar_mensaje(f"❌ {datos['error']}", ft.colors.RED)
            return

        diagnostico_actual.value = datos.get("diagnostico", "Diagnóstico no disponible")
        explicacion_actual.value = datos.get("explicacion", "")

        # Label como str para evitar repr del objeto Text
        grupo_radios.content.controls = [
            ft.Radio(
                value=op.get("valor"),
                label=op.get("texto", "Opción"),
                data=op.get("explicacion", ""),
            )
            for op in datos.get("opciones", [])
        ]

        historial_diagnosticos.controls.append(
            ft.Card(
                subtle_container(
                    ft.Column(
                        [
                            ft.Text(f"📅 {datetime.now().strftime('%H:%M')}", size=12, color=C_MUTED),
                            ft.Text(datos.get("diagnostico", ""), weight="bold", color=C_TXT),
                            ft.Text(datos.get("explicacion", ""), size=12, color=C_TXT),
                        ],
                        spacing=6,
                    ),
                    padding=12,
                )
            )
        )

        mostrar_mensaje("✅ Diagnóstico generado", ft.colors.GREEN)
        page.update()

        # Envío a Node-RED/Telegram
        chat_id = "5305160310"
        respuesta = datos.get("diagnostico", "Diagnóstico no disponible")
        try:
            response = requests.post(
                "http://127.0.0.1:1880/respuesta",
                json={"chatId": chat_id, "respuesta": respuesta},
                timeout=10,
            )
            if response.status_code == 200:
                mostrar_mensaje("✅ Diagnóstico enviado a Telegram", ft.colors.GREEN)
            else:
                mostrar_mensaje(f"❌ Error enviando a Telegram: {response.status_code}", ft.colors.RED)
        except Exception as e:
            print(f"❌ Error enviando a Telegram: {str(e)}")

    def mostrar_detalle_opcion(e):
        if grupo_radios.value:
            for opcion in grupo_radios.content.controls:
                if opcion.value == grupo_radios.value:
                    explicacion_actual.value = opcion.data
                    break
        page.update()

    # =================== Paneles (2 columnas) =================
    # Botón de voz
    boton_voz = ft.ElevatedButton(
        "🎤 Comandos por Voz",
        on_click=toggle_grabacion,
        style=ft.ButtonStyle(
            bgcolor={ft.ControlState.DEFAULT: C_PRIMARY, ft.ControlState.HOVERED: C_PRIMARY_HOVER},
            color=C_TXT,
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=18,
        ),
    )

    panel_izquierdo = card(
        ft.Column(
            [
                campo_sintomas,
                ft.Row([boton_voz], spacing=12),
                primary_button("🔍 Consultar Diagnóstico", on_click=consultar_diagnostico, icon=ft.icons.SEARCH),
                ft.Divider(color=C_BORDER),
                ft.Text("📊 Historial Clínico", weight="bold", color=C_TXT),
                subtle_container(
                    ft.Column([historial_diagnosticos], scroll=ft.ScrollMode.AUTO),
                    height=300,
                ),
            ],
            spacing=14,
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH, 
        )
    )

    panel_derecho = card(
        ft.Column(
            [
                ft.Text("🩺 Diagnóstico", weight="bold", color=C_TXT),
                subtle_container(diagnostico_actual, padding=12),
                ft.Text("📝 Explicación", weight="bold", color=C_TXT),
                subtle_container(explicacion_actual, padding=12),
                ft.Divider(color=C_BORDER),
                ft.Text("🔍 Opciones", weight="bold", color=C_TXT),
                subtle_container(ft.Column([grupo_radios], scroll=ft.ScrollMode.AUTO), height=220),
            ],
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
    )

    grupo_radios.on_change = mostrar_detalle_opcion

    # Panel árbol (al final, ancho completo)
    panel_arbol = card(
        ft.Column(
            [
                ft.Text("🌳 Árbol de Decisión (Hipertensión)", weight="bold", color=C_TXT),
                subtle_container(ft.Column([arbol_hipertension], scroll=ft.ScrollMode.AUTO), height=500),
            ],
            spacing=14,
        )
    )

    # =================== Layout raíz ==========================
    root = ft.Container(
        expand=True,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=[C_BG_1, "#0e0e10"],
        ),
        content=ft.Column(
            [
                ft.Container(
                    ft.Column([header_icon, header_title], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=4),
                    padding=20,
                ),
                ft.Container(
                    ft.Column(
                        [
                            # --- 2 columnas principales ---
                            ft.ResponsiveRow(
                                [
                                    ft.Container(panel_izquierdo, col={"xs": 12, "md": 6, "lg": 6}),
                                    ft.Container(panel_derecho,  col={"xs": 12, "md": 6, "lg": 6}),
                                ],
                                run_spacing=16,
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            # --- Árbol al final ---
                            ft.Container(panel_arbol, col={"xs": 12}),
                        ],
                        spacing=20,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=20,
                ),
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    page.add(root)

    # =================== Flask ========================
    app = Flask(__name__)
    threading.Thread(target=lambda: app.run(port=5000), daemon=True).start()


if __name__ == "__main__":
    ft.app(target=main)
