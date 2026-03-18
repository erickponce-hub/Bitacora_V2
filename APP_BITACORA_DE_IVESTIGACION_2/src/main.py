import flet as ft


def texto_valido(valor):
    return bool(valor and valor.strip())


def main(page: ft.Page):
    page.title = "Bitacora Digital de Investigacion V2"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 16
    page.scroll = ft.ScrollMode.AUTO
    page.window_width = 430
    page.window_height = 850
    page.bgcolor = ft.Colors.BLUE_GREY_50

    registros = []
    vista_actual = 0

    equipo = ft.TextField(
        label="Nombre del equipo",
        hint_text="Ej. Guardianes del Cerro",
        prefix_icon=ft.Icons.GROUP,
        border_radius=14,
    )
    responsable = ft.TextField(
        label="Responsable del registro",
        hint_text="Escribe tu nombre",
        prefix_icon=ft.Icons.PERSON,
        border_radius=14,
    )
    variable = ft.Dropdown(
        label="Variable investigada",
        leading_icon=ft.Icons.SCIENCE,
        border_radius=14,
        options=[
            ft.dropdown.Option("Temperatura"),
            ft.dropdown.Option("Humedad"),
            ft.dropdown.Option("Flora"),
            ft.dropdown.Option("Fauna"),
            ft.dropdown.Option("Calidad del agua"),
            ft.dropdown.Option("Condiciones del suelo"),
        ],
    )
    lugar = ft.TextField(
        label="Lugar o zona observada",
        hint_text="Ej. Sendero norte / Zona del rio / Area rocosa",
        prefix_icon=ft.Icons.PLACE,
        border_radius=14,
    )
    prioridad = ft.Dropdown(
        label="Nivel de prioridad",
        leading_icon=ft.Icons.PRIORITY_HIGH,
        border_radius=14,
        options=[
            ft.dropdown.Option("Baja"),
            ft.dropdown.Option("Media"),
            ft.dropdown.Option("Alta"),
            ft.dropdown.Option("Urgente"),
        ],
    )
    hallazgo = ft.TextField(
        label="Hallazgo principal",
        hint_text="Describe brevemente que encontraste",
        prefix_icon=ft.Icons.TRAVEL_EXPLORE,
        border_radius=14,
    )
    observaciones = ft.TextField(
        label="Observaciones de campo",
        hint_text="Escribe detalles importantes del registro...",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_radius=14,
    )
    salida = ft.Container(
        content=ft.Text("Aqui aparecera el resultado de la operacion.", size=14),
        padding=15,
        border_radius=16,
        bgcolor=ft.Colors.BLUE_50,
    )

    historial_lista = ft.Column(spacing=10)
    contador_registros = ft.Text(size=16, weight=ft.FontWeight.BOLD)
    resumen_general = ft.Column(spacing=10)

    def mostrar_mensaje(texto, color):
        salida.content = ft.Text(texto, size=14, weight=ft.FontWeight.W_500)
        salida.bgcolor = color

    def limpiar_campos(_=None):
        equipo.value = ""
        responsable.value = ""
        variable.value = None
        lugar.value = ""
        prioridad.value = None
        hallazgo.value = ""
        observaciones.value = ""

    def crear_tarjeta_registro(registro, indice):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(
                                f"Registro #{indice + 1}",
                                size=16,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.Container(expand=True),
                            ft.Text(
                                registro["prioridad"],
                                color=ft.Colors.WHITE,
                                bgcolor=ft.Colors.BLUE_GREY_700,
                            ),
                        ]
                    ),
                    ft.Text(f"Equipo: {registro['equipo']}"),
                    ft.Text(f"Responsable: {registro['responsable']}"),
                    ft.Text(f"Variable: {registro['variable']}"),
                    ft.Text(f"Lugar: {registro['lugar']}"),
                    ft.Text(f"Hallazgo: {registro['hallazgo']}"),
                    ft.Text(f"Observaciones: {registro['observaciones']}"),
                    ft.Text(
                        f"Nivel de alerta: {registro['prioridad']}",
                        italic=True,
                        color=ft.Colors.BLUE_GREY_700,
                    ),
                    ft.Row(
                        controls=[
                            ft.TextButton(
                                "Eliminar",
                                icon=ft.Icons.DELETE_OUTLINE,
                                on_click=lambda e, idx=indice: eliminar_registro(idx),
                            )
                        ],
                        alignment=ft.MainAxisAlignment.END,
                    ),
                ],
                spacing=6,
            ),
            padding=14,
            border_radius=18,
            bgcolor=ft.Colors.WHITE,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=10,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 3),
            ),
        )

    def actualizar_historial():
        contador_registros.value = f"Total de registros: {len(registros)}"
        historial_lista.controls.clear()

        if not registros:
            historial_lista.controls.append(
                ft.Container(
                    content=ft.Text(
                        "Aun no hay registros guardados. Usa la pantalla Captura para agregar el primero.",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=20,
                    border_radius=18,
                    bgcolor=ft.Colors.WHITE,
                )
            )
            return

        for i, registro in enumerate(registros):
            historial_lista.controls.append(crear_tarjeta_registro(registro, i))

    def actualizar_resumen():
        total = len(registros)
        resumen_general.controls.clear()

        if total == 0:
            resumen_general.controls.append(
                ft.Container(
                    content=ft.Text(
                        "No hay datos para generar estadisticas todavia.",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=20,
                    border_radius=18,
                    bgcolor=ft.Colors.WHITE,
                )
            )
            return

        prioridades = {"Baja": 0, "Media": 0, "Alta": 0, "Urgente": 0}
        variables = {}

        for registro in registros:
            prioridades[registro["prioridad"]] += 1
            variables[registro["variable"]] = variables.get(registro["variable"], 0) + 1

        variable_top = max(variables, key=variables.get)

        resumen_general.controls.extend(
            [
                ft.ResponsiveRow(
                    controls=[
                        ft.Container(
                            col={"sm": 6, "md": 4},
                            content=ft.Column(
                                [
                                    ft.Text("Total", size=14, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text(str(total), size=28, weight=ft.FontWeight.BOLD),
                                ]
                            ),
                            padding=18,
                            border_radius=18,
                            bgcolor=ft.Colors.WHITE,
                        ),
                        ft.Container(
                            col={"sm": 6, "md": 4},
                            content=ft.Column(
                                [
                                    ft.Text("Variable mas observada", size=14, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text(variable_top, size=20, weight=ft.FontWeight.BOLD),
                                ]
                            ),
                            padding=18,
                            border_radius=18,
                            bgcolor=ft.Colors.WHITE,
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=ft.Column(
                                [
                                    ft.Text("Urgentes", size=14, color=ft.Colors.BLUE_GREY_700),
                                    ft.Text(str(prioridades["Urgente"]), size=28, weight=ft.FontWeight.BOLD),
                                ]
                            ),
                            padding=18,
                            border_radius=18,
                            bgcolor=ft.Colors.WHITE,
                        ),
                    ]
                )
            ]
        )

        for nombre, cantidad in prioridades.items():
            resumen_general.controls.append(
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(nombre, expand=True),
                            ft.Text(str(cantidad), weight=ft.FontWeight.BOLD),
                        ]
                    ),
                    padding=14,
                    border_radius=14,
                    bgcolor=ft.Colors.WHITE,
                )
            )

    def refrescar_vistas():
        actualizar_historial()
        actualizar_resumen()
        contenido.content = vistas[vista_actual]
        page.update()

    def guardar_registro(e):
        if (
            not texto_valido(equipo.value)
            or not texto_valido(responsable.value)
            or not variable.value
            or not texto_valido(lugar.value)
            or not prioridad.value
            or not texto_valido(hallazgo.value)
            or not texto_valido(observaciones.value)
        ):
            mostrar_mensaje("Completa todos los campos antes de guardar.", ft.Colors.RED_100)
            page.update()
            return

        registros.append(
            {
                "equipo": equipo.value.strip(),
                "responsable": responsable.value.strip(),
                "variable": variable.value,
                "lugar": lugar.value.strip(),
                "prioridad": prioridad.value,
                "hallazgo": hallazgo.value.strip(),
                "observaciones": observaciones.value.strip(),
            }
        )

        mostrar_mensaje("Registro guardado correctamente.", ft.Colors.GREEN_100)
        limpiar_campos()
        refrescar_vistas()

    def eliminar_registro(indice):
        if 0 <= indice < len(registros):
            registros.pop(indice)
            mostrar_mensaje("Registro eliminado del historial.", ft.Colors.AMBER_100)
            refrescar_vistas()

    def limpiar_formulario(e):
        limpiar_campos()
        mostrar_mensaje("Formulario limpio. Listo para un nuevo registro.", ft.Colors.AMBER_100)
        page.update()

    def ir_a_vista(indice):
        nonlocal vista_actual
        vista_actual = indice
        barra_navegacion.selected_index = indice
        refrescar_vistas()

    vista_inicio = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Bitacora Digital de Investigacion",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Segunda version con nuevas pantallas para capturar, revisar y resumir hallazgos.",
                    size=15,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text("Funciones nuevas", size=18, weight=ft.FontWeight.BOLD),
                            ft.Text("• Navegacion por secciones"),
                            ft.Text("• Historial de registros guardados"),
                            ft.Text("• Resumen estadistico por prioridad y variable"),
                            ft.Text("• Eliminacion individual de registros"),
                        ],
                        spacing=8,
                    ),
                    padding=18,
                    border_radius=20,
                    bgcolor=ft.Colors.WHITE,
                ),
                ft.ElevatedButton(
                    "Ir a captura",
                    icon=ft.Icons.ARROW_FORWARD,
                    on_click=lambda e: ir_a_vista(1),
                ),
            ],
            spacing=18,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=8,
    )

    vista_captura = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Captura de registro", size=24, weight=ft.FontWeight.BOLD),
                equipo,
                responsable,
                variable,
                lugar,
                prioridad,
                hallazgo,
                observaciones,
                ft.Row(
                    controls=[
                        ft.ElevatedButton("Guardar", icon=ft.Icons.SAVE, on_click=guardar_registro),
                        ft.OutlinedButton("Limpiar", icon=ft.Icons.CLEANING_SERVICES, on_click=limpiar_formulario),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                salida,
            ],
            spacing=14,
        ),
        padding=8,
    )

    vista_historial = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Historial de registros", size=24, weight=ft.FontWeight.BOLD),
                contador_registros,
                historial_lista,
            ],
            spacing=14,
        ),
        padding=8,
    )

    vista_resumen = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Resumen general", size=24, weight=ft.FontWeight.BOLD),
                resumen_general,
            ],
            spacing=14,
        ),
        padding=8,
    )

    vistas = [vista_inicio, vista_captura, vista_historial, vista_resumen]

    contenido = ft.Container(
        content=vistas[vista_actual],
        padding=18,
        border_radius=24,
        bgcolor=ft.Colors.BLUE_100,
        expand=True,
    )

    barra_navegacion = ft.NavigationBar(
        selected_index=0,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED, selected_icon=ft.Icons.HOME, label="Inicio"),
            ft.NavigationBarDestination(icon=ft.Icons.EDIT_NOTE_OUTLINED, selected_icon=ft.Icons.EDIT_NOTE, label="Captura"),
            ft.NavigationBarDestination(icon=ft.Icons.LIST_ALT_OUTLINED, selected_icon=ft.Icons.LIST_ALT, label="Historial"),
            ft.NavigationBarDestination(icon=ft.Icons.INSERT_CHART_OUTLINED, selected_icon=ft.Icons.INSERT_CHART, label="Resumen"),
        ],
        on_change=lambda e: ir_a_vista(e.control.selected_index),
    )

    refrescar_vistas()
    page.add(contenido)
    page.navigation_bar = barra_navegacion
    page.update()


ft.run(main)