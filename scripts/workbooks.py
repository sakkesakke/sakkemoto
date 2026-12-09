#!/usr/bin/env python3
"""Optional editorial tool: regenerate the committed printable PDFs with reportlab.
The website build copies these files; its runtime does not require reportlab.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
FONT_DIR=Path("/usr/share/fonts/truetype/dejavu")
for name, filename in [("WorkbookSans","DejaVuSans.ttf"),("WorkbookBold","DejaVuSans-Bold.ttf"),("WorkbookSerif","DejaVuSerif.ttf")]:
 pdfmetrics.registerFont(TTFont(name,str(FONT_DIR/filename)))
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'downloads';OUT.mkdir(exist_ok=True)
W,H=595.276,841.89
INK=HexColor('#14271e');GREEN=HexColor('#2d6348');MUTED=HexColor('#526055');LINE=HexColor('#d7dfd4');PALE=HexColor('#eff4ec')
BODY=ParagraphStyle('Body',fontName='WorkbookSans',fontSize=12,leading=18,textColor=INK,alignment=TA_LEFT)
SMALL=ParagraphStyle('Small',parent=BODY,fontSize=10,leading=15,textColor=MUTED)
class Workbook:
 def __init__(self,name,title):
  self.c=canvas.Canvas(str(OUT/name),pagesize=(W,H));self.c.setTitle(title);self.c.setAuthor('Sakkemoto');self.n=0
 def page(self,kicker,title,deck):
  if self.n:self.c.showPage()
  self.n+=1;self.y=H-111;c=self.c
  c.setFillColor(GREEN);c.setFont('WorkbookBold',17);c.drawString(50,H-49,'sakkemoto.')
  c.setFillColor(MUTED);c.setFont('WorkbookSans',9);c.drawRightString(W-50,H-47,'PRINTABLE WORKBOOK | DECEMBER 2026')
  c.setStrokeColor(LINE);c.line(50,H-67,W-50,H-67)
  c.setFillColor(GREEN);c.setFont('WorkbookBold',10);c.drawString(50,self.y,kicker.upper());self.y-=38
  c.setFillColor(INK);c.setFont('WorkbookSerif',29);c.drawString(50,self.y,title);self.y-=29
  self.para(deck);self.y-=8
  c.setStrokeColor(LINE);c.line(50,54,W-50,54);c.setFillColor(MUTED);c.setFont('WorkbookSans',9)
  c.drawString(50,37,'General education. Examples are illustrative; no outcomes are promised.')
  c.drawRightString(W-50,37,str(self.n))
 def para(self,text,small=False):
  p=Paragraph(text,SMALL if small else BODY);_,h=p.wrap(W-100,1000)
  assert self.y-h>65,('Page overflow',self.n,self.y,h)
  p.drawOn(self.c,50,self.y-h);self.y-=h+12
 def heading(self,text):
  self.y-=8;self.c.setFillColor(GREEN);self.c.setFont('WorkbookBold',13);self.c.drawString(50,self.y,text);self.y-=13
 def table(self,headers,rows,widths=None):
  widths=widths or [(W-100)/len(headers)]*len(headers);rh=31;x=50;c=self.c
  for i,row in enumerate([headers]+rows):
   c.setFillColor(PALE if i==0 else HexColor('#ffffff'));c.rect(50,self.y-rh,W-100,rh,fill=1,stroke=0)
   c.setStrokeColor(LINE);c.line(50,self.y-rh,W-50,self.y-rh);x=50
   for val,w in zip(row,widths):
    p=Paragraph(str(val),SMALL);_,h=p.wrap(w-14,rh-4);assert h<=rh-4,(val,h)
    p.drawOn(c,x+7,self.y-8-h);x+=w
   self.y-=rh
  self.y-=16
 def lines(self,label,count=2):
  self.heading(label);self.y-=10
  for _ in range(count):self.c.setStrokeColor(LINE);self.c.line(50,self.y,W-50,self.y);self.y-=29
  self.y-=5
 def save(self):self.c.save()

m=Workbook('clearer-money-plan.pdf','A Clearer Money Plan - Sakkemoto')
m.page('Plan the month','A clearer money plan','Use one currency and one period. Mark every amount as confirmed, estimated or still missing. Keep account identifiers and passwords out of this workbook.')
m.heading('An illustrative plan');m.para('Income of 2,000 units minus essential costs of 1,600, flexible costs of 180 and planned savings of 120 leaves 100 unassigned. An omitted 80-unit renewal would reduce that to 20. These amounts are examples, not suggested targets.')
m.table(['Your month: __________','Planned amount','Confirmed / estimate'],[['Income','',''],['Essential costs','',''],['Flexible costs','',''],['Planned savings','',''],['Unassigned balance','','']],[220,115,W-435])
m.para('Unassigned balance = income - essential costs - flexible costs - planned savings. Check what the plan excludes. A positive result does not show that every bill can be paid on its due date.',small=True)
m.lines('One missing or uncertain amount to check',2)
m.lines('Month, currency and next review date',1)
m.page('Check the dates','Enough money, at the right time?','A monthly total can hide a difficult day. List actual dates and distinguish money received from payments that are only expected.')
m.heading('An illustrative timing gap');m.para('Start Monday with 100 units. A bill of 150 is due Tuesday, while 300 of income is expected Friday. The whole-week calculation ends at 250, but Tuesday has a 50-unit gap. This is a timing example, not advice to borrow or miss a payment.')
m.table(['Date','Money arriving','Costs due','Running balance'],[['Start','','',''],['','','',''],['','','',''],['','','',''],['','','',''],['','','','']],[95,120,120,W-435])
m.para('For each row: previous balance + money arriving - costs due. Identify estimates. A note in your own calendar does not change a payment agreement. If costs cannot be covered, seek suitable local support.',small=True)
m.lines('The date or amount that needs clarification',2)
m.page('Choose a manageable next step','One milestone and one review','This page uses equal contributions and assumes no interest, withdrawals, fees or price changes. It does not choose a financial product or assess suitability.')
m.heading('An illustrative milestone');m.para('Target: 120 units. Already reserved: 30. Remaining: 90. At 15 per contribution, six contributions are needed under the stated assumptions. Missing a contribution changes the timeline.')
m.table(['Milestone input','Your figure'],[['Purpose and target amount',''],['Already reserved',''],['Remaining amount',''],['Contribution amount',''],['Number of contributions','']],[285,W-385])
m.lines('What changed since the last review?',2)
m.lines('One practical next action',1)
m.para('Further reading: Consumer.gov, Making a Budget:<br/>https://consumer.gov/your-money/making-budget<br/>CFPB, Creating a Cash Flow Budget:<br/>https://files.consumerfinance.gov/f/documents/cfpb_creating-cash-flow-budget_tool_2021-08.pdf',small=True)
m.save()

b=Workbook('small-offer-workbook.pdf','A Small Offer Worth Testing - Sakkemoto')
b.page('Define the work','A small offer worth testing','Start with one problem and one deliverable. Use invented information for a practice sample and label it as a demonstration. This workbook does not promise demand or income.')
b.para('Illustrative offer: turn a cafe\'s supplied menu text into one print-ready page. The customer supplies the approved wording and prices. Delivery includes one PDF and one agreed revision. This is a fictional exercise, not client work.')
b.lines('Who is the intended customer?',2)
b.lines('What specific problem does the offer address?',2)
b.lines('What exactly will be delivered?',2)
b.lines('What must the customer supply?',1)
b.page('Count the whole task','Time and costs behind the price','Preparation, messages, checking and revisions are part of delivery. Keep quoted work, issued invoices and received payments separate.')
b.para('Imagine a service price of 120 units and direct delivery costs of 20. The difference is 100 before other costs and obligations. Five hours of work does not make that difference a verified hourly profit. These are invented amounts.')
b.table(['Activity','Estimated time','Actual time'],[['Preparation','',''],['Customer communication','',''],['Production','',''],['Checking and revisions','',''],['Administration','','']],[245,125,W-470])
b.table(['Direct expense','Estimate / confirmed','Amount'],[['','',''],['','',''],['','','']],[245,125,W-470])
b.lines('What the estimate excludes',1)
b.page('Run a bounded trial','Learn before expanding','Choose a limited question, a realistic time allowance and a spending limit that does not depend on future sales. Check actual permissions and relevant local requirements before paid work.')
b.lines('What should the trial help you learn?',2)
b.lines('Time and spending limits',1)
b.lines('What happened? Record observations, not promises.',2)
b.lines('Keep, change or stop - and why?',2)
b.para('Before sharing a sample: check that you may use the material, that factual claims match the brief, that no confidential information is included and that fictional work is labelled. A compliment is not a confirmed order. More context: https://sakkemoto.com/home-businesses/ and https://sakkemoto.com/project-online-success/',small=True)
b.save()
print('Created two original three-page printable workbooks')

