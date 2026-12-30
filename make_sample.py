"""Create sample_manual.pdf, a made-up appliance manual for testing."""
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate

PAGES = [
    ("Introduction", "The BrewMate 300 is a filter coffee maker for home use. Read this manual before first use and keep it for later. The box contains the machine, a glass carafe, a measuring scoop, a reusable mesh filter and a power cord. If any item is missing, contact the shop where you bought it."),
    ("Specifications", "The water tank holds 1.25 litres. The heating element is rated at 900 watts. The machine runs on 220 to 240 volts at 50 hertz. It weighs 2.4 kilograms. The power cord is 80 centimetres long. The carafe is made of borosilicate glass."),
    ("Before first use", "Wash the carafe, lid and filter in warm soapy water. Place the machine on a flat, dry surface at least 10 centimetres from the wall. Fill the tank with clean water and run 2 full cycles without coffee to flush the pipes. Discard that water."),
    ("Brewing coffee", "Use one level scoop of medium-ground coffee for each cup. A scoop holds 7 grams. Fill the tank with cold water, close the lid and press the power button. A full carafe takes about 8 minutes to brew. You can pause pouring for up to 30 seconds by removing the carafe."),
    ("Keep warm and auto off", "After brewing, the warming plate keeps the coffee hot. The machine switches itself off after 40 minutes to save energy. Do not place an empty carafe on the hot plate, because the glass may crack. Coffee tastes best within half an hour."),
    ("Cleaning", "Unplug the machine and let it cool before cleaning. Wipe the outside with a damp cloth. Never immerse the base in water. The carafe and mesh filter may go on the top rack of a dishwasher. Empty the filter after each use."),
    ("Descaling", "Limescale slows brewing. Descale every 3 months, or monthly in hard water areas. Mix one part white vinegar with two parts water, fill the tank and run half a cycle. Wait 15 minutes, finish the cycle, then run 3 cycles with clean water."),
    ("Troubleshooting and warranty", "If the light blinks red, the tank is empty or the lid is open. If coffee overflows, the grind is too fine. If there is no power, check the fuse and the socket. The warranty lasts 2 years from purchase and does not cover damage from limescale."),
]

styles = getSampleStyleSheet()


def decorate(canvas, doc):
    canvas.drawString(72, 800, "BrewMate 300 User Manual")
    canvas.drawCentredString(297, 40, str(doc.page))


story = []
for title, body in PAGES:
    story += [Paragraph(title, styles["Heading1"]), Paragraph(body, styles["BodyText"]), PageBreak()]
SimpleDocTemplate("sample_manual.pdf").build(story, onFirstPage=decorate, onLaterPages=decorate)
print("Wrote sample_manual.pdf")
