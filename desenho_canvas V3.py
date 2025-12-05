from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.scrollview import ScrollView
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Line, Ellipse  # <<< ADDED Ellipse
from kivy.uix.widget import Widget
from datetime import datetime, date

# Background color window
Window.clearcolor = (0.15, 0.2, 0.3, 1)


# ---------------------------------------------
# HEADER 
# ---------------------------------------------
class HeaderWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas:
            self.cor = Color(0.2, 0.5, 0.8, 1)
            self.rect = Rectangle(pos=self.pos, size=self.size)

        self.label = Label(
            text="Desenha com o rato ou com o dedo",
            color=(1, 1, 1, 1),
            font_size="24sp",
            halign="center",
            valign="middle"
        )
        self.add_widget(self.label)

        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size
        self.label.text_size = self.size
        self.label.size = self.size
        self.label.pos = self.pos


# ---------------------------------------------
# DRAWING WIDGET
# ---------------------------------------------
class DesenhoWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.linhas = []

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False

        with self.canvas:
            Color(1, 1, 1)
            touch.ud["linha"] = Line(points=[touch.x, touch.y], width=2)
            self.linhas.append(touch.ud["linha"])

        return True

    def on_touch_move(self, touch):
        if "linha" in touch.ud:
            touch.ud["linha"].points += [touch.x, touch.y]
            return True
        return False

    # Draw fixed line
    def desenha_linha_fixa(self, *args):
        with self.canvas:
            Color(0, 1, 0, 1)
            x1 = self.x + self.width * 0.2
            y1 = self.y + self.height * 0.2
            x2 = self.x + self.width * 0.8
            y2 = self.y + self.height * 0.8
            linha = Line(points=[x1, y1, x2, y2], width=2)
            self.linhas.append(linha)

    # Draw rectangle
    def desenha_retangulo_fixo(self, *args):
        with self.canvas:
            Color(0, 0, 1, 1)
            largura = self.width * 0.5
            altura = self.height * 0.4
            x = self.x + (self.width - largura) / 2
            y = self.y + (self.height - altura) / 2
            Rectangle(pos=[x, y], size=[largura, altura])

    # <<< ADDED: Draw circle
    def desenha_circulo_fixo(self, *args):
        with self.canvas:
            Color(1, 0.5, 0, 1)
            raio = min(self.width, self.height) * 0.2
            x = self.center_x - raio
            y = self.center_y - raio
            Ellipse(pos=(x, y), size=(raio * 2, raio * 2))

    # <<< ADDED: Draw triangle
    def desenha_triangulo_fixo(self, *args):
        with self.canvas:
            Color(1, 1, 0, 1)
            cx = self.center_x
            cy = self.center_y
            base = self.width * 0.3
            altura = self.height * 0.25

            p1 = (cx, cy + altura)
            p2 = (cx - base / 2, cy - altura)
            p3 = (cx + base / 2, cy - altura)

            Line(points=[*p1, *p2, *p3, *p1], width=2)  # close triangle

    def limpar(self, *args):
        self.canvas.clear()
        self.linhas.clear()


# ---------------------------------------------
# ROOT LAYOUT
# ---------------------------------------------
class RootLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 10
        self.spacing = 10

        # Header
        header = HeaderWidget(size_hint_y=None, height=90)
        self.add_widget(header)

        # Drawing area
        self.area_desenho = DesenhoWidget()
        self.add_widget(self.area_desenho)

        # Buttons
        barra_botoes = BoxLayout(
            orientation="horizontal",
            size_hint=(1, 0.15),
            spacing=10
        )

        btn_linha = Button(text="linha")
        btn_retangulo = Button(text="retângulo")

        # <<< ADDED new buttons
        btn_circulo = Button(text="círculo")
        btn_triangulo = Button(text="triângulo")

        btn_limpar = Button(text="limpar")

        btn_linha.bind(on_press=self.area_desenho.desenha_linha_fixa)
        btn_retangulo.bind(on_press=self.area_desenho.desenha_retangulo_fixo)

        # <<< Bind new shapes
        btn_circulo.bind(on_press=self.area_desenho.desenha_circulo_fixo)
        btn_triangulo.bind(on_press=self.area_desenho.desenha_triangulo_fixo)

        btn_limpar.bind(on_press=self.area_desenho.limpar)

        barra_botoes.add_widget(btn_linha)
        barra_botoes.add_widget(btn_retangulo)
        barra_botoes.add_widget(btn_circulo)
        barra_botoes.add_widget(btn_triangulo)
        barra_botoes.add_widget(btn_limpar)

        self.add_widget(barra_botoes)


# ---------------------------------------------
# APP CLASS
# ---------------------------------------------
class DesenhoApp(App):
    title = "Desenho com canvas"

    def build(self):
        return RootLayout()


# RUN APP
if __name__ == "__main__":
    DesenhoApp().run()
