
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.lang import Builder
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.factory import Factory
from kivy.graphics import Color, Rectangle
import os
from logic import batch_rename_files
from functools import partial

FONT_PATH = 'resources/THENEWS.ttf'
Builder.load_file('filechooser.kv')

class FileRenamer(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.padding = 5
        self.spacing = 5
        self.current_dir = os.path.abspath(os.sep)
        self.selected_files = set()

        # 1. Top controls: Directory selection
        top_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=44)
        self.dir_input = TextInput(text=self.current_dir, hint_text='폴더 경로 입력', font_name=FONT_PATH)
        self.dir_btn = Button(text='폴더 변경', size_hint_x=0.3, font_name=FONT_PATH)
        self.dir_btn.bind(on_press=self.change_directory)
        top_layout.add_widget(self.dir_input)
        top_layout.add_widget(self.dir_btn)
        self.add_widget(top_layout)

        # 2. Middle: Scrollable list for files and folders
        scroll_view = ScrollView()
        with scroll_view.canvas.before:
            Color(1, 1, 1, 1)  # White
            self.scroll_bg_rect = Rectangle(size=scroll_view.size, pos=scroll_view.pos)

        def update_scroll_bg(instance, value):
            self.scroll_bg_rect.pos = instance.pos
            self.scroll_bg_rect.size = instance.size

        scroll_view.bind(pos=update_scroll_bg, size=update_scroll_bg)

        self.list_container = BoxLayout(orientation='vertical', size_hint_y=None, spacing=1)
        self.list_container.bind(minimum_height=self.list_container.setter('height'))
        scroll_view.add_widget(self.list_container)
        self.add_widget(scroll_view)

        # 3. Bottom controls
        bottom_controls = BoxLayout(orientation='vertical', size_hint_y=None)
        bottom_controls.bind(minimum_height=bottom_controls.setter('height'))

        self.prefix_input = TextInput(hint_text='접두어 (예: IMG_{OrderNo}_ )', size_hint_y=None, height=44, font_name=FONT_PATH)
        bottom_controls.add_widget(self.prefix_input)

        self.suffix_input = TextInput(hint_text='접미어', size_hint_y=None, height=44, font_name=FONT_PATH)
        bottom_controls.add_widget(self.suffix_input)

        self.replace_from_input = TextInput(hint_text='기존 단어 (교체)', size_hint_y=None, height=44, font_name=FONT_PATH)
        bottom_controls.add_widget(self.replace_from_input)

        self.replace_to_input = TextInput(hint_text='변경할 단어 (교체)', size_hint_y=None, height=44, font_name=FONT_PATH)
        bottom_controls.add_widget(self.replace_to_input)

        keep_name_box = BoxLayout(orientation='horizontal', size_hint_y=None, height=44)
        keep_name_box.add_widget(Label(text='기존 파일명 유지', font_name=FONT_PATH))
        self.keep_name_checkbox = CheckBox(active=True, size_hint_x=None, width=44)
        keep_name_box.add_widget(self.keep_name_checkbox)
        bottom_controls.add_widget(keep_name_box)

        self.rename_btn = Button(text='이름 일괄 변경', size_hint_y=None, height=50, font_name=FONT_PATH)
        self.rename_btn.bind(on_press=self.rename_files)
        bottom_controls.add_widget(self.rename_btn)

        self.add_widget(bottom_controls)

        self.refresh_file_list()

    def change_directory(self, instance):
        dir_path = self.dir_input.text.strip()
        if os.path.isdir(dir_path):
            self.current_dir = dir_path
            self.selected_files.clear()
            self.refresh_file_list()
        else:
            self.show_popup('오류', '유효한 폴더 경로가 아닙니다.')

    def show_popup(self, title, message):
        popup_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        popup_label = Label(text=message, font_name=FONT_PATH)
        close_button = Button(text='닫기', size_hint_y=None, height=44, font_name=FONT_PATH)
        popup_layout.add_widget(popup_label)
        popup_layout.add_widget(close_button)

        popup = Popup(title=title,
                      content=popup_layout,
                      size_hint=(0.8, 0.4))
        close_button.bind(on_press=popup.dismiss)
        popup.open()

    def _on_parent_touch(self, pd, instance, touch):
        if instance.collide_point(*touch.pos):
            self.current_dir = pd
            self.dir_input.text = pd
            self.selected_files.clear()
            self.refresh_file_list()
            return True

    def _on_folder_touch(self, fp, instance, touch):
        if instance.collide_point(*touch.pos):
            self.current_dir = fp
            self.dir_input.text = fp
            self.selected_files.clear()
            self.refresh_file_list()
            return True

    def _on_label_touch(self, fp, instance, touch):
        if instance.collide_point(*touch.pos):
            if fp in self.selected_files:
                self.selected_files.remove(fp)
            else:
                self.selected_files.add(fp)
            self.refresh_file_list()
            return True

    def refresh_file_list(self):
        self.list_container.clear_widgets()
        try:
            # Add parent directory navigation if not at root
            parent_dir = os.path.dirname(self.current_dir)
            if parent_dir != self.current_dir:
                lbl = Label(text='../', color=(0.2, 0.5, 0.2, 1), font_name=FONT_PATH, size_hint_y=None, height=22, halign='left', valign='middle', padding_x=10)
                lbl.bind(size=lbl.setter('text_size'))
                lbl.bind(on_touch_down=partial(self._on_parent_touch, parent_dir))
                self.list_container.add_widget(lbl)

            folders = sorted([f for f in os.listdir(self.current_dir) if os.path.isdir(os.path.join(self.current_dir, f)) and not f.startswith('.')])
            for folder in folders:
                folder_path = os.path.join(self.current_dir, folder)
                lbl = Label(text=f'[DIR] {folder}', color=(0.2,0.5,0.2,1), font_name=FONT_PATH, size_hint_y=None, height=22, halign='left', valign='middle', padding_x=10)
                lbl.bind(size=lbl.setter('text_size'))
                lbl.bind(on_touch_down=partial(self._on_folder_touch, folder_path))
                self.list_container.add_widget(lbl)
            files = sorted([f for f in os.listdir(self.current_dir) if os.path.isfile(os.path.join(self.current_dir, f)) and not f.startswith('.')])
            for f in files:
                file_path = os.path.join(self.current_dir, f)
                color = (0,0,1,1) if file_path in self.selected_files else (0,0,0,1)
                lbl = Label(text=f, color=color, font_name=FONT_PATH, size_hint_y=None, height=22, halign='left', valign='middle', padding_x=10)
                lbl.bind(size=lbl.setter('text_size'))
                lbl.bind(on_touch_down=partial(self._on_label_touch, file_path))
                self.list_container.add_widget(lbl)
        except Exception as e:
            self.show_popup('오류', f'폴더를 열 수 없습니다: {e}')

    def rename_files(self, instance):
        prefix = self.prefix_input.text
        suffix = self.suffix_input.text
        replace_from = self.replace_from_input.text
        replace_to = self.replace_to_input.text
        keep_name = self.keep_name_checkbox.active
        files = list(self.selected_files)
        if not files:
            self.show_popup('알림', '파일을 선택하세요.')
            return
        result, changed_files = batch_rename_files(files, prefix, suffix, keep_name, replace_from, replace_to)
        self.show_popup('이름 변경 결과', result)
        self.selected_files.clear()
        self.refresh_file_list()
