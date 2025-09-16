
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.checkbox import CheckBox
from logic import batch_rename_files

FONT_PATH = 'resources/THENEWS.ttf'

class FileRenamer(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.file_chooser = FileChooserListView(path='/', filters=['*.*'], multiselect=True)
        self.add_widget(self.file_chooser)

        self.prefix_input = TextInput(hint_text='접두어 (예: IMG_{OrderNo}_ )', size_hint_y=None, height=40, font_name=FONT_PATH)
        self.add_widget(self.prefix_input)
        self.suffix_input = TextInput(hint_text='접미어', size_hint_y=None, height=40, font_name=FONT_PATH)
        self.add_widget(self.suffix_input)

        box = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        self.keep_name_checkbox = CheckBox(active=True)
        box.add_widget(Label(text='기존 파일명 유지', font_name=FONT_PATH))
        box.add_widget(self.keep_name_checkbox)
        self.add_widget(box)

        self.rename_btn = Button(text='이름 일괄 변경', size_hint_y=None, height=50, font_name=FONT_PATH)
        self.rename_btn.bind(on_press=self.rename_files)
        self.add_widget(self.rename_btn)

        self.status_label = Label(text='', size_hint_y=None, height=40, font_name=FONT_PATH)
        self.add_widget(self.status_label)

    def rename_files(self, instance):
        prefix = self.prefix_input.text
        suffix = self.suffix_input.text
        keep_name = self.keep_name_checkbox.active
        files = self.file_chooser.selection
        if not files:
            self.status_label.text = '파일을 선택하세요.'
            return
        result, changed_files = batch_rename_files(files, prefix, suffix, keep_name)
        self.status_label.text = result + ('\n' + '\n'.join(changed_files) if changed_files else '')
