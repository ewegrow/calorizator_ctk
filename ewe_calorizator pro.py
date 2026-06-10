import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CalorieCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

    
        self.title("Ewe NutriCalc ")
        
        self.window_width = 540
        self.window_height = 980
        
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        self.center_x = int(screen_width / 2 - self.window_width / 2)
        self.center_y = int(screen_height / 2 - self.window_height / 2)
        
        self.geometry(f"{self.window_width}x{self.window_height}+{self.center_x}+{self.center_y}")
        self.resizable(True, True)
        self.configure(fg_color="#08090C") 

        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.current_bmi_color = "#1C202C"
        
        self.is_fullscreen = False
        self.current_strategy = "Поддержание"

        self.bind("<F11>", lambda e: self.toggle_fullscreen())

        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(20, 5))

        self.label_title = ctk.CTkLabel(self.header_frame, text="⚡EWE NUTRI CALC ", font=("Segoe UI", 28, "bold"), text_color="#00E5FF")
        self.label_title.pack()
        
        self.label_subtitle = ctk.CTkLabel(self.header_frame, text="✨ EWE FITNESS CORE ✨", font=("Segoe UI", 9, "bold"), text_color="#00FF66")
        self.label_subtitle.pack(pady=(2, 0))

        self.btn_fullscreen = ctk.CTkButton(
            self.header_frame, text="🖥️ ПОЛНЫЙ ЭКРАН (F11)", font=("Segoe UI", 10, "bold"),
            fg_color="#121620", text_color="#00E5FF", border_width=1, border_color="#00E5FF",
            height=26, corner_radius=8, command=self.toggle_fullscreen
        )
        self.btn_fullscreen.pack(pady=(8, 0))

        
        self.tab_view = ctk.CTkTabview(
            self, segmented_button_fg_color="#0F121A", segmented_button_selected_color="#00E5FF",
            segmented_button_selected_hover_color="#00B2CC", segmented_button_unselected_hover_color="#1A2233", text_color="#FFFFFF"
        )
        self.tab_view.pack(fill="both", expand=True, padx=10, pady=10)
        
        try:
            self.tab_view._segmented_button.configure(font=("Segoe UI", 12, "bold"))
        except AttributeError:
            pass
        
        self.tab_calc = self.tab_view.add("📊 ДИАГНОСТИКА")
        self.tab_recipes = self.tab_view.add("🥗 МЕНЮ")

        
        # СТРАНИЦА 1: КАЛЬКУЛЯТОР И ДИАГНОСТИКА
        self.scroll_container = ctk.CTkScrollableFrame(
            self.tab_calc, fg_color="#08090C", scrollbar_button_color="#121620", scrollbar_button_hover_color="#00E5FF"
        )
        self.scroll_container.pack(fill="both", expand=True)

        self.glow_frame = ctk.CTkFrame(self.scroll_container, fg_color="#1A2233", corner_radius=26, border_width=1, border_color="#242936")
        self.glow_frame.pack(padx=15, pady=10, fill="x")

        self.main_frame = ctk.CTkFrame(self.glow_frame, fg_color="#0F121A", corner_radius=25, border_width=0)
        self.main_frame.pack(padx=2, pady=2, fill="x")
        # Блок: Пол
        self.create_section_label(self.main_frame, "🧬 ИДЕНТИФИКАЦИЯ ПОЛА")
        self.sex_var = ctk.StringVar(value="м")
        self.sex_selector = ctk.CTkSegmentedButton(
            self.main_frame, values=["МУЖЧИНА", "ЖЕНЩИНА"], command=self.change_sex,
            font=("Segoe UI", 12, "bold"), selected_color="#00E5FF", selected_hover_color="#00B2CC", fg_color="#08090C", height=42
        )
        self.sex_selector.set("МУЖЧИНА")
        self.sex_selector.pack(pady=(0, 15), padx=25, fill="x")

        # Блок: Параметры тела
        self.create_section_label(self.main_frame, "📊 АНТРОПОМЕТРИЯ")
        self.grid_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.grid_frame.pack(pady=(0, 15), padx=25, fill="x")
        self.grid_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="equal")

        self.entry_height = self.create_grid_card(self.grid_frame, "РОСТ", "см", "📏", 0)
        self.entry_weight = self.create_grid_card(self.grid_frame, "ВЕС", "кг", "⚖️", 1)
        self.entry_age = self.create_grid_card(self.grid_frame, "ВОЗРАСТ", "лет", "🎂", 2)

        # Блок: Уровень нагрузки
        self.create_section_label(self.main_frame, "⚡ КОЭФФИЦИЕНТ АКТИВНОСТИ")
        self.act_option = ctk.CTkOptionMenu(
            self.main_frame, values=["Минимальный (сидячий)", "Слабый (1-3 дня)", "Средний (3-5 дней)", "Высокий (6-7 дней)"],
            font=("Segoe UI", 13, "bold"), dropdown_font=("Segoe UI", 13), fg_color="#08090C",
            button_color="#121620", button_hover_color="#1A2233", dropdown_fg_color="#0F121A", dropdown_hover_color="#1A2233", height=42, corner_radius=12
        )
        self.act_option.pack(pady=(0, 15), padx=25, fill="x")
        self.act_option.bind("<Enter>", lambda e: self.act_option.configure(button_color="#1F6077"))
        self.act_option.bind("<Leave>", lambda e: self.act_option.configure(button_color="#121620"))

        # Блок: Цель
        self.create_section_label(self.main_frame, "🎯 ФИТНЕС ВЕКТОР")
        self.goal_var = ctk.StringVar(value="Поддержание")
        self.goal_selector = ctk.CTkSegmentedButton(
            self.main_frame, values=["Похудение", "Поддержание", "Набор веса"], variable=self.goal_var,
            font=("Segoe UI", 11, "bold"), selected_color="#FF007A", selected_hover_color="#CC0061", fg_color="#08090C", height=42
        )
        self.goal_selector.pack(pady=(0, 20), padx=25, fill="x")

        # Кнопка запуска
        self.btn_calc = ctk.CTkButton(
            self.scroll_container, text="🔥 ИНИЦИИРОВАТЬ РАСЧЕТ БЖУ", height=56, font=("Segoe UI", 14, "bold"),
            fg_color="#122A33", text_color="#00E5FF", hover=False, corner_radius=18, border_width=1, border_color="#00E5FF",
            command=self.start_calculation_process
        )
        self.btn_calc.pack(pady=15, padx=15, fill="x")
        self.animation_id = None
        self.btn_calc.bind("<Enter>", lambda e: self.fade_button_color(0, ["#122A33", "#173E4D", "#1D5366", "#226980", "#00E5FF"]))
        self.btn_calc.bind("<Leave>", lambda e: self.fade_button_color(0, ["#00E5FF", "#226980", "#1D5366", "#173E4D", "#122A33"]))

        # Полоса загрузки
        self.progress_bar = ctk.CTkProgressBar(self.scroll_container, height=6, progress_color="#00E5FF", fg_color="#0F121A")

        # Стенд результатов
        self.chart_glow = ctk.CTkFrame(self.scroll_container, fg_color="#121620", corner_radius=26, border_width=1, border_color="#242936")
        self.chart_glow.pack(padx=15, pady=5, fill="x")
        self.chart_frame = ctk.CTkFrame(self.chart_glow, fg_color="#0F121A", corner_radius=25)
        self.chart_frame.pack(padx=2, pady=2, fill="x")

        self.status_label = ctk.CTkLabel(self.chart_frame, text="👁️ Система готова к работе", font=("Segoe UI", 14, "bold"), text_color="#464956")
        self.status_label.pack(pady=100)

        # Спидометр ИМТ
        self.bmi_card = ctk.CTkFrame(self.chart_frame, fg_color="#08090C", corner_radius=16, border_width=1, border_color="#1A2233")
        self.bmi_title_lbl = ctk.CTkLabel(self.bmi_card, text="ИНДЕКС МАССЫ ТЕЛА", font=("Segoe UI", 10, "bold"), text_color="#464956")
        self.bmi_title_lbl.pack(pady=(8, 2))
        self.bmi_canvas = ctk.CTkCanvas(self.bmi_card, width=320, height=25, bg="#08090C", highlightthickness=0)
        self.bmi_status_lbl = ctk.CTkLabel(self.bmi_card, text="", font=("Segoe UI", 13, "bold"))

        # Инициализация Matplotlib
        self.fig, self.ax = plt.subplots(figsize=(4.2, 4.2), facecolor='#0F121A')
        self.ax.set_facecolor('#0F121A')
        self.ax.axis('off')
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.configure(background='#0F121A')

        
        # СТРАНИЦА 2:МЕНЮ (РЕЦЕПТЫ)
    
        self.recipe_status_frame = ctk.CTkFrame(self.tab_recipes, fg_color="#121620", height=35, corner_radius=10, border_width=1, border_color="#FF007A")
        self.recipe_status_frame.pack(fill="x", padx=15, pady=(5, 5))
        self.recipe_status_lbl = ctk.CTkLabel(self.recipe_status_frame, text="⚙️ Сделайте расчет на вкладке Диагностика", font=("Segoe UI", 11, "bold"), text_color="#FF007A")
        self.recipe_status_lbl.pack(pady=5)

        self.recipe_selector = ctk.CTkSegmentedButton(
            self.tab_recipes, values=["🌅 ЗАВТРАК", "🥩 ОБЕД", "🌌 УЖИН"], command=self.load_recipes,
            font=("Segoe UI", 12, "bold"), selected_color="#00FF66", selected_hover_color="#00CC52", fg_color="#0F121A", height=40
        )
        self.recipe_selector.pack(fill="x", padx=15, pady=5)
        
        self.recipes_scroll = ctk.CTkScrollableFrame(
            self.tab_recipes, fg_color="#08090C", scrollbar_button_color="#121620", scrollbar_button_hover_color="#00FF66"
        )
        self.recipes_scroll.pack(fill="both", expand=True, padx=10, pady=5)
        
        # --- БАЗА ДАННЫХ ИЗ 3 ОТДЕЛЬНЫХ ВАРИАЦИЙ МЕНЮ ПОД ЦЕЛИ ---
        self.recipes_global_db = {
            "Похудение": {
                "🌅 ЗАВТРАК": [{"name": "Низкоуглеводный Овсяноблин", "kcal": 280, "p": 24, "f": 8, "c": 20, "desc": "Овсяная мука, 1 яйцо + 2 белка, обезжиренный творог. Дефицитная сушка."}],
                "🥩 ОБЕД": [{"name": "Фитнес-Грудка с Брокколи", "kcal": 360, "p": 45, "f": 4, "c": 30, "desc": "Запеченное филе су-вид, брокколи на пару, микрозелень. Срезаем жиры."}],
                "🌌 УЖИН": [{"name": "Белковый Мусс", "kcal": 180, "p": 30, "f": 1, "c": 8, "desc": "Легкий творог 0%, чистый протеин изолят, сахарозаменитель."}]
            },
            "Поддержание": {
                "🌅 ЗАВТРАК": [{"name": "Баланс-Скрембл с Тостами", "kcal": 390, "p": 25, "f": 15, "c": 35, "desc": "3 цельных яйца, цельнозерновой хлеб, спелое авокадо. Энергетический гомеостаз."}],
                "🥩 ОБЕД": [{"name": "Киноа с Неоновым Лососем", "kcal": 510, "p": 36, "f": 16, "c": 48, "desc": "Филе дикого лосося, крупа киноа, свежий шпинат и сок лимона."}],
                "🌌 УЖИН": [{"name": "Гриль-Индюшка со Спаржей", "kcal": 310, "p": 34, "f": 6, "c": 22, "desc": "Стейк из грудки индейки, спаржа на гриле, запеченный томат черри."}]
            },
            "Набор веса": {
                "🌅 ЗАВТРАК": [{"name": "Протеиновый Шейк + Блины", "kcal": 680, "p": 45, "f": 20, "c": 85, "desc": "Овсяные хлопья, банан, арахисовая паста, порция сывороточного белка."}],
                "🥩 ОБЕД": [{"name": "Стейк с Рисом", "kcal": 750, "p": 50, "f": 22, "c": 90, "desc": "Мраморная говядина средней прожарки, белый рис басмати, соус терияки."}],
                "🌌 УЖИН": [{"name": "Паста с Морепродуктами", "kcal": 590, "p": 40, "f": 14, "c": 75, "desc": "Паста из твердых сортов пшеницы, креветки, кальмары в сливочном соусе."}]
            }
        }
        self.recipe_selector.set("🌅 ЗАВТРАК")
    # Логика переключения полноэкранного режима без рамок
    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        if self.is_fullscreen:
            self.attributes("-fullscreen", True)
            self.btn_fullscreen.configure(text="❌ ВЫЙТИ ИЗ ПОЛНОГО ЭКРАНА", fg_color="#FF0055", border_color="#FF0055", text_color="#FFFFFF")
        else:
            self.attributes("-fullscreen", False)
            # Исходный размер и центрирование
            self.geometry(f"{self.window_width}x{self.window_height}+{self.center_x}+{self.center_y}")
            self.btn_fullscreen.configure(text="🖥️ ПОЛНЫЙ ЭКРАН (F11)", fg_color="#121620", border_color="#00E5FF", text_color="#00E5FF")

    def load_recipes(self, category):
        for widget in self.recipes_scroll.winfo_children():
            widget.destroy()
            
        # Меню на основе текущей стратегии пользователя
        current_menu = self.recipes_global_db[self.current_strategy][category]
        
        for dish in current_menu:
            glow_color = "#FF007A" if self.current_strategy == "Похудение" else ("#00FF66" if self.current_strategy == "Набор веса" else "#00E5FF")
            card_glow = ctk.CTkFrame(self.recipes_scroll, fg_color=glow_color, corner_radius=16, border_width=1)
            card_glow.pack(fill="x", pady=8, padx=5)
            
            card = ctk.CTkFrame(card_glow, fg_color="#0F121A", corner_radius=15)
            card.pack(padx=2, pady=2, fill="x")
            
            title = ctk.CTkLabel(card, text=dish["name"], font=("Segoe UI", 16, "bold"), text_color="#FFFFFF")
            title.pack(anchor="w", padx=15, pady=(10, 2))
            
            kcal_badge = ctk.CTkLabel(card, text=f"🔥 {dish['kcal']} ккал", font=("Segoe UI", 12, "bold"), text_color="#FFD740")
            kcal_badge.pack(anchor="w", padx=15)
            
            desc = ctk.CTkLabel(card, text=dish["desc"], font=("Segoe UI", 12, "italic"), text_color="#777880", wraplength=420, justify="left")
            desc.pack(anchor="w", padx=15, pady=8)
            
            macros_frame = ctk.CTkFrame(card, fg_color="#08090C", corner_radius=10)
            macros_frame.pack(fill="x", padx=15, pady=(0, 12))
            
            m_text = f"Б: {dish['p']}г   |   Ж: {dish['f']}г   |   У: {dish['c']}г"
            macros_lbl = ctk.CTkLabel(macros_frame, text=m_text, font=("Segoe UI", 11, "bold"), text_color=glow_color)
            macros_lbl.pack(pady=6)

    def fade_button_color(self, step, color_list):
        if step == 0 and self.animation_id is not None: self.after_cancel(self.animation_id)
        if step < len(color_list):
            target_color = color_list[step]
            self.btn_calc.configure(fg_color=target_color)
            self.btn_calc.configure(text_color="#08090C" if target_color == "#00E5FF" else "#00E5FF")
            self.animation_id = self.after(12, lambda: self.fade_button_color(step + 1, color_list))

    def create_section_label(self, master, text):
        lbl = ctk.CTkLabel(master, text=text, font=("Segoe UI", 10, "bold"), text_color="#464956")
        lbl.pack(pady=(14, 4), padx=25, anchor="w")

    def create_grid_card(self, master, title, unit, icon, column):
        card = ctk.CTkFrame(master, fg_color="#08090C", corner_radius=14, border_width=1, border_color="#121620")
        card.grid(row=0, column=column, padx=5, sticky="nsew")
        lbl_title = ctk.CTkLabel(card, text=f"{icon} {title}", font=("Segoe UI", 9, "bold"), text_color="#464956")
        lbl_title.pack(pady=(8, 2))
        entry = ctk.CTkEntry(card, placeholder_text=unit, height=32, font=("Segoe UI", 14, "bold"), fg_color="transparent", border_width=0, justify="center", text_color="#FFFFFF")
        entry.pack(pady=(0, 4), padx=5, fill="x")
        entry.bind("<Enter>", lambda e: card.configure(border_color="#1F6077") if self.focus_get() != entry._entry else None)
        entry.bind("<Leave>", lambda e: card.configure(border_color="#121620") if self.focus_get() != entry._entry else None)
        entry.bind("<FocusIn>", lambda e: card.configure(border_color="#00E5FF"))
        entry.bind("<FocusOut>", lambda e: card.configure(border_color="#121620"))
        return entry

    def change_sex(self, value): self.sex_var.set("м" if value == "МУЖЧИНА" else "ж")

    def start_calculation_process(self):
        try:
            float(self.entry_height.get().strip()); float(self.entry_weight.get().strip()); float(self.entry_age.get().strip())
        except ValueError:
            self.calculate(); return
        self.canvas_widget.pack_forget(); self.bmi_card.pack_forget()
        self.status_label.pack(pady=100); self.status_label.configure(text="⚡ ИНИЦИАЛИЗАЦИЯ РАСЧЕТА...", text_color="#FF007A")
        self.chart_glow.configure(border_color="#FF007A")
        self.progress_bar.pack(pady=10, padx=20, fill="x")
        self.progress_bar.start()
        self.after(750, self.calculate)

    def draw_bmi_speedometer(self, bmi):
        self.bmi_canvas.delete("all")
        self.bmi_canvas.create_rectangle(0, 8, 70, 16, fill="#FFD740", width=0)
        self.bmi_canvas.create_rectangle(72, 8, 170, 16, fill="#00FF66", width=0)
        self.bmi_canvas.create_rectangle(172, 8, 250, 16, fill="#FFA726", width=0)
        self.bmi_canvas.create_rectangle(252, 8, 320, 16, fill="#FF0055", width=0)
        percentage = max(0, min(1, (bmi - 15) / 20))
        pos_x = int(percentage * 320)
        self.bmi_canvas.create_polygon(pos_x-6, 22, pos_x+6, 22, pos_x, 12, fill="#00E5FF", outline="#FFFFFF", width=1)
        self.bmi_canvas.create_oval(pos_x-3, 2, pos_x+3, 8, fill="#00E5FF", width=0)

    def calculate(self):
        try:
            h, w, a = float(self.entry_height.get().strip()), float(self.entry_weight.get().strip()), float(self.entry_age.get().strip())
            if h <= 0 or w <= 0 or a <= 0: raise ValueError
            
            # ИМТ
            bmi = w / ((h / 100) ** 2)
            if bmi < 18.5: bmi_status = "ДЕФИЦИТ МАССЫ"; self.current_bmi_color = "#FFD740"
            elif 18.5 <= bmi < 25: bmi_status = "НОРМАЛЬНЫЙ ВЕС"; self.current_bmi_color = "#00FF66"
            elif 25 <= bmi < 30: bmi_status = "ИЗБЫТОЧНЫЙ ВЕС"; self.current_bmi_color = "#FFA726"
            else: bmi_status = "КРИТИЧЕСКОЕ ОЖИРЕНИЕ"; self.current_bmi_color = "#FF0055"

            # КБЖУ
            act_map = {"Минимальный (сидячий)": 1.2, "Слабый (1-3 дня)": 1.375, "Средний (3-5 дней)": 1.55, "Высокий (6-7 дней)": 1.725}
            calories = ((10 * w) + (6.25 * h) - (5 * a) + (5 if self.sex_var.get() == "м" else -161)) * act_map[self.act_option.get()]
            
            # Фитнес-стратегия для адаптации вкладок с рецептами
            self.current_strategy = self.goal_var.get()
            
            if self.current_strategy == "Похудение": calories *= 0.8; proteins = w * 1.8; fats = w * 0.8
            elif self.current_strategy == "Набор веса": calories *= 1.15; proteins = w * 2.0; fats = w * 1.0
            else: proteins = w * 1.5; fats = w * 0.9
            carbs = max(0, (calories - (proteins * 4 + fats * 9)) / 4)

            self.progress_bar.stop(); self.progress_bar.pack_forget(); self.status_label.pack_forget()
            self.chart_glow.configure(border_color="#00E5FF")
            self.canvas_widget.pack(fill="x", padx=5, pady=5)
            self.bmi_card.pack(side="bottom", fill="x", padx=20, pady=(0, 25))
            self.bmi_canvas.pack(pady=5); self.bmi_status_lbl.pack(pady=(2, 8))
            self.bmi_status_lbl.configure(text=f"{bmi:.1f} BMI • {bmi_status}", text_color=self.current_bmi_color)
            self.bmi_card.configure(border_color=self.current_bmi_color)
            self.draw_bmi_speedometer(bmi)

            # Обновление статус бара на второй вкладке, уведомляя об изменении подборки еды
            self.recipe_status_frame.configure(border_color=self.current_bmi_color)
            self.recipe_status_lbl.configure(text=f"🧬 АКТИВИРОВАНО МЕНЮ: {self.current_strategy.upper()} ({int(calories)} ккал)", text_color=self.current_bmi_color)
            
            # Принудительная перезагрузка карточки блюд под новую цель
            self.load_recipes(self.recipe_selector.get())

            self.ax.clear(); self.ax.axis('off')
            labels = [f'БЕЛКИ\n{int(proteins)}г', f'ЖИРЫ\n{int(fats)}г', f'УГЛЕВОДЫ\n{int(carbs)}г']
            wedges, texts, autotexts = self.ax.pie([proteins*4, fats*9, carbs*4], labels=labels, colors=['#FF0055', '#FFCC00', '#00FF66'], autopct='%1.0f%%', startangle=90, pctdistance=0.75, wedgeprops=dict(width=0.28, edgecolor='#0F121A', linewidth=4), textprops={'color': "#FFFFFF", 'fontname': 'Segoe UI', 'weight': 'bold', 'size': 11})
            for autotext in autotexts: autotext.set_color('#08090C')
            self.ax.text(0, 0, f'{int(calories)}\nККАЛ', ha='center', va='center', color='#00E5FF', fontname='Segoe UI', fontsize=24, weight='bold')
            self.fig.tight_layout(); self.canvas.draw()
        except ValueError:
            self.progress_bar.stop(); self.progress_bar.pack_forget(); self.canvas_widget.pack_forget(); self.bmi_card.pack_forget()
            self.status_label.pack(pady=100); self.status_label.configure(text="⚠️ СИСТЕМНЫЙ СБОЙ: ПРОВЕРЬТЕ МАТРИЦУ ВВОДА!", text_color="#FF0055")
            self.chart_glow.configure(border_color="#FF0055")

    def on_closing(self): plt.close(self.fig); plt.close('all'); self.destroy()

if __name__ == "__main__":
    app = CalorieCalculator()
    app.mainloop()
