"""Editable family handout. Run from work/A2 using the README command."""
from reportlab import rl_config
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas

rl_config.useA85 = False
pdf = Canvas("photo-choices.pdf", pagesize=A4, invariant=True)
pdf.setTitle("Photo choices at school and childcare")
pdf.setAuthor("Kids Before Clicks Australia")
width, height = A4
ink, teal = "#142C3B", "#006458"
left, right = 44, width - 44
y = height - 48


def write(text, size=13, leading=19, bold=False, colour=ink, indent=0):
    global y
    font = "Helvetica-Bold" if bold else "Helvetica"
    pdf.setFont(font, size)
    pdf.setFillColor(colour)
    for line in simpleSplit(text, font, size, right - left - indent):
        pdf.drawString(left + indent, y, line)
        y -= leading


def message(title, text):
    global y
    y -= 17
    top = y + 12
    write(title, 16, 24, True, teal, 15)
    write("“" + text + "”", indent=15)
    pdf.setLineWidth(3)
    pdf.setStrokeColor(teal)
    pdf.line(left + 2, top, left + 2, y + 13)


write("KIDS BEFORE CLICKS AUSTRALIA     /     FAMILIES IN WA", 10, 38, True, teal)
write("Photo choices at school and childcare", 26, 29, True)
write("Your child has built a bridge with friends. You’d love to hear how they did it. Who else will see the photo if you tick ‘yes’?")
y -= 6
write("If there’s only one box, ask what it covers before you sign. Pick a message below and send it privately to the teacher or director. Ask how to record it on their form.")

message("A private update for our family",
        "We’re happy for staff to take a photo of our child for a private update to our family account. Please leave them out of group shots, posts to other families, newsletters, websites, social media and advertising. If you can’t limit who sees it, please send us a short note instead.")

message("No photos or videos",
        "Please don’t take, upload or share photos or videos of our child, even in the background. We’d love a written update. If you need an image for a particular record, please explain why, who can see it and how long you’ll keep it.")

message("Add this before a visitor or class photo day",
        "Please keep our child in the activity. Could you photograph just what they made afterwards? How will relief staff and visiting photographers know our choices? Please check with our child too and stop if they say no or turn away.")

y -= 19
write("Ask for a reply", 16, 22, True)
write("“Could you confirm what you’ve recorded, when it starts and who to contact if we change our minds?” Keep the reply. Each school or service may offer different options.")

y -= 19
write("Already shared?", 16, 22, True)
write("Safety concern? Call the office now and ask for urgent removal.", 13, 19, True)
write("Give the principal or director the date and link privately. Avoid forwarding the image.")
y -= 5
write("“Please take the post down, check where else it went and tell me what you’ve removed. Can you update our choices and explain what happens to any copies that remain?”")
y -= 5
write("Still concerned? Ask for the privacy complaints process.")

print("Space above footer (pt)", round(y - 62))
assert y >= 62
pdf.setLineWidth(1)
pdf.line(left, 62, right, 62)
y = 44
url = "kidsbeforeclicks.au/school-photo-consent/"
write(url, 11, 14, True, teal)
pdf.linkURL("https://" + url, (left, 40, left + 227, 56))
pdf.drawRightString(right, 44, "Family guide   /   December 2026")
pdf.save()
