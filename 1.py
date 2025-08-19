import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class JokeApp(App):
    def build(self):
  
        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        self.label = Label(
            text="Clique em um botão para ver uma piada!",
            font_size=20,
            halign="center"
        )
        self.layout.add_widget(self.label)

        self.button1 = Button(
            text="Piada em Inglês",
            font_size=18,
            size_hint=(1, 0.2),
            background_color=(0.3, 0.6, 1, 1)
        )
        self.button1.bind(on_press=self.get_joke_english)
        self.layout.add_widget(self.button1)

      
        self.button2 = Button(
            text="Piada em Português",
            font_size=18,
            size_hint=(1, 0.2),
            background_color=(0.2, 0.8, 0.4, 1)
        )
        self.button2.bind(on_press=self.get_joke_portuguese)
        self.layout.add_widget(self.button2)

        return self.layout

    def get_joke_english(self, instance):
        try:
            url = "https://official-joke-api.appspot.com/random_joke"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                joke = f"{data['setup']}\n\n{data['punchline']}"
                self.label.text = joke
            else:
                self.label.text = "Erro ao carregar piada "
        except:
            self.label.text = "Falha na conexão com a API "

    def get_joke_portuguese(self, instance):
        try:
            url = "https://v2.jokeapi.dev/joke/Any?lang=pt&type=single"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                joke = data.get("joke", "Não veio nenhuma piada ")
                self.label.text = joke
            else:
                self.label.text = "Erro ao carregar piada "
        except:
            self.label.text = "Falha na conexão com a API "


if __name__ == "__main__":
    JokeApp().run()
