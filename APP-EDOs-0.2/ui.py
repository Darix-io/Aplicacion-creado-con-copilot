"""
Módulo de Interfaz de Usuario
Proporciona la interfaz gráfica en Flet para la aplicación de EDOs.
"""

import flet as ft
from typing import Callable, Dict, Any
from utils import Validador, Formateador, Configuracion
from solvers import EDOSolver
from sympy import latex
import io
from PIL import Image
import matplotlib.pyplot as plt


class InterfazPrincipal:
    def _extraer_coeficientes_segundo_orden(self, ecuacion_str: str):
        """
        Extrae coeficientes a, b, c y f(x) de una ecuación tipo y'' + b*y' + c*y = f(x)
        Devuelve (a, b, c, f)
        """
        import re
        # Normalizar ecuación
        ecuacion = ecuacion_str.replace(' ', '')
        # Separar lados
        if '=' not in ecuacion:
            return None, None, None, None
        left, right = ecuacion.split('=', 1)
        # Inicializar coeficientes
        a, b, c = '0', '0', '0'
        # Buscar coeficientes con regex
        # y''
        m_a = re.search(r"([+-]?\d*\.?\d*)y''", left)
        a = m_a.group(1) if m_a else '0'
        a = '1' if a in ('', '+') else ('-1' if a == '-' else a)
        # y'
        m_b = re.search(r"([+-]?\d*\.?\d*)y'", left)
        b = m_b.group(1) if m_b else '0'
        b = '1' if b in ('', '+') else ('-1' if b == '-' else b)
        # y
        m_c = re.search(r"([+-]?\d*\.?\d*)y(?![''])", left)
        c = m_c.group(1) if m_c else '0'
        c = '1' if c in ('', '+') else ('-1' if c == '-' else c)
        # f(x)
        f = right if right else '0'
        return a, b, c, f
    
    def __init__(self):
        """Inicializa la interfaz."""
        self.solver = EDOSolver()
        self.config = Configuracion()
        self.validador = Validador()
        self.formateador = Formateador()
        self.tipo_edo_seleccionado = "primer_orden"
        
        # Estado persistente de campos para primer orden
        self.estado_primer_orden = {
            'ecuacion': '',
            'y0': '1',
            'aplicar_cc': False,
        }
        
        # Estado persistente de campos para segundo orden
        self.estado_segundo_orden = {
            'a': '1',
            'b': '2',
            'c': '1',
            'f': '0',
            'y0': '1',
            'yp0': '0',
            'aplicar_cc': False,
        }
        
    def construir_pagina_principal(self) -> ft.Page:
        """
        Construye la página principal de la aplicación.
        
        Returns:
            Página de Flet configurada
        """
        page = ft.Page()
        self.page = page  # <-- Asegura referencia para diálogos
        page.title = "Differential Equations Solver"
        page.theme_mode = ft.ThemeMode.LIGHT
        page.window_width = self.config.UI['ancho_pantalla']
        page.window_height = self.config.UI['alto_pantalla']
        page.padding = 0
        page.margin = 0
        
        # Tema personalizado
        page.theme = ft.Theme(
            color_scheme=ft.ColorScheme(
                primary=self.config.COLORES['primario'],
                secondary=self.config.COLORES['secundario'],
                error=self.config.COLORES['error'],
            )
        )
        
        page.add(self.crear_contenido_principal())
        return page
    
    def crear_contenido_principal(self) -> ft.Container:
        """
        Crea el contenido principal de la aplicación.
        
        Returns:
            Container con scroll vertical tipo mobile
        """
        # Encabezado
        encabezado = self._crear_encabezado()

        # Selector de tipo de EDO
        selector_tipo = self._crear_selector_tipo()

        # Área de entrada dinámica
        self.area_entrada = ft.Column(
            spacing=self.config.UI['espaciado'],
            controls=[]
        )
        # No actualizar aquí, solo inicializar con controls primer orden
        if self.tipo_edo_seleccionado == "primer_orden":
            self.area_entrada.controls = self._crear_entrada_primer_orden()
        else:
            self.area_entrada.controls = self._crear_entrada_segundo_orden()

        # Área de solución
        self.area_solucion = ft.Container(
            content=ft.Row([
                ft.Icon(name="check_circle", color="#2196F3", size=32),
                ft.Text(
                    "La solución aparecerá aquí",
                    color=self.config.COLORES['texto'],
                    size=12
                ),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor="#E3F2FD",  # Fondo azul claro
            border=ft.border.all(2, "#2196F3"),
            border_radius=self.config.UI['radio_boton'],
            padding=self.config.UI['padding'],
            height=200,
        )

        # Botones principales
        botones = self._crear_botones_principales()

        # Contenido principal con scroll vertical
        contenido_scroll = ft.Column(
            spacing=self.config.UI['espaciado'],
            controls=[
                encabezado,
                selector_tipo,
                ft.Divider(),
                self.area_entrada,
                ft.Divider(),
                ft.Text("Solución:", weight=ft.FontWeight.BOLD, size=14),
                self.area_solucion,
                botones,
            ],
        )

        # Envolver en un contenedor con scroll vertical tipo mobile
        return ft.Container(
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[contenido_scroll],
                expand=True,
            ),
            expand=True,
            padding=self.config.UI['padding'],
        )
    
    def _crear_encabezado(self) -> ft.Column:
        """
        Crea el encabezado de la aplicación.
        
        Returns:
            Column con el encabezado
        """
        return ft.Column(
            controls=[
                ft.Row(
                    controls=[
                            ft.Icon(
                                name="functions",
                                size=40,
                                color=self.config.COLORES['primario']
                            ),
                        ft.Text(
                            "DIFFERENTIAL SOLVER",
                            weight=ft.FontWeight.BOLD,
                            size=24,
                            color=self.config.COLORES['primario']
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Text(
                    "Resolución de Ecuaciones Diferenciales Ordinarias",
                    size=12,
                    color=self.config.COLORES['texto'],
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            spacing=self.config.UI['espaciado'],
        )
    
    def _crear_selector_tipo(self) -> ft.Column:
        """
        Crea el selector de tipo de EDO.
        
        Returns:
            Column con el selector
        """
        def on_cambio_tipo(e):
            self.tipo_edo_seleccionado = self.radio_group.value
            self.actualizar_area_entrada()
        
        self.radio_group = ft.RadioGroup(
            content=ft.Row(
                controls=[
                    ft.Radio(value="primer_orden", label="Primer Orden"),
                    ft.Radio(value="segundo_orden", label="Segundo Orden"),
                ],
                spacing=self.config.UI['espaciado'],
            ),
            on_change=on_cambio_tipo
        )
        self.radio_group.value = "primer_orden"
        
        return ft.Column(
            controls=[
                ft.Text(
                    "Tipo de Ecuación:",
                    weight=ft.FontWeight.BOLD,
                    size=13
                ),
                self.radio_group,
            ],
            spacing=self.config.UI['espaciado'],
        )
    
    def actualizar_area_entrada(self):
        """Actualiza el área de entrada según el tipo de EDO seleccionado."""
        # Guardar estado actual antes de cambiar
        if self.tipo_edo_seleccionado == "primer_orden":
            try:
                self.estado_primer_orden['ecuacion'] = self.campo_ecuacion.value or ''
                self.estado_primer_orden['y0'] = self.campo_y0.value or '1'
                self.estado_primer_orden['aplicar_cc'] = self.toggle_cc.value
            except Exception:
                pass
        else:
            try:
                self.estado_segundo_orden['a'] = self.campo_a.value or '1'
                self.estado_segundo_orden['b'] = self.campo_b.value or '2'
                self.estado_segundo_orden['c'] = self.campo_c.value or '1'
                self.estado_segundo_orden['f'] = self.campo_f.value or '0'
                self.estado_segundo_orden['y0'] = self.campo_y0_2o.value or '1'
                self.estado_segundo_orden['yp0'] = self.campo_yp0_2o.value or '0'
                self.estado_segundo_orden['aplicar_cc'] = self.toggle_cc_2o.value
            except Exception:
                pass
        
        # Limpiar controles
        self.area_entrada.controls.clear()
        
        # Crear nuevos controles con estado guardado
        if self.tipo_edo_seleccionado == "primer_orden":
            self.area_entrada.controls = self._crear_entrada_primer_orden()
        else:
            self.area_entrada.controls = self._crear_entrada_segundo_orden()
        
        self.area_entrada.update()
    
    def _crear_entrada_primer_orden(self) -> list:
        """
        Crea los campos de entrada para EDO de primer orden.
        
        Returns:
            Lista con los controls
        """
        # Campo de ecuación
        self.campo_ecuacion = ft.TextField(
            label="Ecuación (ej: y' + 2*y = x)",
            helper_text="Usa y' para la derivada. Ej: y' + 2*y = x",
            min_lines=1,
            filled=True,
            bgcolor=self.config.COLORES['fondo'],
            autofocus=True,
            hint_text="Introduce la ecuación aquí",
            value=self.estado_primer_orden['ecuacion'],
            on_submit=lambda e: self._resolver(),
            on_change=lambda e: self._actualizar_estado_boton(),
        )
        
        
        # Condiciones iniciales
        self.campo_y0 = ft.TextField(
            label="Condición inicial y(0) =",
            value=self.estado_primer_orden['y0'],
            filled=True,
            bgcolor=self.config.COLORES['fondo'],
            hint_text="Valor numérico, p.ej. 1",
            on_submit=lambda e: self._resolver(),
            on_change=lambda e: self._actualizar_estado_boton(),
        )
        
        
        # Toggle para condiciones iniciales
        def on_cambio_toggle(e):
            self.estado_primer_orden['aplicar_cc'] = e.control.value
            self.campo_y0.visible = e.control.value
            try:
                self.campo_y0.update()
            except Exception:
                pass  # Control aún no está en página
        
        self.toggle_cc = ft.Switch(
            label="Aplicar Condiciones Iniciales",
            value=self.estado_primer_orden['aplicar_cc'],
            on_change=on_cambio_toggle,
        )
        self.campo_y0.visible = self.estado_primer_orden['aplicar_cc']
        
        return [
            ft.Text("Ecuación Diferencial:", weight=ft.FontWeight.BOLD, size=12),
            self.campo_ecuacion,
            self.toggle_cc,
            self.campo_y0,
        ]
    
    def _crear_entrada_segundo_orden(self) -> list:
        """
        Crea los campos de entrada para EDO de segundo orden.
        
        Returns:
            Lista con los controls
        """
        # Campo de ecuación (igual que primer orden, pero para segundo orden)
        self.campo_ecuacion_2o = ft.TextField(
            label="Ecuación (ej: y'' + 2*y' + y = 0)",
            helper_text="Usa y'' y y' para derivadas. Ej: y'' + 2*y' + y = 0",
            min_lines=1,
            filled=True,
            bgcolor=self.config.COLORES['fondo'],
            autofocus=True,
            hint_text="Introduce la ecuación aquí",
            value=self.estado_segundo_orden.get('ecuacion', ''),
            on_submit=lambda e: self._resolver(),
            on_change=lambda e: self._actualizar_estado_boton(),
        )

        # Condición inicial principal
        self.campo_y0_2o = ft.TextField(
            label="Condición inicial y(0) =",
            value=self.estado_segundo_orden['y0'],
            filled=True,
            bgcolor=self.config.COLORES['fondo'],
            hint_text="Valor numérico, p.ej. 1",
            on_submit=lambda e: self._resolver(),
            on_change=lambda e: self._actualizar_estado_boton(),
        )

        # Condición inicial adicional: y'(0)
        self.campo_yp0_2o = ft.TextField(
            label="Condición inicial y'(0) =",
            value=self.estado_segundo_orden.get('yp0', '0'),
            filled=True,
            bgcolor=self.config.COLORES['fondo'],
            hint_text="Valor numérico, p.ej. 0",
            on_submit=lambda e: self._resolver(),
            on_change=lambda e: self._actualizar_estado_boton(),
        )

        # Toggle para condiciones iniciales
        def on_cambio_toggle_2o(e):
            self.estado_segundo_orden['aplicar_cc'] = e.control.value
            self.campo_y0_2o.visible = e.control.value
            self.campo_yp0_2o.visible = e.control.value
            try:
                self.campo_y0_2o.update()
                self.campo_yp0_2o.update()
            except Exception:
                pass

        self.toggle_cc_2o = ft.Switch(
                label="Aplicar Condiciones Iniciales",
                value=self.estado_segundo_orden['aplicar_cc'],
                on_change=on_cambio_toggle_2o,
            )
        self.campo_y0_2o.visible = self.estado_segundo_orden['aplicar_cc']
        self.campo_yp0_2o.visible = self.estado_segundo_orden['aplicar_cc']

        return [
            ft.Text("Ecuación Diferencial:", weight=ft.FontWeight.BOLD, size=12),
            self.campo_ecuacion_2o,
            self.toggle_cc_2o,
            ft.Row([
                self.campo_y0_2o,
                self.campo_yp0_2o,
            ], spacing=10),
        ]
    
    def _crear_botones_principales(self) -> ft.Row:
        """
        Crea los botones principales de la aplicación.
        
        Returns:
            Row con los botones
        """
        def on_click_resolver(e):
            self._resolver()
        
        def on_click_limpiar(e):
            self._limpiar()
        
        self.boton_resolver = ft.ElevatedButton(
            text="RESOLVER",
            on_click=on_click_resolver,
            style=ft.ButtonStyle(
                bgcolor=self.config.COLORES['primario'],
                color="white",
            ),
            tooltip="Resolver la ecuación con los datos actuales",
            width=200,
            height=50,
            disabled=True,
        )
        
        boton_limpiar = ft.OutlinedButton(
            text="LIMPIAR",
            on_click=on_click_limpiar,
            tooltip="Restablecer los campos a sus valores por defecto",
            width=200,
            height=50,
        )
        
        return ft.Row(
            controls=[self.boton_resolver, boton_limpiar],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=self.config.UI['espaciado'],
        )
    
    def _resolver(self):
        """Resuelve la ecuación diferencial."""
        try:
            resultado = None
            
            if self.tipo_edo_seleccionado == "primer_orden":
                ecuacion = (self.campo_ecuacion.value or "").strip()
                
                # Validar
                valido, msg = self.validador.validar_ecuacion_primo_orden(ecuacion)
                if not valido:
                    # marcar visualmente el campo y mostrar error
                    try:
                        self.campo_ecuacion.bgcolor = self.config.COLORES.get('error_light', '#FFEBEE')
                        self.campo_ecuacion.update()
                    except:
                        pass
                    self._mostrar_error(msg)
                    return
                
                # Resolver
                resultado = self.solver.resolver_edo_primer_orden(ecuacion)
                
                # Aplicar condiciones iniciales si está activo
                if self.toggle_cc.value and resultado['exito']:
                    try:
                        y0 = float(self.campo_y0.value or 0)
                        condiciones = {'y0': y0}
                        cc_resultado = self.solver.aplicar_condiciones_iniciales(
                            resultado.get('solucion_obj', resultado['solucion']),
                            condiciones,
                            orden=1
                        )
                        if cc_resultado['exito']:
                            resultado['solucion_particular'] = cc_resultado['solucion_particular']
                            resultado['pasos'].append(f"Condición inicial: y(0) = {y0}")
                            # Añadir detalle de constantes calculadas
                            consts = cc_resultado.get('constantes', {})
                            if consts:
                                try:
                                    # asegurar que exista la sección de pasos detallados
                                    if 'pasos_detallados' not in resultado:
                                        resultado['pasos_detallados'] = []
                                    for k, v in consts.items():
                                        resultado['pasos_detallados'].append(f"Constante calculada: {k} = {v}")
                                except Exception:
                                    pass
                    except Exception as e:
                        pass
            
            else:  # segundo_orden
                ecuacion_2o = (self.campo_ecuacion_2o.value or "").strip()
                a, b, c, f = self._extraer_coeficientes_segundo_orden(ecuacion_2o)
                if None in (a, b, c, f):
                    self._mostrar_error("La ecuación debe tener el formato correcto, por ejemplo: y'' + y' + 6*y = 0")
                    return
                # Resolver
                resultado = self.solver.resolver_edo_segundo_orden(a, b, c, f)
                
                # Aplicar condiciones iniciales si está activo
                if self.toggle_cc_2o.value and resultado['exito']:
                    try:
                        y0 = float(self.campo_y0_2o.value or 0)
                        yp0 = float(self.campo_yp0_2o.value or 0)
                        condiciones = {'y0': y0, 'y_prime0': yp0}
                        cc_resultado = self.solver.aplicar_condiciones_iniciales(
                            resultado.get('solucion_obj', resultado['solucion']),
                            condiciones,
                            orden=2
                        )
                        if cc_resultado['exito']:
                            resultado['solucion_particular'] = cc_resultado['solucion_particular']
                            resultado['pasos'].append(f"CI: y(0) = {y0}, y'(0) = {yp0}")
                            consts = cc_resultado.get('constantes', {})
                            if consts:
                                try:
                                    if 'pasos_detallados' not in resultado:
                                        resultado['pasos_detallados'] = []
                                    for k, v in consts.items():
                                        resultado['pasos_detallados'].append(f"Constante calculada: {k} = {v}")
                                except Exception:
                                    pass
                    except Exception as e:
                        pass
            
            if resultado:
                # reset visual cues
                try:
                    self.campo_ecuacion.bgcolor = self.config.COLORES['fondo']
                    self.campo_ecuacion.update()
                except:
                    pass
                # pasar la ecuación original para el formateador didáctico
                if self.tipo_edo_seleccionado == 'primer_orden':
                    ecuacion_input = ecuacion
                else:
                    # construir string desde coeficientes
                    ecuacion_input = f"{a}*y'' + {b}*y' + {c}*y = {f}"
                self._mostrar_solucion(resultado, ecuacion_input)
        
        except Exception as e:
            self._mostrar_error(f"Error inesperado: {str(e)}")

    def _actualizar_estado_boton(self):
        """Habilita o deshabilita el botón 'RESOLVER' según la validación actual."""
        try:
            if self.tipo_edo_seleccionado == 'primer_orden':
                ecuacion = (self.campo_ecuacion.value or '').strip()
                valido, _ = self.validador.validar_ecuacion_primo_orden(ecuacion) if ecuacion else (False, '')
                self.boton_resolver.disabled = not bool(valido)
            else:
                ecuacion_2o = (self.campo_ecuacion_2o.value or '').strip()
                # Validar formato básico: debe tener '=' y contener y''
                valido = bool(ecuacion_2o and "=" in ecuacion_2o and "y''" in ecuacion_2o)
                self.boton_resolver.disabled = not valido
            try:
                self.boton_resolver.update()
            except:
                pass
        except Exception:
            pass
    
    def _mostrar_dialogo_solucion(self, texto_formateado: str):
        dlg = ft.AlertDialog(
            title=ft.Text("Solución Detallada"),
            content=ft.Text(texto_formateado, selectable=True, font_family="monospace", size=11),
            actions=[ft.TextButton("Cerrar", on_click=lambda e: self.page.dialog.open.__set__(self.page.dialog, False))],
            open=True,
            modal=True,
            shape=ft.RoundedRectangleBorder(radius=10),
            bgcolor="#F5F5F5"
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def _latex_to_image(self, latex_str: str, fontsize: int = 22, dpi: int = 200) -> ft.Image:
        """
        Convierte una cadena LaTeX en una imagen PNG y la retorna como control Flet Image.
        """
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.patch.set_facecolor('white')
        plt.axis('off')
        plt.text(0.5, 0.5, f'${latex_str}$', fontsize=fontsize, ha='center', va='center')
        buf = io.BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight', pad_inches=0.3, dpi=dpi)
        plt.close(fig)
        buf.seek(0)
        img = Image.open(buf)
        return ft.Image(src_base64=self._pil_image_to_base64(img), fit=ft.ImageFit.CONTAIN, width=400)

    def _pil_image_to_base64(self, img: Image.Image) -> str:
        import base64
        buf = io.BytesIO()
        img.save(buf, format='PNG')
        base64_str = base64.b64encode(buf.getvalue()).decode('utf-8')
        return base64_str  # Solo la cadena base64, sin prefijo

    def _mostrar_solucion(self, resultado: Dict[str, Any], ecuacion_input: str = ""):
        """
        Muestra la solución en el área de solución como imagen tipo libro matemático.
        
        Args:
            resultado: Dict con el resultado
        """
        bloques = []
        # Solución general
        if 'solucion' in resultado:
            solucion_latex = latex(resultado['solucion'])
            bloques.append(ft.Container(
                content=ft.Column([
                    ft.Text("Solución general:", weight=ft.FontWeight.BOLD, color="#0D47A1", size=18, text_align=ft.TextAlign.CENTER),
                    self._latex_to_image(solucion_latex, fontsize=24, dpi=200),
                ], alignment=ft.MainAxisAlignment.CENTER),
                bgcolor="#FFFFFF",
                border_radius=16,
                padding=20,
                margin=12,
                alignment=ft.alignment.center,
            ))
        # Solución particular
        if 'solucion_particular' in resultado:
            solucion_particular_latex = latex(resultado['solucion_particular'])
            bloques.append(ft.Container(
                content=ft.Column([
                    ft.Text("Solución particular:", weight=ft.FontWeight.BOLD, color="#1B5E20", size=18, text_align=ft.TextAlign.CENTER),
                    self._latex_to_image(solucion_particular_latex, fontsize=24, dpi=200),
                ], alignment=ft.MainAxisAlignment.CENTER),
                bgcolor="#FFFFFF",
                border_radius=16,
                padding=20,
                margin=12,
                alignment=ft.alignment.center,
            ))
        # Pasos detallados
        texto_formateado = self.formateador.formatear_solucion(resultado)
        bloques.append(ft.Container(
            content=ft.Text(texto_formateado, font_family="monospace", selectable=True, size=13, color="#616161"),
            bgcolor="#FAFAFA",
            border_radius=10,
            padding=12,
            margin=10,
        ))
        self.area_solucion.content = ft.Column(bloques, expand=True)
        self.area_solucion.height = None  # Ajustar automáticamente al contenido
        self.area_solucion.update()
        self._mostrar_dialogo_solucion(texto_formateado)
    
    def _mostrar_error(self, error: str):
        """
        Muestra un mensaje de error.
        
        Args:
            error: Mensaje de error
        """
        texto_error = self.formateador.formatear_error(error)
        
        self.area_solucion.content = ft.Text(
            texto_error,
            color=self.config.COLORES['error'],
            size=11,
        )
        self.area_solucion.bgcolor = "#FFEBEE"
        self.area_solucion.update()
    
    def _limpiar(self):
        """Limpia los campos de entrada."""
        if self.tipo_edo_seleccionado == "primer_orden":
            self.campo_ecuacion.value = ""
            self.campo_y0.value = "1"
            self.toggle_cc.value = False
            self.campo_ecuacion.update()
            self.campo_y0.update()
            self.toggle_cc.update()
        else:
            self.campo_ecuacion_2o.value = ""
            self.campo_y0_2o.value = "1"
            self.toggle_cc_2o.value = False
            self.campo_ecuacion_2o.update()
            self.campo_y0_2o.update()
            self.toggle_cc_2o.update()
        
        # Limpiar solución
        self.area_solucion.content = ft.Text(
            "La solución aparecerá aquí",
            color=self.config.COLORES['texto'],
            size=12
        )
        self.area_solucion.bgcolor = self.config.COLORES['fondo']
        self.area_solucion.update()
    
    def correr(self, page: ft.Page):
        """
        Ejecuta la aplicación.
        
        Args:
            page: Página de Flet
        """
        page.title = "Differential Equations Solver"
        page.theme_mode = ft.ThemeMode.LIGHT
        page.window_width = self.config.UI['ancho_pantalla']
        page.window_height = self.config.UI['alto_pantalla']
        
        page.theme = ft.Theme(
            color_scheme=ft.ColorScheme(
                primary=self.config.COLORES['primario'],
                secondary=self.config.COLORES['secundario'],
                error=self.config.COLORES['error'],
            )
        )
        
        page.add(self.crear_contenido_principal())
        self.page = page
