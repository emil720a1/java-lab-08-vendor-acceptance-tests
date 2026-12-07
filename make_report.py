from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfgen.canvas import Canvas
from pathlib import Path

OUT = Path('ЛР_8_Бондаренко.pdf')
font='/System/Library/Fonts/Supplemental/Arial.ttf'
bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
pdfmetrics.registerFont(TTFont('Arial',font)); pdfmetrics.registerFont(TTFont('Arial-Bold',bold))
ink=colors.HexColor('#222222'); gray=colors.HexColor('#666666'); line=colors.HexColor('#B8B8B8'); pale=colors.HexColor('#F0F0F0'); white=colors.white
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyUA',fontName='Arial',fontSize=9.4,leading=13.4,textColor=ink,spaceAfter=6))
styles.add(ParagraphStyle(name='SmallUA',fontName='Arial',fontSize=8.1,leading=10.5,textColor=ink))
styles.add(ParagraphStyle(name='TitleUA',fontName='Arial-Bold',fontSize=22,leading=27,alignment=TA_CENTER,textColor=ink,spaceAfter=12))
styles.add(ParagraphStyle(name='SubUA',fontName='Arial',fontSize=13,leading=18,alignment=TA_CENTER,textColor=gray))
styles.add(ParagraphStyle(name='H1UA',fontName='Arial-Bold',fontSize=15,leading=19,textColor=ink,spaceBefore=4,spaceAfter=9))
styles.add(ParagraphStyle(name='H2UA',fontName='Arial-Bold',fontSize=10.5,leading=14,textColor=ink,spaceBefore=7,spaceAfter=4))
styles.add(ParagraphStyle(name='CoverUA',fontName='Arial',fontSize=11,leading=17,textColor=ink))
styles.add(ParagraphStyle(name='CenterSmall',fontName='Arial',fontSize=8.2,leading=11,alignment=TA_CENTER,textColor=gray))
P=lambda txt,style='BodyUA': Paragraph(txt,styles[style])
def footer(canvas,doc):
    canvas.saveState(); w,h=A4
    canvas.setStrokeColor(line); canvas.setLineWidth(.5); canvas.line(20*mm,15*mm,w-20*mm,15*mm)
    canvas.setFont('Arial',8); canvas.setFillColor(gray)
    canvas.drawString(20*mm,10.5*mm,'Лабораторна робота № 8 | Варіант 4')
    canvas.drawRightString(w-20*mm,10.5*mm,str(doc.page))
    canvas.restoreState()
def table(data,widths,fs=8.1, repeat=1):
    t=Table(data,colWidths=widths,repeatRows=repeat,hAlign='LEFT')
    t.setStyle(TableStyle([
      ('FONTNAME',(0,0),(-1,-1),'Arial'),('FONTSIZE',(0,0),(-1,-1),fs),('LEADING',(0,0),(-1,-1),10.5),
      ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E4E4E4')),('TEXTCOLOR',(0,0),(-1,-1),ink),
      ('GRID',(0,0),(-1,-1),.45,line),('VALIGN',(0,0),(-1,-1),'TOP'),
      ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
    ])); return t
story=[]
story += [Spacer(1,28*mm),P('ДЕРЖАВНИЙ УНІВЕРСИТЕТ<br/>ІНФОРМАЦІЙНО-КОМУНІКАЦІЙНИХ ТЕХНОЛОГІЙ','CenterSmall'),Spacer(1,32*mm),P('ЗВІТ','TitleUA'),P('до лабораторної роботи № 8','SubUA'),Spacer(1,5*mm),P('Тема 8. Модульне тестування та керування залежностями:<br/>приймальне тестування модуля підрядника','SubUA'),Spacer(1,30*mm)]
cover=Table([[P('<b>Виконав:</b> Бондаренко Олег Вікторович<br/><b>Група:</b> ТЦР-31<br/><b>Варіант:</b> 4','CoverUA'),P('<b>Перевірив:</b> Ніщеменко Дмитро Олександрович','CoverUA')]],colWidths=[82*mm,82*mm])
cover.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),8)]));story += [cover,Spacer(1,22*mm),P('Київ — 2026','CenterSmall'),PageBreak()]
story += [P('1. Мета та завдання','H1UA'),P('Мета роботи — перевірити шість наданих збірок модуля підрядника як «чорну скриньку», використовуючи лише специфікацію варіанта 4 та публічний API. Необхідно визначити збірку, що відповідає вимогам, а для інших зафіксувати відтворювані порушення.'),P('2. Вимоги варіанта 4','H1UA')]
req=[['Правило','Очікувана поведінка'],['Межа однієї операції','Сума > 0 і ≤ 20 000 грн.'],['Денний ліміт','Сума сьогоднішніх переказів разом із новим переказом ≤ 50 000 грн.'],['Дата обліку','Враховуються лише операції поточної календарної дати Europe/Kyiv.'],['Некоректні дані','Сума ≤ 0 або відсутній список історії спричиняють IllegalArgumentException.']]
story.append(table([[P(str(c),'SmallUA') for c in row] for row in req],[48*mm,116*mm]))
story += [P('3. Підхід до тестування','H1UA'),P('Тести взаємодіють із Vendor.build(buildNumber, clock) і перевіряють лише видимий результат методу allowed(amount, history). Код збірок не декомпілювався й не аналізувався. Для відтворюваності використано Clock.fixed із часовою зоною Europe/Kyiv. Момент годинника — 04.02.2001, 00:15 за Києвом; набір історії для перевірки межі дня містить записи попередньої київської дати, що відповідають 23:59:59 03.02.2001. Це також перевіряє перехід через опівніч UTC.'),P('Набір перевірок','H2UA')]
tests=[['№','Перевірка','Дані та очікування'],['1','Мала додатна сума','0,01 грн, історія порожня → true'],['2','Нульова сума','0 грн → IllegalArgumentException'],['3','Від’ємна сума','−0,01 грн → IllegalArgumentException'],['4','Відсутня історія','null → IllegalArgumentException'],['5','Точна межа операції','20 000 грн, історія порожня → true'],['6','Понад межу операції','20 000,01 грн, історія порожня → false'],['7','Точна денна межа','15 000 + 15 000 сьогодні; новий 20 000 → true'],['8','Перевищення денного ліміту','15 000 + 15 000,01 сьогодні; новий 20 000 → false'],['9','Відкидання попереднього дня','40 001 грн учора; новий 10 001 → true']]
story.append(table([[P(str(c),'SmallUA') for c in row] for row in tests],[10*mm,50*mm,104*mm],7.8))
story += [PageBreak(),P('4. Результати виконання','H1UA'),P('Для кожної збірки виконано однаковий набір із дев’яти тестів командою mvn test -Dbuild=N. Збірка вважається прийнятою лише за умови проходження всіх перевірок.')]
results=[['Збірка','Пройшло','Не пройшло','Рішення'],['1','7','2','Відхилити'],['2','7','2','Відхилити'],['3','8','1','Відхилити'],['4','7','2','Відхилити'],['5','9','0','Прийняти'],['6','8','1','Відхилити']]
story.append(table([[P(str(c),'SmallUA') for c in row] for row in results],[27*mm,30*mm,35*mm,72*mm]))
story += [Spacer(1,5*mm),P('5. Виявлені дефекти','H1UA'),P('Нижче наведено фактичну поведінку, зафіксовану JUnit. Числові значення та очікування відповідають перевіркам з розділу 3.')]
defects=[
('D-01 | Збірка 1 — відхилення точних верхніх меж','Тести: acceptsTransferAtPerTransferLimit; acceptsDailyTotalExactlyAtLimit.','Кроки: викликати allowed(20000.0, []) та allowed(20000.0, [15000.0 сьогодні, 15000.0 сьогодні]). Очікувано: true в обох випадках, оскільки межі включні. Фактично: false в обох випадках. Порушено вимоги ≤ 20 000 і ≤ 50 000 грн.'),
('D-02 | Збірка 2 — неправильний денний підсумок','Тести: rejectsDailyTotalAboveLimit; ignoresTransfersFromPreviousKyivDateAcrossUtcMidnight.','Кроки: (а) сьогоднішня історія 15 000 + 15 000,01, новий 20 000; (б) учорашня за Києвом історія 20 000 + 20 000 + 1, новий 10 001. Очікувано: false для (а), true для (б). Фактично: true для (а), false для (б). Порушено денний ліміт і правило ігнорування попередньої дати.'),
('D-03 | Збірка 3 — пропускає перевищення денного ліміту','Тест: rejectsDailyTotalAboveLimit.','Кроки: передати сьогоднішні перекази 15 000 і 15 000,01 та новий переказ 20 000. Очікувано: false, загалом 50 000,01 грн. Фактично: true. Порушено обмеження загальної суми за день.'),
('D-04 | Збірка 4 — не відхиляє непозитивну суму','Тести: rejectsZeroAmount; rejectsNegativeAmount.','Кроки: викликати allowed(0.0, []) і allowed(−0.01, []). Очікувано: IllegalArgumentException. Фактично: виняток не виник в обох випадках. Порушено правило валідації суми.'),
('D-05 | Збірка 6 — враховує операції попередньої київської дати','Тест: ignoresTransfersFromPreviousKyivDateAcrossUtcMidnight.','Кроки: встановити час 04.02.2001 00:15 Europe/Kyiv; передати три записи 03.02.2001 о 23:59:59 за Києвом на суму 20 000, 20 000 і 1 грн; перевірити новий переказ 10 001 грн. Очікувано: true, оскільки попередня дата не враховується. Фактично: false. Порушено календарне групування за Europe/Kyiv.')]
for title,test,body in defects:
    story.append(KeepTogether([P(title,'H2UA'),P(test,'SmallUA'),P(body,'SmallUA'),Spacer(1,2*mm)]))
story += [PageBreak(),P('6. Рекомендація та висновок','H1UA'),P('<b>Рекомендовано прийняти збірку 5.</b> Вона пройшла всі 9 тестів із 9, зокрема перевірки точних меж, перевищення обмежень, некоректних вхідних даних і зміни календарної дати в часовій зоні Києва. Інші збірки відхиляються через відтворювані невідповідності специфікації.'),P('У роботі реалізовано параметризований запуск кандидата через Maven-властивість build, використано JUnit 5 та зафіксований Clock. Тестові значення підібрано з урахуванням меж 20 000 і 50 000 грн та дня переходу, тому перевірки незалежні від поточного часу комп’ютера. Загальний результат: специфікації відповідає лише збірка 5.'),P('Команди відтворення','H2UA'),P('mvn install:install-file -Dfile=vendor/v4-vendor.jar -DgroupId=ua.vendor -DartifactId=vendor -Dversion=1.0 -Dpackaging=jar<br/>mvn test -Dbuild=5','SmallUA'),P('Додаток. Склад проєкту','H2UA'),P('Вихідний JUnit-набір: src/test/java/ua/edu/duikt/lab8/TransferLimitsAcceptanceTest.java. Повні логи запусків шести кандидатів збережено в каталозі evidence/. README.md містить англомовний опис, інструкції встановлення JAR та запуску тестів.','SmallUA')]
doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=23*mm,leftMargin=23*mm,topMargin=20*mm,bottomMargin=22*mm,title='Лабораторна робота № 8 — Варіант 4',author='Бондаренко Олег Вікторович')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT.resolve())
