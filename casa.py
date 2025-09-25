# # # 
# # import flet as ft
# # import datetime


# # def main(page: ft.Page):
# #     # ---------- Configurações da Janela ----------
# #     page.title = "Fábrica do Programador"
# #     page.theme_mode = "dark"
# #     page.window.width = 360
# #     page.window.height = 640
# #     page.window.min_width = 360
# #     page.window.max_width = 360
# #     page.window.min_height = 640
# #     page.window.max_height = 640
# #     page.window.center()

# #     # ---------- Container dinâmico ----------
# #     content = ft.Container(expand=True)

# #     # ---------- Páginas ----------
# #     def home_page():
# #         return ft.Column(
# #             [
# #                 ft.Text("🏠 Bem-vindo ao Menu App!", size=24, weight="bold"),
# #                 ft.Text("Use o menu lateral para navegar.", size=16),
# #             ],
# #             alignment=ft.MainAxisAlignment.CENTER,
# #             horizontal_alignment=ft.CrossAxisAlignment.CENTER,
# #         )

# #     def aulas_page():
# #         return ft.Column(
# #             [
# #                 ft.Text("📚 Módulos de Aulas", size=22, weight="bold"),
# #                 ft.Divider(),
# #                 ft.Card(
# #                     content=ft.ListTile(
# #                         leading=ft.Icon(ft.Icons.BOOK),
# #                         title=ft.Text("Módulo 1: Introdução ao Python"),
# #                         subtitle=ft.Text("Aprenda os conceitos básicos."),
# #                         on_click=lambda e: change_page("MOD1"),
# #                     )
# #                 ),
# #                 ft.Card(
# #                     content=ft.ListTile(
# #                         leading=ft.Icon(ft.Icons.CODE),
# #                         title=ft.Text("Módulo 2: Estruturas de Controle"),
# #                         subtitle=ft.Text("If, While, For e lógica de programação."),
# #                         on_click=lambda e: change_page("MOD2"),
# #                     )
# #                 ),
# #                 ft.Card(
# #                     content=ft.ListTile(
# #                         leading=ft.Icon(ft.Icons.COMPUTER),
# #                         title=ft.Text("Módulo 3: Projetos Práticos"),
# #                         subtitle=ft.Text("Desenvolvendo pequenos programas."),
# #                         on_click=lambda e: change_page("MOD3"),
# #                     )
# #                 ),
# #                 ft.ElevatedButton("⬅ Voltar", on_click=lambda e: change_page("INICIO")),
# #             ],
# #             scroll=ft.ScrollMode.AUTO,
# #         )

# #     def modulo_page(num, titulo, descricao):
# #         return ft.Column(
# #             [
# #                 ft.Text(f"📖 {titulo}", size=22, weight="bold"),
# #                 ft.Divider(),
# #                 ft.Text(descricao, size=16),
# #                 ft.Text("Conteúdo em construção...", size=14, italic=True, color="gray"),
# #                 ft.ElevatedButton("⬅ Voltar", on_click=lambda e: change_page("AULAS")),
# #             ],
# #             alignment=ft.MainAxisAlignment.START,
# #             horizontal_alignment=ft.CrossAxisAlignment.CENTER,
# #         )

# #     # ---------- Função de navegação ----------
# #     def change_page(route: str):
# #         if route == "INICIO":
# #             content.content = home_page()
# #         elif route == "AULAS":
# #             content.content = aulas_page()
# #         elif route == "MOD1":
# #             content.content = modulo_page(1, "Módulo 1: Introdução ao Python",
# #                                           "Aqui você aprenderá sobre variáveis, tipos de dados e sintaxe básica.")
# #         elif route == "MOD2":
# #             content.content = modulo_page(2, "Módulo 2: Estruturas de Controle",
# #                                           "Vamos explorar if/else, loops e a lógica de programação.")
# #         elif route == "MOD3":
# #             content.content = modulo_page(3, "Módulo 3: Projetos Práticos",
# #                                           "Hora de colocar a mão na massa e criar programas úteis.")
# #         else:
# #             content.content = ft.Text(f"{route} em construção...", size=20)

# #         page.update()

# #     # ---------- Drawer (menu lateral) ----------
# #     drawer = ft.NavigationDrawer(
# #         controls=[
# #             ft.Container(height=12),
# #             ft.NavigationDrawerDestination(label="INICIO", icon=ft.Icons.HOME_ROUNDED),
# #             ft.Divider(thickness=2),
# #             ft.NavigationDrawerDestination(label="AULAS", icon=ft.Icons.SCHOOL_OUTLINED),
# #             ft.Divider(thickness=2),
# #             ft.NavigationDrawerDestination(label="NOTIFICAÇÕES", icon=ft.Icons.NOTIFICATIONS_ACTIVE),
# #             ft.NavigationDrawerDestination(label="DESEMPENHO", icon=ft.Icons.BAR_CHART),
# #             ft.NavigationDrawerDestination(label="AMIGOS", icon=ft.Icons.PEOPLE),
# #             ft.NavigationDrawerDestination(label="SUPORTE", icon=ft.Icons.LIVE_HELP_ROUNDED),
# #             ft.NavigationDrawerDestination(label="CONFIGURAÇÕES", icon=ft.Icons.SETTINGS),
# #             ft.NavigationDrawerDestination(label="SAIR", icon=ft.Icons.EXIT_TO_APP),
# #         ],
# #         on_change=lambda e: [
# #             change_page(e.control.controls[e.control.selected_index].label),
# #             page.close(drawer),
# #         ],
# #     )

# #     # ---------- AppBar ----------
# #     page.appbar = ft.AppBar(
# #         leading=ft.IconButton(icon=ft.Icons.MENU, on_click=lambda e: page.open(drawer)),
# #         title=ft.Text("MENU APP", size=22, weight="bold"),
# #         center_title=True,
# #         bgcolor=ft.Colors.BLACK,
# #     )

# #     # ---------- Layout principal ----------
# #     page.add(content)
# #     change_page("INICIO")  # Começar na Home


# #ft.app(target=main)

# import flet as ft
# import datetime


# def main(page: ft.Page):
#     # ---------- Configurações da Janela ----------
#     page.title = "Fábrica do Programador"
#     page.theme_mode = ft.ThemeMode.DARK
#     page.window.width = 400
#     page.window.height = 700
#     page.window.min_width = 360
#     page.window.max_width = 500
#     page.window.min_height = 600
#     page.window.max_height = 800
#     page.window.center()
#     page.padding = 0

#     # ---------- Cores e Tema ----------
#     primary_color = ft.Colors.CYAN_400
#     secondary_color = ft.Colors.PURPLE_400
#     background_color = ft.Colors.GREY_900
#     card_color = ft.Colors.GREY_800

#     # ---------- Container dinâmico ----------
#     content = ft.Container(expand=True, padding=20)

#     # ---------- Componentes Reutilizáveis ----------
#     def create_card(title, subtitle, icon, route=None):
#         return ft.Card(
#             elevation=5,
#             color=card_color,
#             content=ft.Container(
#                 content=ft.ListTile(
#                     leading=ft.Icon(icon, color=primary_color, size=28),
#                     title=ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
#                     subtitle=ft.Text(subtitle, size=12, color=ft.Colors.GREY_400),
#                     trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
#                 ),
#                 padding=10,
#                 on_click=lambda e: change_page(route) if route else None,
#                 border_radius=10,
#             ),
#             margin=ft.margin.only(bottom=10),
#         )

#     def create_section_header(title):
#         return ft.Container(
#             content=ft.Row(
#                 [
#                     ft.Text(title, size=18, weight=ft.FontWeight.BOLD, 
#                            color=primary_color),
#                 ],
#                 alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#             ),
#             margin=ft.margin.only(top=20, bottom=10),
#         )

#     # ---------- Páginas ----------
#     def home_page():
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Column(
#                         [
#                             ft.Icon(ft.Icons.CODE, size=60, color=primary_color),
#                             ft.Text("Fábrica do Programador", 
#                                    size=24, weight=ft.FontWeight.BOLD,
#                                    text_align=ft.TextAlign.CENTER),
#                             ft.Text("Desenvolvendo habilidades, construindo o futuro", 
#                                    size=14, color=ft.Colors.GREY_400,
#                                    text_align=ft.TextAlign.CENTER),
#                         ],
#                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                         spacing=10,
#                     ),
#                     padding=20,
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 create_section_header("Módulos de Aprendizado"),
#                 create_card("Módulo 1: Introdução ao Python", 
#                            "Fundamentos da linguagem Python", ft.Icons.PLAY_ARROW, "MOD1"),
#                 create_card("Módulo 2: Estruturas de Controle", 
#                            "Condicionais e loops", ft.Icons.CODE, "MOD2"),
#                 create_card("Módulo 3: Projetos Práticos", 
#                            "Aplicação dos conceitos", ft.Icons.BUILD, "MOD3"),
                
#                 create_section_header("Estatísticas Rápidas"),
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Row(
#                             [
#                                 ft.Column(
#                                     [
#                                         ft.Text("85%", size=24, weight=ft.FontWeight.BOLD,
#                                                color=primary_color),
#                                         ft.Text("Progresso", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                                 ft.VerticalDivider(width=20),
#                                 ft.Column(
#                                     [
#                                         ft.Text("12", size=24, weight=ft.FontWeight.BOLD,
#                                                color=secondary_color),
#                                         ft.Text("Concluídos", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                                 ft.VerticalDivider(width=20),
#                                 ft.Column(
#                                     [
#                                         ft.Text("3", size=24, weight=ft.FontWeight.BOLD,
#                                                color=ft.Colors.ORANGE_400),
#                                         ft.Text("Pendentes", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                             ],
#                             alignment=ft.MainAxisAlignment.SPACE_EVENLY,
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=20),
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     def desempenho_page():
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Text("Desempenho", size=24, weight=ft.FontWeight.BOLD),
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Progresso Geral", size=18, weight=ft.FontWeight.BOLD),
#                                 ft.Container(
#                                     content=ft.ProgressBar(
#                                         value=0.85,
#                                         color=primary_color,
#                                         bgcolor=ft.Colors.GREY_700,
#                                     ),
#                                     height=10,
#                                     border_radius=5,
#                                     margin=ft.margin.only(top=10, bottom=5),
#                                 ),
#                                 ft.Text("85% completo", size=12, color=ft.Colors.GREY_400),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=15),
#                 ),
                
#                 create_section_header("Módulos Concluídos"),
#                 create_card("Módulo 1: Introdução", "100% concluído", ft.Icons.CHECK_CIRCLE),
#                 create_card("Módulo 2: Estruturas", "90% concluído", ft.Icons.CHECK_CIRCLE),
#                 create_card("Módulo 3: Projetos", "65% concluído", ft.Icons.PENDING),
                
#                 ft.ElevatedButton(
#                     "Ver Relatório Detalhado",
#                     icon=ft.Icons.ANALYTICS,
#                     style=ft.ButtonStyle(
#                         color=ft.Colors.WHITE,
#                         bgcolor=primary_color,
#                     ),
#                     on_click=lambda e: change_page("RELATORIO"),
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     def modulo_page(num, titulo, descricao):
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Column(
#                         [
#                             ft.Text(f"Módulo {num}", size=16, color=primary_color),
#                             ft.Text(titulo, size=22, weight=ft.FontWeight.BOLD),
#                         ]
#                     ),
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Descrição", size=18, weight=ft.FontWeight.BOLD,
#                                        color=primary_color),
#                                 ft.Text(descricao, size=14, color=ft.Colors.GREY_300),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Progresso do Módulo", size=16, weight=ft.FontWeight.BOLD),
#                                 ft.Row(
#                                     [
#                                         ft.Text(f"{85 if num == 1 else 90 if num == 2 else 65}%", 
#                                                size=14, color=primary_color),
#                                         ft.Text("concluído", size=14, color=ft.Colors.GREY_400),
#                                     ]
#                                 ),
#                                 ft.Container(
#                                     content=ft.ProgressBar(
#                                         value=0.85 if num == 1 else 0.9 if num == 2 else 0.65,
#                                         color=primary_color,
#                                         bgcolor=ft.Colors.GREY_700,
#                                     ),
#                                     height=8,
#                                     border_radius=4,
#                                     margin=ft.margin.only(top=10),
#                                 ),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                 ),
                
#                 ft.Container(height=20),
                
#                 ft.ElevatedButton(
#                     "⬅ Voltar para Desempenho",
#                     icon=ft.Icons.ARROW_BACK,
#                     on_click=lambda e: change_page("DESEMPENHO"),
#                     style=ft.ButtonStyle(
#                         color=ft.Colors.WHITE,
#                         bgcolor=ft.Colors.GREY_700,
#                     ),
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     # ---------- Função de navegação ----------
#     def change_page(route: str):
#         page.views.clear()
        
#         if route == "INICIO":
#             content = home_page()
#         elif route == "DESEMPENHO":
#             content = desempenho_page()
#         elif route == "MOD1":
#             content = modulo_page(1, "Introdução ao Python", 
#                                 "Aprenda os fundamentos da programação Python: variáveis, tipos de dados, operadores e sintaxe básica. Ideal para iniciantes.")
#         elif route == "MOD2":
#             content = modulo_page(2, "Estruturas de Controle", 
#                                 "Domine condicionais (if/else), loops (while/for) e lógica de programação para criar algoritmos eficientes.")
#         elif route == "MOD3":
#             content = modulo_page(3, "Projetos Práticos", 
#                                 "Desenvolva projetos reais aplicando os conceitos aprendidos. Crie programas úteis e construa seu portfólio.")
#         else:
#             content = ft.Column(
#                 [
#                     ft.Icon(ft.Icons.CONSTRUCTION, size=60, color=ft.Colors.ORANGE_400),
#                     ft.Text("Em Desenvolvimento", size=20, weight=ft.FontWeight.BOLD),
#                     ft.Text(f"A página {route} está em construção...", 
#                            size=14, color=ft.Colors.GREY_400),
#                     ft.ElevatedButton(
#                         "Voltar ao Início",
#                         on_click=lambda e: change_page("INICIO"),
#                         style=ft.ButtonStyle(bgcolor=primary_color),
#                     ),
#                 ],
#                 alignment=ft.MainAxisAlignment.CENTER,
#                 horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                 height=400,
#             )
        
#         page.views.append(ft.View(route, [content]))
#         page.update()

#     # ---------- Drawer (menu lateral) ----------
#     drawer = ft.NavigationDrawer(
#         bgcolor=card_color,
#         indicator_color=primary_color,
#         controls=[
#             ft.Container(
#                 content=ft.Column(
#                     [
#                         ft.Icon(ft.Icons.CODE, size=40, color=primary_color),
#                         ft.Text("Fábrica do Programador", 
#                                size=16, weight=ft.FontWeight.BOLD),
#                         ft.Text("v1.0.0", size=10, color=ft.Colors.GREY_500),
#                     ],
#                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                     spacing=5,
#                 ),
#                 padding=20,
#                 margin=ft.margin.only(bottom=10),
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="INICIO", 
#                 icon=ft.Icons.HOME_ROUNDED,
#                 selected_icon=ft.Icons.HOME
#             ),
#             ft.NavigationDrawerDestination(
#                 label="DESEMPENHO", 
#                 icon=ft.Icons.BAR_CHART_OUTLINED,
#                 selected_icon=ft.Icons.BAR_CHART
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="NOTIFICAÇÕES", 
#                 icon=ft.Icons.NOTIFICATIONS_OUTLINED,
#                 selected_icon=ft.Icons.NOTIFICATIONS_ACTIVE
#             ),
#             ft.NavigationDrawerDestination(
#                 label="AMIGOS", 
#                 icon=ft.Icons.PEOPLE_OUTLINE,
#                 selected_icon=ft.Icons.PEOPLE
#             ),
#             ft.NavigationDrawerDestination(
#                 label="SUPORTE", 
#                 icon=ft.Icons.LIVE_HELP_OUTLINED,
#                 selected_icon=ft.Icons.LIVE_HELP
#             ),
#             ft.NavigationDrawerDestination(
#                 label="CONFIGURAÇÕES", 
#                 icon=ft.Icons.SETTINGS_OUTLINED,
#                 selected_icon=ft.Icons.SETTINGS
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="SAIR", 
#                 icon=ft.Icons.EXIT_TO_APP_OUTLINED,
#                 selected_icon=ft.Icons.LOGOUT
#             ),
#         ],
#         on_change=lambda e: [
#             change_page(e.control.controls[e.control.selected_index].label),
#             page.close(drawer),
#         ],
#     )

#     # ---------- AppBar ----------
#     page.appbar = ft.AppBar(
#         leading=ft.IconButton(
#             icon=ft.Icons.MENU, 
#             icon_color=primary_color,
#             on_click=lambda e: page.open(drawer)
#         ),
#         leading_width=40,
#         title=ft.Text("Fábrica do Programador", size=18, weight=ft.FontWeight.BOLD),
#         center_title=True,
#         bgcolor=background_color,
#         toolbar_height=60,
#     )

#     # ---------- Inicialização ----------
#     change_page("INICIO")


# ft.app(target=main)

import flet as ft
import datetime


def main(page: ft.Page):
    # ---------- Configurações da Janela ----------
    page.title = "Fábrica do Programador"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700
    page.window.min_width = 360
    page.window.max_width = 500
    page.window.min_height = 600
    page.window.max_height = 800
    page.window.center()
    page.padding = 0

    # ---------- Cores e Tema ----------
    primary_color = ft.Colors.CYAN_400
    secondary_color = ft.Colors.PURPLE_400
    background_color = ft.Colors.GREY_900
    card_color = ft.Colors.GREY_800

    # ---------- Componentes ----------
    def create_card(title, subtitle, icon, route=None):
        return ft.Card(
            elevation=5,
            color=card_color,
            content=ft.Container(
                content=ft.ListTile(
                    leading=ft.Icon(icon, color=primary_color, size=28),
                    title=ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
                    subtitle=ft.Text(subtitle, size=12, color=ft.Colors.GREY_400),
                    trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
                ),
                padding=10,
                on_click=lambda e: change_page(route) if route else None,
                border_radius=10,
            ),
            margin=ft.margin.only(bottom=10),
        )

    def create_section_header(title):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Text(title, size=18, weight=ft.FontWeight.BOLD,
                            color=primary_color),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            margin=ft.margin.only(top=20, bottom=10),
        )

    # ---------- Páginas ----------
    def home_page():
        return ft.Column(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.CODE, size=60, color=primary_color),
                            ft.Text("Fábrica do Programador",
                                    size=24, weight=ft.FontWeight.BOLD,
                                    text_align=ft.TextAlign.CENTER),
                            ft.Text("Desenvolvendo habilidades, construindo o futuro",
                                    size=14, color=ft.Colors.GREY_400,
                                    text_align=ft.TextAlign.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                    ),
                    padding=20,
                    margin=ft.margin.only(bottom=20),
                ),

                create_section_header("Módulos de Aprendizado"),
                create_card("Módulo 1: Introdução ao Python",
                            "Fundamentos da linguagem Python", ft.Icons.PLAY_ARROW, "MOD1"),
                create_card("Módulo 2: Estruturas de Controle",
                            "Condicionais e loops", ft.Icons.CODE, "MOD2"),
                create_card("Módulo 3: Projetos Práticos",
                            "Aplicação dos conceitos", ft.Icons.BUILD, "MOD3"),
            ],
            scroll=ft.ScrollMode.AUTO,
        )

    def desempenho_page():
        return ft.Column(
            [
                ft.Text("📊 Seu Desempenho", size=22, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("Progresso geral e módulos concluídos.", size=14, color=ft.Colors.GREY_400),
                ft.Container(height=20),
                ft.ElevatedButton("⬅ Voltar", on_click=lambda e: change_page("INICIO")),
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def modulo_page(num, titulo, descricao):
        return ft.Column(
            [
                ft.Text(f"📖 {titulo}", size=22, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text(descricao, size=16),
                ft.Text("Conteúdo em construção...", size=14, italic=True, color="gray"),
                ft.ElevatedButton("⬅ Voltar", on_click=lambda e: change_page("INICIO")),
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def simples_page(titulo):
        return ft.Column(
            [
                ft.Icon(ft.Icons.CONSTRUCTION, size=60, color=ft.Colors.ORANGE_400),
                ft.Text(titulo, size=22, weight=ft.FontWeight.BOLD),
                ft.Text(f"A seção {titulo} está em construção...",
                        size=14, color=ft.Colors.GREY_400),
                ft.ElevatedButton("⬅ Voltar", on_click=lambda e: change_page("INICIO")),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    # ---------- Navegação ----------
    def change_page(route: str):
        page.views.clear()

        if route == "INICIO":
            content = home_page()
        elif route == "DESEMPENHO":
            content = desempenho_page()
        elif route == "MOD1":
            content = modulo_page(1, "Introdução ao Python",
                                  "Aprenda os fundamentos da programação Python.")
        elif route == "MOD2":
            content = modulo_page(2, "Estruturas de Controle",
                                  "Condicionais, loops e lógica de programação.")
        elif route == "MOD3":
            content = modulo_page(3, "Projetos Práticos",
                                  "Desenvolvendo projetos reais em Python.")
        elif route == "NOTIFICAÇÕES":
            content = simples_page("Notificações")
        elif route == "AMIGOS":
            content = simples_page("Amigos")
        elif route == "SUPORTE":
            content = simples_page("Suporte")
        elif route == "CONFIGURAÇÕES":
            content = simples_page("Configurações")
        elif route == "SAIR":
            content = ft.Column(
                [
                    ft.Icon(ft.Icons.EXIT_TO_APP, size=60, color=primary_color),
                    ft.Text("Você saiu do aplicativo", size=20, weight=ft.FontWeight.BOLD),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        else:
            content = simples_page("Página desconhecida")

        page.views.append(ft.View(route, [content]))
        page.update()

    # ---------- Drawer ----------
    drawer = ft.NavigationDrawer(
        bgcolor=card_color,
        indicator_color=primary_color,
        controls=[
            ft.NavigationDrawerDestination(label="INICIO", icon=ft.Icons.HOME_ROUNDED),
            ft.Divider(),
            ft.NavigationDrawerDestination(label="DESEMPENHO", icon=ft.Icons.BAR_CHART),
            ft.NavigationDrawerDestination(label="NOTIFICAÇÕES", icon=ft.Icons.NOTIFICATIONS),
            ft.NavigationDrawerDestination(label="AMIGOS", icon=ft.Icons.PEOPLE),
            ft.NavigationDrawerDestination(label="SUPORTE", icon=ft.Icons.LIVE_HELP),
            ft.NavigationDrawerDestination(label="CONFIGURAÇÕES", icon=ft.Icons.SETTINGS),
            ft.Divider(),
            ft.NavigationDrawerDestination(label="SAIR", icon=ft.Icons.EXIT_TO_APP),
        ],
        on_change=lambda e: [
            change_page(e.control.controls[e.control.selected_index].label),
            page.close(drawer),
        ],
    )

    # ---------- AppBar ----------
    page.appbar = ft.AppBar(
        leading=ft.IconButton(icon=ft.Icons.MENU, on_click=lambda e: page.open(drawer)),
        title=ft.Text("Fábrica do Programador", size=18, weight=ft.FontWeight.BOLD),
        center_title=True,
        bgcolor=background_color,
    )
# olhar em casa 
    # ---------- Inicialização ----------
    # change_page("INICIO")
    # return ft.View(
    #     route="/AULAS",
    #     controls=[
    #         ft.Column(
    #         [container],
    #         alignment=ft.MainAxisAlignment.CENTER,
    #         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    #         expand=True
    #     )
    #     ],
    #     vertical_alignment="center",
    #     horizontal_alignment="center",
    # )
    ft.Column( 
    [change_page],
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    expand=True
)




ft.app(target=main)
 
