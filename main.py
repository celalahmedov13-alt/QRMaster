
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.core.image import Image as CoreImage
from io import BytesIO
import qrcode
import os

class QRMaster(App):
    def build(self):
        self.title = "QR Master"

        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text="[b]QR MASTER[/b]",
            markup=True,
            font_size=30,
            color=(0.5, 0.4, 1, 1),
            size_hint_y=None,
            height=60
        ))

        layout.add_widget(Label(
            text="Mətn və ya link daxil et",
            font_size=18,
            size_hint_y=None,
            height=35
        ))

        self.input = TextInput(
            hint_text="https://google.com",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        layout.add_widget(self.input)

        button = Button(
            text="QR KOD YARAT",
            size_hint_y=None,
            height=55,
            background_color=(0.4, 0.2, 0.9, 1)
        )
        button.bind(on_press=self.create_qr)
        layout.add_widget(button)

        self.qr_image = Image()
        layout.add_widget(self.qr_image)

        self.status = Label(text="QR kod yaratmağa hazırsan!")
        layout.add_widget(self.status)

        return layout

    def create_qr(self, instance):
        value = self.input.text.strip()

        if not value:
            self.status.text = "Zəhmət olmasa mətn daxil et!"
            return

        try:
            qr = qrcode.make(value)

            path = os.path.join(
                self.user_data_dir,
                "QRMaster.png"
            )
            qr.save(path)

            data = BytesIO()
            qr.save(data, format="PNG")
            data.seek(0)

            self.qr_image.texture = CoreImage(
                data, ext="png"
            ).texture

            self.status.text = "QR kod yaradıldı və saxlanıldı!"

        except Exception as error:
            self.status.text = "Xəta: " + str(error)


QRMaster().run()
