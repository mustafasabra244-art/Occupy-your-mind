import flet as ft
import os

STAGES = [
    {"hint": "شيء يطير في السماء ويحمل الركاب", "letters": ["ط", "ا", "ئ", "ر", "ة"], "answer": "طائرة"},
    {"hint": "نجم قريب يمد الأرض بالدفء والنور", "letters": ["ش", "م", "س"], "answer": "شمس"},
    {"hint": "لقب يطلق على ملك الغابة", "letters": ["أ", "س", "د"], "answer": "أسد"},
    {"hint": "الكوكب الأزرق الذي نعيش عليه", "letters": ["أ", "ر", "ض"], "answer": "أرض"},
    {"hint": "وسيلة نقل بحرية استخدمت قديماً وحديثاً", "letters": ["س", "ف", "ي", "ن", "ة"], "answer": "سفينة"},
    {"hint": "عاصمة جمهورية مصر العربية", "letters": ["ق", "ا", "ه", "ر", "ة"], "answer": "قاهرة"},
    {"hint": "أكبر المحيطات في العالم مساحة", "letters": ["ه", "ا", "د", "ئ"], "answer": "هادئ"},
    {"hint": "صوت الحصان المرتفع", "letters": ["ص", "ه", "ي", "ل"], "answer": "صهيل"},
    {"hint": "معدن ثمين جداً يلقب بالأصفر", "letters": ["ذ", "ه", "ب"], "answer": "ذهب"},
    {"hint": "أطول نهر في العالم يمر بأفريقيا", "letters": ["ن", "ي", "ل"], "answer": "نيل"},
    {"hint": "بيت العنكبوت الواهن", "letters": ["خ", "ي", "م", "ة"], "answer": "خيمة"},
    {"hint": "عضو في الجسم يضخ الدم باستمرار", "letters": ["ق", "ل", "ب"], "answer": "قلب"},
    {"hint": "أقرب كوكب إلى الشمس في المجموعة الشمسية", "letters": ["ع", "ط", "ا", "ر", "د"], "answer": "عطارد"},
    {"hint": "من الطيور الجارحة ويتميز بحدة بصره", "letters": ["ص", "ق", "ر"], "answer": "صقر"},
    {"hint": "مادة سائلة شفافة لا حياة بدونها", "letters": ["م", "ا", "ء"], "answer": "ماء"},
    {"hint": "فاكهة حمراء ومقرمشة ومفيدة للصحة", "letters": ["ت", "ف", "ا", "ح"], "answer": "تفاح"},
    {"hint": "حيوان يلقب بسفينة الصحراء يتحمل العطش", "letters": ["ج", "م", "ل"], "answer": "جمل"},
    {"hint": "أكبر قارة في العالم من حيث المساحة والسكان", "letters": ["آ", "س", "ي", "ا"], "answer": "آسيا"},
    {"hint": "البناء العالي لرفع الأذان في المسجد", "letters": ["م", "أ", "ذ", "ن", "ة"], "answer": "مأذنة"},
    {"hint": "غاز حيوي نتنفسه لكي نعيش", "letters": ["أ", "ك", "س", "ج", "ي", "ن"], "answer": "أكسجين"},
    {"hint": "مثل شعبى: الوقت كالسيف إن لم تقطعه...", "letters": ["ق", "ط", "ع", "ك"], "answer": "قطعك"},
    {"hint": "صوت الرعد الشديد المتتابع", "letters": ["ه", "ز", "ي", "م"], "answer": "هزيم"},
    {"hint": "دولة عربية عاصمتها بغداد وتاريخها عريق", "letters": ["ع", "ر", "ا", "ق"], "answer": "عراق"},
    {"hint": "أكبر الثدييات ويعيش في المحيطات العميق", "letters": ["ح", "و", "ت"], "answer": "حوت"},
    {"hint": "فصل تتساقط فيه أوراق الأشجار وتتغير الألوان", "letters": ["خ", "ر", "ي", "ف"], "answer": "خريف"},
    {"hint": "الحيوان الأسرع على كوكب الأرض باليابسة", "letters": ["ف", "ه", "د"], "answer": "فهد"},
    {"hint": "تلسكوب فضائي شهير التقط أعمق صور للكون", "letters": ["ه", "ا", "ب", "ل"], "answer": "هابل"},
    {"hint": "عملة الولايات المتحدة الأمريكية الرسمية", "letters": ["د", "و", "ل", "ا", "ر"], "answer": "دولار"},
    {"hint": "أصغر دولة عربية من حيث المساحة وهي جزيرة", "letters": ["ب", "ح", "ر", "ي", "ن"], "answer": "بحرين"},
    {"hint": "مؤسس علم الجبر وعالم رياضيات مسلم شهير", "letters": ["خ", "و", "ا", "ر", "ز", "م", "ي"], "answer": "خوارزمي"},
    {"hint": "الفصل الذي تهطل فيه الأمطار والثلوج وتنخفض الحرارة", "letters": ["ش", "ت", "ا", "ء"], "answer": "شتاء"},
    {"hint": "نبات صحراوي شوكي يتحمل البيئة الجافة", "letters": ["ص", "ب", "ا", "ر"], "answer": "صبار"},
    {"hint": "عملية تحول الماء من الحالة السائلة إلى الغازية", "letters": ["ت", "ب", "خ", "ر"], "answer": "تبخر"},
    {"hint": "صوت الحمام العذب والخفيف", "letters": ["ه", "د", "ي", "ل"], "answer": "هديل"},
    {"hint": "أعلى قمة جبلية في العالم تقع بجبال الهيمالايا", "letters": ["إ", "ي", "ف", "ر", "س", "ت"], "answer": "إيفرست"},
    {"hint": "الدولة التي استضافت كأس العالم لكرة القدم ٢٠٢٢", "letters": ["ق", "ط", "ر"], "answer": "قطر"},
    {"hint": "مادة صلبة تصنع من الرمل وتستخدم في النوافذ", "letters": ["ز", "ج", "ا", "ج"], "answer": "زجاج"},
    {"hint": "عاصمة المملكة العربية السعودية ومركزها النابض", "letters": ["ر", "ي", "ا", "ض"], "answer": "رياض"},
    {"hint": "مخلوق مجهري يسبب الأمراض ولا يرى بالعين المجردة", "letters": ["ف", "ي", "ر", "و", "س"], "answer": "فيروس"},
    {"hint": "الحاسة التي نستخدم فيها الأذن للتمييز", "letters": ["س", "م", "ع"], "answer": "سمع"},
    {"hint": "العلم الذي يدرس الأرض طبقاتها وصخورها", "letters": ["ج", "ي", "و", "ل", "و", "ج", "ي", "ا"], "answer": "جيولوجيا"},
    {"hint": "سائل أبيض غني بالحليب ومفيد جداً للعظام", "letters": ["ح", "ل", "ي", "ب"], "answer": "حليب"},
    {"hint": "مثل: الحركة فيها...", "letters": ["ب", "ر", "ك", "ة"], "answer": "بركة"},
    {"hint": "أسرع شيء في الكون الفسيح ولا يمكن تخطيه", "letters": ["ض", "و", "ء"], "answer": "ضوء"},
    {"hint": "أكبر جزيرة في العالم تقع بشمال المحيط الأطلسي", "letters": ["ج", "ر", "ي", "ن", "ل", "ا", "ن", "د"], "answer": "جرينلاند"},
    {"hint": "صوت الأسد المرعب الذي يهز المكان", "letters": ["ز", "ئ", "ي", "ر"], "answer": "زئير"},
    {"hint": "عاصمة المملكة المتحدة والمدينة الضبابية العريقة", "letters": ["ل", "ن", "د", "ن"], "answer": "لندن"},
    {"hint": "جوهرة ثمينة تتكون داخل صدفة بعض أنواع المحار", "letters": ["ل", "ؤ", "ل", "ؤ"], "answer": "لؤلؤ"},
    {"hint": "خط وهمي يقسم الكرة الأرضية إلى شمال وجنوب", "letters": ["إ", "س", "ت", "و", "ا", "ء"], "answer": "إستواء"},
    {"hint": "مدينة فلسطينية عريقة وبها المسجد الأقصى المبارك", "letters": ["ق", "د", "س"], "answer": "قدس"}
]
def main(page: ft.Page):
    page.title = "لعبة شغل عقلك - مصطفى صبرة"
    page.bgcolor = "#0b1528" 
    page.rtl = True           
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    state = {"current_stage": 0, "selected_letters": [], "score": 50}

    stage_text = ft.Text(value="", size=24, weight=ft.FontWeight.BOLD, color="#b3c5e5")
    score_text = ft.Text(value="", size=18, weight=ft.FontWeight.W_600, color="#ffd700") 
    hint_text = ft.Text(value="", size=20, weight=ft.FontWeight.W_600, color="#ffffff")
    answer_display = ft.Text(value="", size=32, weight=ft.FontWeight.BOLD, color="#00fff5")
    letters_row = ft.Row(wrap=True, alignment=ft.MainAxisAlignment.CENTER, spacing=12)
    
    credits_text = ft.Text(
        value="تم إعداده من قبل مصطفى صبرة", 
        size=14, 
        weight=ft.FontWeight.W_500, 
        color="#708090"
    )

    def load_stage():
        if state["current_stage"] >= len(STAGES):
            show_victory_screen()
            return
        current = STAGES[state["current_stage"]]
        stage_text.value = f"المرحلة {state['current_stage'] + 1} / 50"
        score_text.value = f"🪙 النقاط: {state['score']}"
        hint_text.value = f"💡 اللغز: {current['hint']}"
        answer_display.value = ""
        state["selected_letters"] = []
        
        shuffled_letters = list(current["letters"])
        all_arabic_letters = ["أ", "ب", "ت", "ث", "ج", "ح", "خ", "د", "ذ", "ر", "ز", "س", "ش", "ص", "ض", "ط", "ظ", "ع", "غ", "ف", "ق", "ك", "ل", "م", "ن", "هـ", "و", "ي", "ة"]
        
        import random
        extra_letters = []
        while len(extra_letters) < 3:
            random_char = random.choice(all_arabic_letters)
            if random_char not in shuffled_letters and random_char not in extra_letters:
                extra_letters.append(random_char)
                
        shuffled_letters.extend(extra_letters)
        random.shuffle(shuffled_letters)
        build_letter_buttons(shuffled_letters)
        page.update()

    def build_letter_buttons(letters_list):
        letters_row.controls.clear()
        for letter in letters_list:
            def on_click(e, l=letter):
                state["selected_letters"].append(l)
                answer_display.value = "".join(state["selected_letters"])
                e.control.disabled = True  
                page.update()
                check_answer()
            
            btn = ft.Container(
                content=ft.Text(letter, size=24, weight=ft.FontWeight.BOLD, color="#ffffff"), 
                alignment=ft.Alignment(0, 0), 
                width=60, 
                height=60, 
                gradient=ft.LinearGradient(
                    colors=["#1e293b", "#0f172a"],
                    begin=ft.Alignment(0, -1),
                    end=ft.Alignment(0, 1)
                ),
                border_radius=15, 
                ink=True, 
                on_click=on_click
            )
            letters_row.controls.append(btn)

    def check_answer():
        current = STAGES[state["current_stage"]]
        current_guess = "".join(state["selected_letters"])
        if current_guess == current["answer"]:
            state["score"] += 10
            score_text.value = f"🪙 النقاط: {state['score']}"
            answer_display.color = "#4ade80" 
            page.update()
            import time
            time.sleep(1)
            state["current_stage"] += 1
            if state["current_stage"] < len(STAGES):
                answer_display.color = "#00fff5"
                load_stage()
            else:
                show_victory_screen()

    def use_hint(e):
        current = STAGES[state["current_stage"]]
        correct_answer = current["answer"]
        if state["score"] >= 5:
            current_len = len(state["selected_letters"])
            if current_len < len(correct_answer):
                next_correct_letter = correct_answer[current_len]
                state["selected_letters"].append(next_correct_letter)
                answer_display.value = "".join(state["selected_letters"])
                state["score"] -= 5
                score_text.value = f"🪙 النقاط: {state['score']}"
                page.update()
                check_answer()

    def reset_stage(e):
        load_stage()

    def restart_entire_game(e):
        state["current_stage"] = 0
        state["score"] = 50
        page.controls.clear()
        page.add(header_title, game_card, ft.Container(height=10), credits_text)
        load_stage()

    def show_victory_screen():
        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Text("🎉 مبروك الفوز العظيم! 🎉", size=36, weight=ft.FontWeight.BOLD, color="#4ade80"), 
                    ft.Text("لقد قمت بتقفيل جميع مراحل اللعبة الـ 50 بنجاح!", size=18, color="#ffffff"), 
                    ft.Text(f"مجموع نقاطك النهائي: {state['score']}", size=24, color="#00fff5"), 
                    ft.Container(height=15), 
                    ft.ElevatedButton("🔄 العب من جديد", color="#ffffff", bgcolor="#ef4444", on_click=restart_entire_game)
                ], 
                alignment=ft.MainAxisAlignment.CENTER, 
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )
        page.update()

    header_title = ft.Row(
        [
            ft.Icon(ft.Icons.LIGHTBULB_OUTLINE, color="#38bdf8", size=32),
            ft.Text(value="لعبة شغل عقلك - مصطفى صبرة", size=26, weight=ft.FontWeight.BOLD, color="#ffffff"),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    game_card = ft.Container(
        content=ft.Column(
            [
                ft.Container(content=stage_text, bgcolor="#1e293b", padding=15, border_radius=10),
                score_text,
                ft.Divider(color="#334155", height=20),
                hint_text,
                ft.Container(height=15),
                answer_display,
                ft.Container(height=15),
                letters_row,
                ft.Container(height=20),
                ft.Row(
                    [
                        ft.ElevatedButton("💡 تلميح (-5 نقاط)", on_click=use_hint, bgcolor="#991b1b", color="#ffffff"),
                        ft.ElevatedButton("🔄 إعادة المحاولة", on_click=reset_stage, bgcolor="#1e3a8a", color="#ffffff"),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=30, 
        gradient=ft.LinearGradient(
            colors=["#111827", "#0f172a"],
            begin=ft.Alignment(0, -1),
            end=ft.Alignment(0, 1)
        ),
        border_radius=25,
        width=520,
    )

    page.add(header_title, ft.Container(height=15), game_card, ft.Container(height=20), credits_text)
    load_stage()

if __name__ == "__main__":
    ft.app(target=main)
