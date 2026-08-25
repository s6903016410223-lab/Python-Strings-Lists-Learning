import customtkinter as ctk
import random

# ============================================================
# Python Strings & Lists Learning Center
# Modern GUI with CustomTkinter
# ============================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

APP_BG = "#0A0F1F"
SIDEBAR_BG = "#0B1224"
CARD_BG = "#111A2D"
CARD_BG_2 = "#151F35"

PURPLE = "#8B5CF6"
PURPLE_HOVER = "#7C3AED"
PURPLE_DARK = "#3B1F68"

GREEN = "#4ADE80"
GREEN_HOVER = "#22C55E"
GREEN_DARK = "#174A32"

TEXT = "#F8FAFC"
SUBTEXT = "#AAB4C7"
BORDER = "#29334D"

FONT = "Segoe UI"


STRING_LESSONS = [
    ("1. การสร้าง String", """
String คือข้อมูลชนิดข้อความใน Python

สามารถสร้าง String ด้วยเครื่องหมาย:
"ข้อความ"
'ข้อความ'

ตัวอย่าง:
name = "Python"
message = 'Hello World'
"""),
    ("2. Index ของ String", """
ตัวอักษรแต่ละตัวมีตำแหน่ง Index
โดยเริ่มนับจาก 0

text = "Python"

P = index 0
y = index 1
n = index 5

Index ติดลบจะนับจากด้านหลัง
"""),
    ("3. String Slicing", """
ใช้สำหรับตัดบางส่วนของ String

รูปแบบ:
text[start:end]

ตัวอย่าง:
text = "Python"
print(text[0:3])

ผลลัพธ์:
Pyt
"""),
    ("4. String Methods", """
เมธอดที่ใช้บ่อย เช่น

upper()
lower()
strip()
replace()
split()

ใช้สำหรับจัดการข้อความให้สะดวกขึ้น
"""),
    ("5. f-string", """
f-string ใช้แทรกตัวแปรเข้าไปในข้อความ

ตัวอย่าง:

name = "Tom"
age = 20

print(f"My name is {name}")
print(f"I am {age} years old")
"""),
    ("6. ตรวจสอบข้อความด้วย in", """
ใช้ in เพื่อตรวจสอบว่า
ข้อความหนึ่งอยู่ในอีกข้อความหรือไม่

text = "I love Python"

print("Python" in text)

ผลลัพธ์:
True
"""),
]

LIST_LESSONS = [
    ("1. การสร้าง List", """
List ใช้เก็บข้อมูลหลายค่าในตัวแปรเดียว

ตัวอย่าง:
fruits = ["apple", "banana", "orange"]

สามารถเก็บข้อมูลต่างชนิดกันได้ด้วย
"""),
    ("2. Index ของ List", """
สมาชิกแต่ละตัวมีตำแหน่ง Index
เริ่มจาก 0

fruits = ["apple", "banana", "orange"]

fruits[0] = apple
fruits[1] = banana
"""),
    ("3. เพิ่มข้อมูลใน List", """
เมธอดที่ใช้เพิ่มข้อมูล เช่น

append()
insert()
extend()

ตัวอย่าง:
fruits.append("mango")
"""),
    ("4. ลบข้อมูลจาก List", """
เมธอดที่ใช้ลบข้อมูล เช่น

remove()
pop()
clear()

หรือใช้คำสั่ง:
del list[index]
"""),
    ("5. List Slicing", """
สามารถตัดข้อมูลบางส่วนจาก List ได้

numbers = [10,20,30,40,50]

print(numbers[1:4])

ผลลัพธ์:
[20, 30, 40]
"""),
    ("6. Loop กับ List", """
ใช้ for loop เพื่ออ่านสมาชิกทุกตัว

fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)
"""),
]

STRING_QUIZ = [
    {
        "q": 'ผลลัพธ์ของ "Python"[0] คืออะไร?',
        "choices": ["P", "y", "Python", "Error"],
        "answer": "P",
    },
    {
        "q": 'ผลลัพธ์ของ "hello".upper() คืออะไร?',
        "choices": ["hello", "HELLO", "Hello", "Error"],
        "answer": "HELLO",
    },
    {
        "q": 'ผลลัพธ์ของ "Python"[1:4] คืออะไร?',
        "choices": ["Pyt", "yth", "ytho", "tho"],
        "answer": "yth",
    },
    {
        "q": "เมธอดใดใช้แทนที่ข้อความ?",
        "choices": ["append()", "replace()", "remove()", "insert()"],
        "answer": "replace()",
    },
    {
        "q": 'รูปแบบ f-string ข้อใดถูกต้อง?',
        "choices": ['f"Hello {name}"', '"Hello {name}"', 'f(Hello name)', 'format[name]'],
        "answer": 'f"Hello {name}"',
    },
]

LIST_QUIZ = [
    {
        "q": "List ใน Python ใช้สัญลักษณ์ใด?",
        "choices": ["()", "{}", "[]", "<>"],
        "answer": "[]",
    },
    {
        "q": "เมธอดใดใช้เพิ่มข้อมูลท้าย List?",
        "choices": ["append()", "add()", "push()", "join()"],
        "answer": "append()",
    },
    {
        "q": "fruits = ['a','b','c'] แล้ว fruits[-1] คืออะไร?",
        "choices": ["a", "b", "c", "Error"],
        "answer": "c",
    },
    {
        "q": "เมธอดใดใช้ลบข้อมูลตามค่าที่กำหนด?",
        "choices": ["remove()", "delete()", "drop()", "erase()"],
        "answer": "remove()",
    },
    {
        "q": "ผลลัพธ์ของ [1,2,3,4][1:3] คืออะไร?",
        "choices": ["[1,2]", "[2,3]", "[2,3,4]", "[1,2,3]"],
        "answer": "[2,3]",
    },
]


class PythonLearningApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Python Strings & Lists Learning Center")
        self.geometry("1180x760")
        self.minsize(1050, 700)
        self.configure(fg_color=APP_BG)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.current_quiz = []
        self.quiz_category = ""
        self.quiz_index = 0
        self.quiz_score = 0
        self.selected_answer = ctk.StringVar(value="")

        self.create_sidebar()
        self.create_main_container()
        self.show_home()

    # --------------------------------------------------------
    # SIDEBAR
    # --------------------------------------------------------
    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=SIDEBAR_BG
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        self.sidebar.grid_rowconfigure(20, weight=1)

        ctk.CTkLabel(
            self.sidebar,
            text="🐍  Python Lab",
            text_color=TEXT,
            font=(FONT, 24, "bold")
        ).grid(row=0, column=0, padx=24, pady=(28, 4), sticky="w")

        ctk.CTkLabel(
            self.sidebar,
            text="Strings & Lists Learning",
            text_color="#B48CFF",
            font=(FONT, 13)
        ).grid(row=1, column=0, padx=26, pady=(0, 24), sticky="w")

        self.nav_button(2, "⌂   หน้าหลัก", self.show_home)
        self.nav_button(3, "▣   Python Strings", self.show_strings)
        self.nav_button(4, "▤   Python Lists", self.show_lists)

        divider = ctk.CTkFrame(self.sidebar, height=1, fg_color=BORDER)
        divider.grid(row=5, column=0, padx=20, pady=14, sticky="ew")

        self.nav_button(6, "abc  แบบทดสอบ Strings", self.start_strings_quiz, purple=True)
        self.nav_button(7, "☷   แบบทดสอบ Lists", self.start_lists_quiz, green=True)

        divider2 = ctk.CTkFrame(self.sidebar, height=1, fg_color=BORDER)
        divider2.grid(row=8, column=0, padx=20, pady=14, sticky="ew")

        self.nav_button(9, "ⓘ   วิธีใช้งาน", self.show_help)

        self.dark_switch = ctk.CTkSwitch(
            self.sidebar,
            text="🌙   โหมดมืด",
            command=self.toggle_theme,
            progress_color=PURPLE,
            button_color="#FFFFFF",
            button_hover_color="#E5E7EB",
            text_color=SUBTEXT,
            font=(FONT, 12)
        )
        self.dark_switch.select()
        self.dark_switch.grid(row=10, column=0, padx=28, pady=12, sticky="w")

        ctk.CTkLabel(
            self.sidebar,
            text="Learning GUI Project\nPython + CustomTkinter",
            text_color="#667085",
            font=(FONT, 10),
            justify="left"
        ).grid(row=21, column=0, padx=28, pady=24, sticky="sw")

    def nav_button(self, row, text, command, purple=False, green=False):
        hover = "#241A46"
        fg = "transparent"

        if purple:
            hover = "#2B1E50"
        if green:
            hover = "#173529"

        btn = ctk.CTkButton(
            self.sidebar,
            text=text,
            command=command,
            height=44,
            corner_radius=8,
            fg_color=fg,
            hover_color=hover,
            text_color=TEXT,
            anchor="w",
            font=(FONT, 13, "bold")
        )
        btn.grid(row=row, column=0, padx=16, pady=4, sticky="ew")

    # --------------------------------------------------------
    # MAIN CONTAINER
    # --------------------------------------------------------
    def create_main_container(self):
        self.main = ctk.CTkScrollableFrame(
            self,
            corner_radius=0,
            fg_color=APP_BG
        )
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_columnconfigure((0, 1), weight=1)

    def clear_main(self):
        for widget in self.main.winfo_children():
            widget.destroy()

    def page_header(self, title, subtitle):
        ctk.CTkLabel(
            self.main,
            text=title,
            text_color=TEXT,
            font=(FONT, 31, "bold")
        ).grid(row=0, column=0, columnspan=2, padx=36, pady=(28, 3), sticky="w")

        ctk.CTkLabel(
            self.main,
            text=subtitle,
            text_color=SUBTEXT,
            font=(FONT, 13)
        ).grid(row=1, column=0, columnspan=2, padx=38, pady=(0, 20), sticky="w")

    # --------------------------------------------------------
    # HOME PAGE
    # --------------------------------------------------------
    def show_home(self):
        self.clear_main()

        self.page_header(
            "🚀  Python Strings & Lists Learning Center",
            "เรียนรู้พื้นฐาน ทดลองเขียนโปรแกรม และทดสอบความเข้าใจไปพร้อมกัน"
        )

        self.home_card(
            row=2,
            col=0,
            title="Python Strings",
            icon="abc",
            description="เรียนรู้การใช้งาน String ใน Python\nตั้งแต่พื้นฐานจนถึงเทคนิคที่ใช้บ่อย",
            bullet1="✓  6 บทเรียนครอบคลุมทุกหัวข้อสำคัญ",
            bullet2="✓  ตัวอย่างโค้ดพร้อมอธิบาย",
            bullet3="✓  แบบฝึกหัดช่วยทบทวนความเข้าใจ",
            button_text="เริ่มเรียน Strings   ›",
            command=self.show_strings,
            theme="purple"
        )

        self.home_card(
            row=2,
            col=1,
            title="Python Lists",
            icon="☷",
            description="เรียนรู้การใช้งาน List ใน Python\nจัดการข้อมูลอย่างมีประสิทธิภาพ",
            bullet1="✓  6 บทเรียนครอบคลุมทุกหัวข้อสำคัญ",
            bullet2="✓  ตัวอย่างโค้ดพร้อมอธิบาย",
            bullet3="✓  แบบฝึกหัดช่วยทบทวนความเข้าใจ",
            button_text="เริ่มเรียน Lists   ›",
            command=self.show_lists,
            theme="green"
        )

        self.quiz_home_card(
            row=3,
            col=0,
            title="แบบทดสอบ Python Strings",
            description="ทดสอบความเข้าใจเกี่ยวกับ Strings\nมีทั้งหมด 5 ข้อ",
            button_text="เริ่มทำแบบทดสอบ Strings   ›",
            command=self.start_strings_quiz,
            theme="purple"
        )

        self.quiz_home_card(
            row=3,
            col=1,
            title="แบบทดสอบ Python Lists",
            description="ทดสอบความเข้าใจเกี่ยวกับ Lists\nมีทั้งหมด 5 ข้อ",
            button_text="เริ่มทำแบบทดสอบ Lists   ›",
            command=self.start_lists_quiz,
            theme="green"
        )

        ctk.CTkLabel(
            self.main,
            text='⭐  “ ฝึกฝนทุกวัน เก่งขึ้นทุกวัน ”     Happy Coding! 🚀',
            text_color=SUBTEXT,
            font=(FONT, 12)
        ).grid(row=4, column=0, columnspan=2, pady=(8, 28))

    def home_card(
        self, row, col, title, icon, description,
        bullet1, bullet2, bullet3,
        button_text, command, theme
    ):
        is_purple = theme == "purple"
        border = "#6940A5" if is_purple else "#2D8154"
        accent = PURPLE if is_purple else GREEN
        button = "#9333EA" if is_purple else "#38A660"
        hover = PURPLE_HOVER if is_purple else GREEN_HOVER

        card = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            border_width=1,
            border_color=border,
            corner_radius=14
        )
        card.grid(
            row=row,
            column=col,
            padx=(36 if col == 0 else 12, 12 if col == 0 else 36),
            pady=10,
            sticky="nsew"
        )

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=22, pady=(20, 10))

        icon_frame = ctk.CTkFrame(
            top,
            width=58,
            height=58,
            corner_radius=14,
            fg_color=PURPLE_DARK if is_purple else GREEN_DARK
        )
        icon_frame.pack(side="left", padx=(0, 18))
        icon_frame.pack_propagate(False)

        ctk.CTkLabel(
            icon_frame,
            text=icon,
            text_color=accent,
            font=(FONT, 22, "bold")
        ).place(relx=0.5, rely=0.5, anchor="center")

        title_box = ctk.CTkFrame(top, fg_color="transparent")
        title_box.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            title_box,
            text=title,
            text_color=accent,
            font=(FONT, 18, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_box,
            text=description,
            text_color=SUBTEXT,
            font=(FONT, 11),
            justify="left"
        ).pack(anchor="w", pady=(6, 0))

        for bullet in (bullet1, bullet2, bullet3):
            ctk.CTkLabel(
                card,
                text=bullet,
                text_color=SUBTEXT,
                font=(FONT, 11)
            ).pack(anchor="w", padx=24, pady=5)

        ctk.CTkButton(
            card,
            text=button_text,
            command=command,
            fg_color=button,
            hover_color=hover,
            height=42,
            corner_radius=8,
            text_color="#FFFFFF",
            font=(FONT, 13, "bold")
        ).pack(fill="x", padx=22, pady=(16, 20))

    def quiz_home_card(
        self, row, col, title, description,
        button_text, command, theme
    ):
        is_purple = theme == "purple"
        border = "#6940A5" if is_purple else "#2D8154"
        accent = PURPLE if is_purple else GREEN
        button = "#9333EA" if is_purple else "#38A660"
        hover = PURPLE_HOVER if is_purple else GREEN_HOVER

        card = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            border_width=1,
            border_color=border,
            corner_radius=14
        )
        card.grid(
            row=row,
            column=col,
            padx=(36 if col == 0 else 12, 12 if col == 0 else 36),
            pady=10,
            sticky="nsew"
        )

        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="x", padx=22, pady=(18, 10))

        icon_frame = ctk.CTkFrame(
            content,
            width=58,
            height=58,
            corner_radius=14,
            fg_color=PURPLE_DARK if is_purple else GREEN_DARK
        )
        icon_frame.pack(side="left", padx=(0, 18))
        icon_frame.pack_propagate(False)

        ctk.CTkLabel(
            icon_frame,
            text="📋",
            font=(FONT, 24)
        ).place(relx=0.5, rely=0.5, anchor="center")

        text_box = ctk.CTkFrame(content, fg_color="transparent")
        text_box.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(
            text_box,
            text=title,
            text_color=accent,
            font=(FONT, 17, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            text_box,
            text=description,
            text_color=SUBTEXT,
            font=(FONT, 11),
            justify="left"
        ).pack(anchor="w", pady=(5, 0))

        ctk.CTkButton(
            card,
            text=button_text,
            command=command,
            fg_color=button,
            hover_color=hover,
            height=40,
            corner_radius=8,
            text_color="#FFFFFF",
            font=(FONT, 12, "bold")
        ).pack(fill="x", padx=22, pady=(6, 18))

    # --------------------------------------------------------
    # LESSON PAGES
    # --------------------------------------------------------
    def show_strings(self):
        self.show_lessons("Python Strings", STRING_LESSONS, "purple")

    def show_lists(self):
        self.show_lessons("Python Lists", LIST_LESSONS, "green")

    def show_lessons(self, title, lessons, theme):
        self.clear_main()

        accent = PURPLE if theme == "purple" else GREEN

        self.page_header(
            f"📘  {title}",
            "เลือกหัวข้อบทเรียน แล้วอ่านคำอธิบายด้านขวา"
        )

        lesson_list_frame = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            corner_radius=14
        )
        lesson_list_frame.grid(
            row=2, column=0,
            padx=(36, 12), pady=12,
            sticky="nsew"
        )

        detail_frame = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            corner_radius=14
        )
        detail_frame.grid(
            row=2, column=1,
            padx=(12, 36), pady=12,
            sticky="nsew"
        )

        ctk.CTkLabel(
            lesson_list_frame,
            text="หัวข้อบทเรียน",
            text_color=TEXT,
            font=(FONT, 16, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 10))

        def display(index):
            for w in detail_frame.winfo_children():
                w.destroy()

            lesson_title, lesson_text = lessons[index]

            ctk.CTkLabel(
                detail_frame,
                text=lesson_title,
                text_color=accent,
                font=(FONT, 20, "bold")
            ).pack(anchor="w", padx=24, pady=(22, 10))

            ctk.CTkLabel(
                detail_frame,
                text=lesson_text.strip(),
                text_color=SUBTEXT,
                font=(FONT, 13),
                justify="left",
                wraplength=460
            ).pack(anchor="w", padx=24, pady=(0, 20))

        for i, (lesson_title, _) in enumerate(lessons):
            btn = ctk.CTkButton(
                lesson_list_frame,
                text=lesson_title,
                command=lambda i=i: display(i),
                fg_color=CARD_BG_2,
                hover_color=PURPLE_DARK if theme == "purple" else GREEN_DARK,
                text_color=TEXT,
                height=42,
                corner_radius=8,
                anchor="w",
                font=(FONT, 12)
            )
            btn.pack(fill="x", padx=14, pady=5)

        display(0)

    # --------------------------------------------------------
    # QUIZ SYSTEM
    # --------------------------------------------------------
    def start_strings_quiz(self):
        self.quiz_category = "Strings"
        self.current_quiz = [q.copy() for q in STRING_QUIZ]
        random.shuffle(self.current_quiz)
        self.quiz_index = 0
        self.quiz_score = 0
        self.show_quiz_question()

    def start_lists_quiz(self):
        self.quiz_category = "Lists"
        self.current_quiz = [q.copy() for q in LIST_QUIZ]
        random.shuffle(self.current_quiz)
        self.quiz_index = 0
        self.quiz_score = 0
        self.show_quiz_question()

    def show_quiz_question(self):
        self.clear_main()

        if self.quiz_index >= len(self.current_quiz):
            self.show_quiz_result()
            return

        theme = "purple" if self.quiz_category == "Strings" else "green"
        accent = PURPLE if theme == "purple" else GREEN
        button = "#9333EA" if theme == "purple" else "#38A660"
        hover = PURPLE_HOVER if theme == "purple" else GREEN_HOVER

        q = self.current_quiz[self.quiz_index]
        self.selected_answer.set("")

        self.page_header(
            f"🧠  แบบทดสอบ Python {self.quiz_category}",
            f"ข้อ {self.quiz_index + 1} จาก {len(self.current_quiz)}     คะแนนปัจจุบัน: {self.quiz_score}"
        )

        card = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            border_width=1,
            border_color=accent,
            corner_radius=16
        )
        card.grid(
            row=2, column=0, columnspan=2,
            padx=80, pady=30,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=q["q"],
            text_color=TEXT,
            font=(FONT, 20, "bold"),
            wraplength=700,
            justify="left"
        ).pack(anchor="w", padx=34, pady=(32, 24))

        for choice in q["choices"]:
            rb = ctk.CTkRadioButton(
                card,
                text=choice,
                value=choice,
                variable=self.selected_answer,
                fg_color=accent,
                hover_color=accent,
                border_color="#6B7280",
                text_color=SUBTEXT,
                font=(FONT, 13)
            )
            rb.pack(anchor="w", padx=42, pady=9)

        ctk.CTkButton(
            card,
            text="ส่งคำตอบ",
            command=self.submit_answer,
            fg_color=button,
            hover_color=hover,
            height=44,
            corner_radius=8,
            font=(FONT, 13, "bold")
        ).pack(anchor="e", padx=34, pady=30)

    def submit_answer(self):
        selected = self.selected_answer.get()

        if not selected:
            self.show_message("กรุณาเลือกคำตอบก่อน")
            return

        q = self.current_quiz[self.quiz_index]

        if selected == q["answer"]:
            self.quiz_score += 1
            self.show_message("ถูกต้อง 🎉")
        else:
            self.show_message(f"ยังไม่ถูก\nคำตอบที่ถูกคือ: {q['answer']}")

        self.quiz_index += 1
        self.after(350, self.show_quiz_question)

    def show_quiz_result(self):
        self.clear_main()

        theme = "purple" if self.quiz_category == "Strings" else "green"
        accent = PURPLE if theme == "purple" else GREEN
        button = "#9333EA" if theme == "purple" else "#38A660"

        total = len(self.current_quiz)
        percent = int((self.quiz_score / total) * 100)

        self.page_header(
            f"📊  ผลแบบทดสอบ Python {self.quiz_category}",
            "สรุปคะแนนของคุณ"
        )

        card = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            border_width=1,
            border_color=accent,
            corner_radius=16
        )
        card.grid(
            row=2, column=0, columnspan=2,
            padx=150, pady=40,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=f"{self.quiz_score} / {total}",
            text_color=accent,
            font=(FONT, 50, "bold")
        ).pack(pady=(55, 5))

        ctk.CTkLabel(
            card,
            text=f"{percent}%",
            text_color=TEXT,
            font=(FONT, 22, "bold")
        ).pack()

        if percent >= 80:
            msg = "ยอดเยี่ยมมาก 🎉"
        elif percent >= 60:
            msg = "ทำได้ดี 👍"
        else:
            msg = "ลองทบทวนบทเรียนอีกนิด 💪"

        ctk.CTkLabel(
            card,
            text=msg,
            text_color=SUBTEXT,
            font=(FONT, 15)
        ).pack(pady=14)

        retry_command = (
            self.start_strings_quiz
            if self.quiz_category == "Strings"
            else self.start_lists_quiz
        )

        ctk.CTkButton(
            card,
            text=f"ทำแบบทดสอบ {self.quiz_category} อีกครั้ง",
            command=retry_command,
            fg_color=button,
            hover_color=PURPLE_HOVER if theme == "purple" else GREEN_HOVER,
            height=44,
            font=(FONT, 13, "bold")
        ).pack(padx=100, pady=(12, 8), fill="x")

        ctk.CTkButton(
            card,
            text="กลับหน้าหลัก",
            command=self.show_home,
            fg_color=CARD_BG_2,
            hover_color="#29334D",
            height=42
        ).pack(padx=100, pady=(0, 40), fill="x")

    # --------------------------------------------------------
    # HELP PAGE
    # --------------------------------------------------------
    def show_help(self):
        self.clear_main()

        self.page_header(
            "ⓘ  วิธีใช้งาน",
            "ขั้นตอนการใช้งานโปรแกรม"
        )

        card = ctk.CTkFrame(
            self.main,
            fg_color=CARD_BG,
            corner_radius=14
        )
        card.grid(
            row=2, column=0, columnspan=2,
            padx=70, pady=25,
            sticky="nsew"
        )

        text = """
1. เลือก Python Strings เพื่อเรียนบทเรียนเกี่ยวกับ String
2. เลือก Python Lists เพื่อเรียนบทเรียนเกี่ยวกับ List
3. แบบทดสอบ Strings เป็นข้อสอบเฉพาะเรื่อง Strings
4. แบบทดสอบ Lists เป็นข้อสอบเฉพาะเรื่อง Lists
5. แต่ละแบบทดสอบมีทั้งหมด 5 ข้อ
6. ระบบจะตรวจคำตอบและสรุปคะแนนให้โดยอัตโนมัติ

วิธีติดตั้ง CustomTkinter:
pip install customtkinter

วิธีรัน:
python python_learning_center_modern.py
"""

        ctk.CTkLabel(
            card,
            text=text.strip(),
            text_color=SUBTEXT,
            font=(FONT, 14),
            justify="left"
        ).pack(anchor="w", padx=36, pady=36)

    # --------------------------------------------------------
    # THEME
    # --------------------------------------------------------
    def toggle_theme(self):
        if self.dark_switch.get():
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    # --------------------------------------------------------
    # MESSAGE POPUP
    # --------------------------------------------------------
    def show_message(self, message):
        popup = ctk.CTkToplevel(self)
        popup.title("ผลคำตอบ")
        popup.geometry("360x180")
        popup.resizable(False, False)
        popup.transient(self)
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text=message,
            font=(FONT, 16, "bold"),
            justify="center"
        ).pack(expand=True, padx=20, pady=20)

        ctk.CTkButton(
            popup,
            text="ตกลง",
            command=popup.destroy,
            width=120
        ).pack(pady=(0, 20))


if __name__ == "__main__":
    app = PythonLearningApp()
    app.mainloop()