
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import random
import json
import os

Window.clearcolor = get_color_from_hex("#F5F1E8")

quotes = [
    "كن جميلاً ترى الحياة جميلة.",
    "بعض الصمت أجمل من ألف كلمة.",
    "لا تفقد الأمل، فالغد أجمل.",
    "ازرع الخير أينما كنت.",
    "الحياة لحظات، عشها بقلب سعيد.",
    "ليس كل ما نتمناه بعيداً.",
    "ابتسم، فالحياة تستحق.",
    "القلب الطيب لا يخسر أبداً."
]

class Hamsat(App):

    def build(self):
        self.file = os.path.join(
            self.user_data_dir, "favorites.json"
        )

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                self.favorites = json.load(f)
        except:
            self.favorites = []

        self.quote_text = random.choice(quotes)

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=18
        )

        layout.add_widget(Label(
            text="همسات",
            font_size=38,
            color="#557568",
            size_hint=(1, .22)
        ))

        self.quote = Label(
            text=self.quote_text,
            font_size=25,
            color="#4D514B",
            halign="center"
        )
        layout.add_widget(self.quote)

        self.add_button(layout, "اقتباس جديد",
                        self.new_quote, "#829B8B")

        self.add_button(layout, "❤️ إضافة للمفضلة",
                        self.add_favorite, "#B58C91")

        self.add_button(layout, "عرض المفضلة",
                        self.show_favorites, "#829B8B")

        self.add_button(layout, "نسخ الاقتباس",
                        self.copy_quote, "#A99B82")

        return layout

    def add_button(self, layout, title, action, color):
        btn = Button(
            text=title,
            background_normal="",
            background_color=color,
            size_hint=(1, .15)
        )
        btn.bind(on_press=action)
        layout.add_widget(btn)

    def save_favorites(self):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(self.favorites, f, ensure_ascii=False)

    def new_quote(self, instance):
        self.quote_text = random.choice(quotes)
        self.quote.text = self.quote_text

    def add_favorite(self, instance):
        if self.quote_text not in self.favorites:
            self.favorites.append(self.quote_text)
            self.save_favorites()
            self.quote.text = "❤️ تم حفظ الاقتباس"
        else:
            self.quote.text = "الاقتباس محفوظ بالفعل"

    def show_favorites(self, instance):
        if self.favorites:
            self.quote.text = "\n\n".join(self.favorites)
        else:
            self.quote.text = "لا توجد اقتباسات محفوظة."

    def copy_quote(self, instance):
        Clipboard.copy(self.quote_text)
        self.quote.text = "تم نسخ الاقتباس بنجاح"

Hamsat().run()
