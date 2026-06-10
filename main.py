from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Color, RoundedRectangle
from kivy.animation import Animation
from kivy.core.window import Window
import random

Window.clearcolor = (0.05, 0.05, 0.2, 1)

data = [
    ('CAT','🐱 Гурба'),('DOG','🐶 Саг'),('SUN','☀️ Офтоб'),
    ('MOON','🌙 Моҳ'),('BOOK','📚 Китоб'),('CAR','🚗 Мошин'),
    ('HOUSE','🏠 Хона'),('WATER','💧 Об'),('FIRE','🔥 Оташ'),
    ('TREE','🌳 Дарахт'),('BIRD','🐦 Парранда'),('APPLE','🍎 Себ'),
    ('COW','🐄 Гов'),('BEE','🐝 Занбӯр'),('ANT','🐜 Мӯрча'),
    ('RED','🔴 Сурх'),('BLUE','🔵 Кабуд'),('GREEN','🟢 Сабз'),
    ('MOM','👩 Модар'),('DAD','👨 Падар'),('MILK','🥛 Шир'),
    ('CAKE','🎂 Торт'),('DOOR','🚪 Дар'),('LAMP','💡 Чароғ'),
]

words = [i[0] for i in data]
hints = [i[1] for i in data]

class RBtn(Button):
    def __init__(self, bg=(0.2,0.5,0.9,1), **kw):
        super().__init__(**kw)
        self.bg = bg
        self.background_normal = ''
        self.background_color = (0,0,0,0)
        self.bind(pos=self.draw, size=self.draw)
    def draw(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.bg)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[15])

def back(manager):
    b = RBtn(bg=(0.7,0.1,0.1,1), text='⬅ Меню', font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.1)
    b.bind(on_press=lambda x: setattr(manager,'current','menu'))
    return b

class Menu(Screen):
    def on_enter(self):
        self.clear_widgets()
        l = FloatLayout()

        title = Label(text='🌟 Англисӣ Омӯз 🌟',
            font_size=32, bold=True, color=(1,0.9,0,1),
            size_hint=(0.9,0.15), pos=(20,580))
        l.add_widget(title)

        bear = Label(text='🐻', font_size=70,
            size_hint=(0.2,0.1), pos=(20,480))
        rocket = Label(text='🚀', font_size=60,
            size_hint=(0.2,0.1), pos=(500,480))
        star = Label(text='⭐', font_size=50,
            size_hint=(0.2,0.1), pos=(280,500))
        l.add_widget(bear)
        l.add_widget(rocket)
        l.add_widget(star)

        anim1 = Animation(x=300, duration=2) + Animation(x=20, duration=2)
        anim1.repeat = True
        anim1.start(bear)

        anim2 = Animation(x=100, duration=2.5) + Animation(x=500, duration=2.5)
        anim2.repeat = True
        anim2.start(rocket)

        anim3 = Animation(y=550, duration=1) + Animation(y=500, duration=1)
        anim3.repeat = True
        anim3.start(star)

        games = [
            ('g1','🔤 Ҳарфро тартиб деҳ',(0.2,0.5,0.9,1), 380),
            ('g2','🔊 Калимаро интихоб кун',(0.6,0.2,0.8,1), 290),
            ('g3','🖼️ Расмро бибин',(0.1,0.6,0.4,1), 200),
            ('g4','❓ Маъниро ёб',(0.8,0.4,0.1,1), 110),
        ]
        for name, text, color, y in games:
            b = RBtn(bg=color, text=text, font_size=22, bold=True,
                color=(1,1,1,1), size_hint=(0.8,0.1), pos=(70,y))
            b.bind(on_press=lambda x, n=name: setattr(self.manager,'current',n))
            l.add_widget(b)

        info = Label(text=f'📖 {len(words)} калима',
            font_size=18, color=(0.6,1,0.6,1),
            size_hint=(0.5,0.08), pos=(200,30))
        l.add_widget(info)
        self.add_widget(l)

class G1(Screen):
    def on_enter(self):
        self.clear_widgets()
        self.sel = []
        i = random.randint(0, len(words)-1)
        self.word = words[i]
        self.letters = list(self.word)
        random.shuffle(self.letters)
        l = BoxLayout(orientation='vertical', padding=15, spacing=8)
        title = Label(text='🔤 Ҳарфро тартиб деҳ', font_size=24, color=(0.5,1,1,1), bold=True, size_hint_y=0.08)
        l.add_widget(title)
        anim = Animation(font_size=28, duration=0.5) + Animation(font_size=24, duration=0.5)
        anim.repeat = True
        anim.start(title)
        l.add_widget(Label(text=hints[i], font_size=44, size_hint_y=0.18))
        self.ans = Label(text='_ '*len(self.word), font_size=36, color=(1,1,0,1), bold=True, size_hint_y=0.12)
        l.add_widget(self.ans)
        from kivy.uix.gridlayout import GridLayout
        g = GridLayout(cols=4, size_hint_y=0.28, spacing=6)
        self.btns = []
        for lt in self.letters:
            b = RBtn(bg=(0.2,0.4,0.8,1), text=lt, font_size=30, bold=True, color=(1,1,1,1))
            b.bind(on_press=self.pressed)
            self.btns.append(b)
            g.add_widget(b)
        l.add_widget(g)
        self.res = Label(text='', font_size=32, bold=True, size_hint_y=0.1)
        l.add_widget(self.res)
        nb = RBtn(bg=(0.1,0.6,0.3,1), text='🔄 Навбатӣ', font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.1)
        nb.bind(on_press=lambda x: self.on_enter())
        l.add_widget(nb)
        l.add_widget(back(self.manager))
        self.add_widget(l)
    def pressed(self, b):
        self.sel.append(b.text)
        b.disabled = True
        self.ans.text = ' '.join(self.sel)
        if len(self.sel) == len(self.word):
            if ''.join(self.sel) == self.word:
                self.res.text = '✅ Дуруст!'
                self.res.color = (0,1,0.5,1)
                anim = Animation(font_size=40, duration=0.2) + Animation(font_size=32, duration=0.2)
                anim.start(self.res)
            else:
                self.res.text = '❌ Нодуруст!'
                self.res.color = (1,0.3,0.3,1)

class G2(Screen):
    def on_enter(self):
        self.clear_widgets()
        i = random.randint(0, len(words)-1)
        self.word = words[i]
        correct = hints[i]
        l = BoxLayout(orientation='vertical', padding=15, spacing=8)
        l.add_widget(Label(text='🔊 Калимаро интихоб кун', font_size=24, color=(0.8,0.5,1,1), bold=True, size_hint_y=0.08))
        word_lbl = Label(text=f'📖 {self.word}', font_size=48, bold=True, color=(1,1,0,1), size_hint_y=0.18)
        l.add_widget(word_lbl)
        anim = Animation(font_size=54, duration=0.5) + Animation(font_size=48, duration=0.5)
        anim.repeat = True
        anim.start(word_lbl)
        l.add_widget(Label(text='Тарҷумаро интихоб кун:', font_size=20, color=(0.8,0.8,1,1), size_hint_y=0.07))
        opts = random.sample(hints, 3)
        if correct not in opts:
            opts[0] = correct
        random.shuffle(opts)
        self.res = Label(text='', font_size=28, bold=True, size_hint_y=0.1)
        colors = [(0.6,0.2,0.8,1),(0.2,0.5,0.8,1),(0.8,0.4,0.1,1)]
        for idx, o in enumerate(opts):
            b = RBtn(bg=colors[idx], text=o, font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.12)
            b.bind(on_press=lambda x, a=o: self.check(a, correct))
            l.add_widget(b)
        l.add_widget(self.res)
        nb = RBtn(bg=(0.1,0.6,0.3,1), text='🔄 Навбатӣ', font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.1)
        nb.bind(on_press=lambda x: self.on_enter())
        l.add_widget(nb)
        l.add_widget(back(self.manager))
        self.add_widget(l)
    def check(self, ans, correct):
        if ans == correct:
            self.res.text = '✅ Дуруст!'
            self.res.color = (0,1,0.5,1)
            anim = Animation(font_size=36, duration=0.2) + Animation(font_size=28, duration=0.2)
            anim.start(self.res)
        else:
            self.res.text = f'❌ Дуруст: {correct}'
            self.res.color = (1,0.3,0.3,1)

class G3(Screen):
    def on_enter(self):
        self.clear_widgets()
        i = random.randint(0, len(words)-1)
        self.word = words[i]
        l = BoxLayout(orientation='vertical', padding=15, spacing=8)
        l.add_widget(Label(text='🖼️ Расмро бибин', font_size=24, color=(0.3,1,0.6,1), bold=True, size_hint_y=0.08))
        hint_lbl = Label(text=hints[i], font_size=52, size_hint_y=0.2)
        l.add_widget(hint_lbl)
        anim = Animation(font_size=58, duration=0.6) + Animation(font_size=52, duration=0.6)
        anim.repeat = True
        anim.start(hint_lbl)
        l.add_widget(Label(text='Калимаи англисиро интихоб кун:', font_size=20, color=(0.8,0.8,1,1), size_hint_y=0.07))
        opts = random.sample(words, 3)
        if self.word not in opts:
            opts[0] = self.word
        random.shuffle(opts)
        self.res = Label(text='', font_size=28, bold=True, size_hint_y=0.1)
        colors = [(0.1,0.6,0.4,1),(0.2,0.4,0.7,1),(0.5,0.3,0.7,1)]
        for idx, o in enumerate(opts):
            b = RBtn(bg=colors[idx], text=o, font_size=28, bold=True, color=(1,1,1,1), size_hint_y=0.13)
            b.bind(on_press=lambda x, a=o: self.check(a))
            l.add_widget(b)
        l.add_widget(self.res)
        nb = RBtn(bg=(0.1,0.6,0.3,1), text='🔄 Навбатӣ', font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.1)
        nb.bind(on_press=lambda x: self.on_enter())
        l.add_widget(nb)
        l.add_widget(back(self.manager))
        self.add_widget(l)
    def check(self, ans):
        if ans == self.word:
            self.res.text = '✅ Дуруст!'
            self.res.color = (0,1,0.5,1)
            anim = Animation(font_size=36, duration=0.2) + Animation(font_size=28, duration=0.2)
            anim.start(self.res)
        else:
            self.res.text = f'❌ Дуруст: {self.word}'
            self.res.color = (1,0.3,0.3,1)

class G4(Screen):
    def on_enter(self):
        self.clear_widgets()
        i = random.randint(0, len(words)-1)
        self.word = words[i]
        l = BoxLayout(orientation='vertical', padding=15, spacing=8)
        l.add_widget(Label(text='❓ Маъниро ёб', font_size=24, color=(1,0.6,0.2,1), bold=True, size_hint_y=0.08))
        l.add_widget(Label(text=f'{hints[i]}', font_size=42, size_hint_y=0.18))
        l.add_widget(Label(text='Калимаи англисиро нависед:', font_size=20, color=(0.8,0.8,1,1), size_hint_y=0.07))
        self.inp = TextInput(font_size=34, multiline=False, size_hint_y=0.13, background_color=(0.1,0.1,0.3,1), foreground_color=(1,1,1,1))
        l.add_widget(self.inp)
        cb = RBtn(bg=(0.2,0.5,0.8,1), text='✔ Санҷидан', font_size=26, bold=True, color=(1,1,1,1), size_hint_y=0.11)
        cb.bind(on_press=self.check)
        l.add_widget(cb)
        self.res = Label(text='', font_size=28, bold=True, size_hint_y=0.1)
        l.add_widget(self.res)
        nb = RBtn(bg=(0.1,0.6,0.3,1), text='🔄 Навбатӣ', font_size=22, bold=True, color=(1,1,1,1), size_hint_y=0.1)
        nb.bind(on_press=lambda x: self.on_enter())
        l.add_widget(nb)
        l.add_widget(back(self.manager))
        self.add_widget(l)
    def check(self, b):
        if self.inp.text.upper() == self.word:
            self.res.text = '✅ Дуруст!'
            self.res.color = (0,1,0.5,1)
            anim = Animation(font_size=36, duration=0.2) + Animation(font_size=28, duration=0.2)
            anim.start(self.res)
        else:
            self.res.text = f'❌ Дуруст: {self.word}'
            self.res.color = (1,0.3,0.3,1)

class EnglishGame(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Menu(name='menu'))
        sm.add_widget(G1(name='g1'))
        sm.add_widget(G2(name='g2'))
        sm.add_widget(G3(name='g3'))
        sm.add_widget(G4(name='g4'))
        return sm

EnglishGame().run()
