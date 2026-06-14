"""
Generates 7 realistic sample Indian legal documents in ./sample_documents/
"""

import os
from datetime import date, timedelta

OUT = os.path.join(os.path.dirname(__file__), "sample_documents")
os.makedirs(OUT, exist_ok=True)


# ──────────────────────────────────────────────────────────────────────────────
# 1. nda.pdf  (reportlab)
# ──────────────────────────────────────────────────────────────────────────────
def make_nda():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

    path = os.path.join(OUT, "nda.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=2.5*cm, rightMargin=2.5*cm,
                            topMargin=2.5*cm, bottomMargin=2.5*cm)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("Title2", parent=styles["Heading1"],
                                 alignment=TA_CENTER, fontSize=14, spaceAfter=6)
    sub_style   = ParagraphStyle("Sub",    parent=styles["Normal"],
                                 alignment=TA_CENTER, fontSize=10, spaceAfter=12)
    body_style  = ParagraphStyle("Body",   parent=styles["Normal"],
                                 alignment=TA_JUSTIFY, fontSize=10,
                                 leading=15, spaceAfter=10)
    clause_style = ParagraphStyle("Clause", parent=body_style,
                                  leftIndent=20)

    story = []

    story.append(Paragraph("NON-DISCLOSURE AGREEMENT", title_style))
    story.append(Paragraph("(Strictly Confidential)", sub_style))
    story.append(HRFlowable(width="100%", thickness=1))
    story.append(Spacer(1, 0.4*cm))

    story.append(Paragraph(
        "This Non-Disclosure Agreement (<b>\"Agreement\"</b>) is entered into as of "
        "<b>15th January 2024</b> (<b>\"Effective Date\"</b>) by and between:", body_style))

    story.append(Paragraph(
        "<b>TechSolutions Pvt. Ltd.</b>, a company incorporated under the Companies Act, 2013, "
        "having its registered office at 42, Koramangala Industrial Layout, Bengaluru – 560034, "
        "Karnataka, India, represented by its Director, Mr. Vikram Anand "
        "(hereinafter referred to as the <b>\"Disclosing Party\"</b>); <b>AND</b>", body_style))

    story.append(Paragraph(
        "<b>Mr. Rajesh Kumar Sharma</b>, son of Mr. Suresh Sharma, residing at Flat No. 5B, "
        "Mylapore Residency, Chennai – 600004, Tamil Nadu, India "
        "(hereinafter referred to as the <b>\"Receiving Party\"</b>).", body_style))

    story.append(Paragraph(
        "The Disclosing Party and the Receiving Party are hereinafter collectively referred to "
        "as the <b>\"Parties\"</b> and individually as a <b>\"Party\"</b>.", body_style))

    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("RECITALS", ParagraphStyle("Recital", parent=styles["Heading2"],
                                                       fontSize=11)))

    story.append(Paragraph(
        "WHEREAS, the Disclosing Party is engaged in the business of software development, "
        "IT consulting, and technology product development; and WHEREAS, in connection with "
        "evaluating a potential business relationship between the Parties relating to a "
        "software development engagement (the <b>\"Purpose\"</b>), the Disclosing Party may "
        "disclose to the Receiving Party certain confidential and proprietary information; "
        "and WHEREAS, the Parties desire to protect such confidential information from "
        "unauthorised disclosure;", body_style))

    story.append(Paragraph(
        "NOW, THEREFORE, in consideration of the mutual covenants and agreements contained "
        "herein, and for other good and valuable consideration, the receipt and sufficiency "
        "of which are hereby acknowledged, the Parties agree as follows:", body_style))

    clauses = [
        ("1. DEFINITIONS",
         "<b>\"Confidential Information\"</b> means any and all technical, commercial, "
         "financial, operational, or other information disclosed by the Disclosing Party "
         "to the Receiving Party, whether in writing, orally, electronically, or by any "
         "other means, and whether or not marked as confidential, including but not limited "
         "to trade secrets, source code, algorithms, business plans, client lists, pricing "
         "strategies, product roadmaps, and any other proprietary data."),

        ("2. OBLIGATIONS OF THE RECEIVING PARTY",
         "The Receiving Party agrees to: (a) hold all Confidential Information in strict "
         "confidence and not disclose it to any third party without the prior written consent "
         "of the Disclosing Party; (b) use the Confidential Information solely for the Purpose "
         "described herein; (c) protect the Confidential Information using at least the same "
         "degree of care it uses to protect its own confidential information, but in no event "
         "less than reasonable care; (d) limit access to Confidential Information to those "
         "employees, consultants, or advisors who have a legitimate need to know and who are "
         "bound by confidentiality obligations no less restrictive than those set forth herein."),

        ("3. CONFIDENTIALITY PERIOD",
         "The obligations of confidentiality set forth in this Agreement shall commence on "
         "the Effective Date and shall continue for a period of <b>two (2) years</b> "
         "therefrom, i.e., until 14th January 2026. Notwithstanding the foregoing, "
         "obligations with respect to trade secrets shall continue for so long as such "
         "information remains a trade secret under applicable law."),

        ("4. EXCLUSIONS",
         "The obligations of confidentiality shall not apply to information that: "
         "(a) is or becomes publicly known through no breach of this Agreement; "
         "(b) was rightfully known to the Receiving Party before disclosure; "
         "(c) is independently developed by the Receiving Party without use of the "
         "Confidential Information; or (d) is required to be disclosed by law, court order, "
         "or a governmental authority, provided that the Receiving Party gives prompt written "
         "notice to the Disclosing Party and cooperates to seek a protective order."),

        ("5. INTELLECTUAL PROPERTY",
         "Nothing in this Agreement grants the Receiving Party any licence, right, title, "
         "or interest in any Confidential Information or any intellectual property of the "
         "Disclosing Party. All Confidential Information shall remain the exclusive property "
         "of the Disclosing Party."),

        ("6. RETURN OF INFORMATION",
         "Upon written request by the Disclosing Party, or upon termination of discussions "
         "between the Parties, the Receiving Party shall promptly return or destroy all "
         "Confidential Information and any copies thereof, and certify such destruction in "
         "writing."),

        ("7. GOVERNING LAW",
         "This Agreement shall be governed by and construed in accordance with the laws of "
         "India, including the provisions of the Indian Contract Act, 1872. The Parties "
         "hereby submit to the exclusive jurisdiction of the courts located at "
         "<b>Bengaluru, Karnataka</b> for resolution of any disputes arising under or "
         "in connection with this Agreement."),

        ("8. REMEDIES",
         "The Receiving Party acknowledges that any breach of this Agreement may cause "
         "irreparable harm to the Disclosing Party for which monetary damages may be an "
         "inadequate remedy, and that the Disclosing Party shall be entitled to seek "
         "equitable relief, including injunction and specific performance, in addition to "
         "all other remedies available at law or in equity."),

        ("9. ENTIRE AGREEMENT",
         "This Agreement constitutes the entire agreement between the Parties with respect "
         "to its subject matter and supersedes all prior negotiations, representations, "
         "or agreements, whether written or oral."),
    ]

    for heading, text in clauses:
        story.append(Paragraph(heading, ParagraphStyle("ClauseHead",
                                parent=styles["Heading3"], fontSize=10, spaceAfter=4)))
        story.append(Paragraph(text, clause_style))

    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("IN WITNESS WHEREOF, the Parties have executed this Agreement "
                            "as of the date first written above.", body_style))

    story.append(Spacer(1, 1*cm))
    sig_text = (
        "<b>For TechSolutions Pvt. Ltd.</b><br/><br/>"
        "Signature: _______________________<br/>"
        "Name: Mr. Vikram Anand<br/>"
        "Designation: Director<br/>"
        "Date: 15-Jan-2024<br/>"
        "Place: Bengaluru"
    )
    story.append(Paragraph(sig_text, body_style))

    story.append(Spacer(1, 0.8*cm))
    sig_text2 = (
        "<b>Mr. Rajesh Kumar Sharma (Receiving Party)</b><br/><br/>"
        "Signature: _______________________<br/>"
        "Name: Mr. Rajesh Kumar Sharma<br/>"
        "Date: 15-Jan-2024<br/>"
        "Place: Chennai"
    )
    story.append(Paragraph(sig_text2, body_style))

    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(
        "<i>Note: This document has not been adjudicated for stamp duty purposes. "
        "Disputes, if any, shall be referred to the jurisdiction of Bengaluru courts. "
        "No arbitration clause has been incorporated herein.</i>",
        ParagraphStyle("Note", parent=body_style, fontSize=8, textColor=(0.5, 0.5, 0.5))))

    doc.build(story)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 2. employment_contract.docx  (python-docx)
# ──────────────────────────────────────────────────────────────────────────────
def make_employment_contract():
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    path = os.path.join(OUT, "employment_contract.docx")
    doc = Document()

    # Margins
    for section in doc.sections:
        section.top_margin    = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin   = Inches(1.2)
        section.right_margin  = Inches(1.2)

    def add_heading(text, level=1):
        h = doc.add_heading(text, level=level)
        h.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = h.runs[0]
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x66)
        return h

    def add_para(text, bold_label=None, justified=True):
        p = doc.add_paragraph()
        if bold_label:
            r = p.add_run(bold_label + " ")
            r.bold = True
        p.add_run(text)
        if justified:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        return p

    # Title
    title = doc.add_heading("EMPLOYMENT CONTRACT", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.size = Pt(16)
    title.runs[0].font.color.rgb = RGBColor(0x00, 0x33, 0x66)

    sub = doc.add_paragraph("Infosys Limited | Confidential")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.runs[0].font.size = Pt(9)
    sub.runs[0].font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    doc.add_paragraph()

    add_para(
        "This Employment Contract (\"Contract\") is entered into as of 01st February 2024 "
        "(\"Commencement Date\") between:",
    )
    add_para(
        "a company incorporated under the Companies Act, 2013, having its registered office "
        "at Electronics City, Hosur Road, Bengaluru – 560100, Karnataka, India, "
        "acting through its authorised representative (hereinafter \"the Company\"); AND",
        bold_label="Infosys Limited,",
    )
    add_para(
        "daughter of Mr. P. K. Menon, residing at 14, Baner Road, Pune – 411045, "
        "Maharashtra, India (hereinafter \"the Employee\").",
        bold_label="Ms. Priya Menon,",
    )

    add_heading("1. POSITION AND DUTIES", level=2)
    add_para(
        "The Company hereby employs the Employee in the capacity of Senior Software Engineer "
        "within the Enterprise Solutions Business Unit. The Employee shall report to the "
        "Engineering Manager and shall be responsible for designing, developing, testing, "
        "and maintaining enterprise-grade software solutions. The Employee's primary place "
        "of work shall be the Company's Pune Development Centre, Hinjewadi Phase II, Pune. "
        "The Company reserves the right to assign the Employee to other locations as business "
        "requirements may necessitate, with reasonable prior notice."
    )

    add_heading("2. TERM OF EMPLOYMENT", level=2)
    add_para(
        "This Contract shall commence on 01st February 2024 and shall continue unless "
        "terminated in accordance with the provisions hereof. The first six (6) months "
        "shall constitute a probationary period during which either Party may terminate "
        "this Contract with fourteen (14) days' written notice."
    )

    add_heading("3. REMUNERATION", level=2)
    add_para(
        "The Employee shall be entitled to a gross annual Cost-to-Company (CTC) of "
        "Rs. 18,00,000 (Rupees Eighteen Lakhs Only), payable in twelve equal monthly "
        "instalments of Rs. 1,50,000 subject to applicable deductions including Provident "
        "Fund (PF) contributions under the Employees' Provident Funds & Miscellaneous "
        "Provisions Act, 1952, Professional Tax as per Maharashtra State Tax on Professions, "
        "Trades, Callings and Employments Act, 1975, and Income Tax as per the Income Tax "
        "Act, 1961. A detailed CTC breakup is set out in Annexure A to this Contract."
    )

    add_heading("4. WORKING HOURS AND LEAVE", level=2)
    add_para(
        "The Employee shall work for a minimum of forty-five (45) hours per week, inclusive "
        "of any overtime as may be required. The Employee shall be entitled to leave as per "
        "the Maharashtra Shops & Establishments Act, 2017, including earned leave, casual "
        "leave, and sick leave. The Company's leave policy is detailed in the Employee "
        "Handbook issued at the time of joining."
    )

    add_heading("5. NOTICE PERIOD", level=2)
    add_para(
        "After completion of the probationary period, either Party may terminate this "
        "Contract by providing ninety (90) days' written notice to the other Party. "
        "The Company reserves the right to pay in lieu of notice. In the event of "
        "serious misconduct, the Company may terminate employment summarily without notice "
        "or payment in lieu thereof."
    )

    add_heading("6. CONFIDENTIALITY", level=2)
    add_para(
        "The Employee shall not, during the term of employment or at any time thereafter, "
        "disclose to any third party or use for personal benefit any trade secret, "
        "proprietary information, or confidential data of the Company or its clients. "
        "This obligation shall survive termination of this Contract."
    )

    add_heading("7. INTELLECTUAL PROPERTY", level=2)
    add_para(
        "All work product, inventions, software code, documentation, and deliverables "
        "created by the Employee in the course of employment shall be the exclusive "
        "property of the Company. The Employee hereby assigns all intellectual property "
        "rights therein to the Company and agrees to execute all necessary documents "
        "to perfect such assignment."
    )

    add_heading("8. CODE OF CONDUCT", level=2)
    add_para(
        "The Employee shall at all times comply with the Company's Code of Business "
        "Conduct and Ethics, Anti-Bribery & Corruption Policy, and all applicable laws "
        "and regulations. Any breach of the Code of Conduct may result in disciplinary "
        "action, up to and including termination of employment."
    )

    add_heading("9. GOVERNING LAW AND JURISDICTION", level=2)
    add_para(
        "This Contract shall be governed by and construed in accordance with the laws "
        "of India, including applicable provisions of the Maharashtra Shops & "
        "Establishments Act. Any disputes arising out of or in connection with this "
        "Contract shall be subject to the exclusive jurisdiction of the courts at "
        "Pune, Maharashtra."
    )

    add_heading("10. MISCELLANEOUS", level=2)
    add_para(
        "This Contract constitutes the entire agreement between the Parties with respect "
        "to the employment of the Employee and supersedes all prior representations, "
        "negotiations, and agreements. Any amendment to this Contract shall be in writing "
        "and signed by both Parties. If any provision of this Contract is found to be "
        "invalid or unenforceable, the remaining provisions shall continue in full force "
        "and effect. [NOTE: No non-compete clause is included herein. The Gratuity Act, "
        "1972 is not referenced in this Contract.]"
    )

    doc.add_paragraph()
    add_para("IN WITNESS WHEREOF the Parties have signed this Contract as of the date first written above.")
    doc.add_paragraph()

    for label, name, desig, date_str in [
        ("For Infosys Limited", "Mr. Rahul Bhatia", "Head – Human Resources, Pune", "01-Feb-2024"),
        ("Ms. Priya Menon (Employee)", "", "", "01-Feb-2024"),
    ]:
        p = doc.add_paragraph()
        p.add_run(label).bold = True
        doc.add_paragraph(f"Signature: _______________________")
        if name:
            doc.add_paragraph(f"Name: {name}")
            doc.add_paragraph(f"Designation: {desig}")
        doc.add_paragraph(f"Date: {date_str}")
        doc.add_paragraph()

    doc.save(path)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 3. vakalatnama.txt  (plain text)
# ──────────────────────────────────────────────────────────────────────────────
def make_vakalatnama():
    path = os.path.join(OUT, "vakalatnama.txt")
    content = """\
================================================================================
                              VAKALATNAMA
          (Authority to Plead and Act on Behalf of the Client)
================================================================================

IN THE HON'BLE HIGH COURT OF JUDICATURE AT BOMBAY

Writ Petition No. WP/4521/2024

IN THE MATTER OF:
    Amit Ramesh Desai
    S/o Ramesh Gopal Desai
    Flat No. 302, Shree Residency,
    Linking Road, Bandra (West),
    Mumbai – 400050, Maharashtra
    (Hereinafter referred to as the "Client" / Petitioner)

                                                    …PETITIONER

VERSUS

    State of Maharashtra & Ors.
                                                    …RESPONDENTS

------------------------------------------------------------------------
                        AUTHORITY (VAKALATNAMA)
------------------------------------------------------------------------

I, AMIT RAMESH DESAI, son of Ramesh Gopal Desai, aged approximately 45 years,
residing at Flat No. 302, Shree Residency, Linking Road, Bandra (West),
Mumbai – 400050, Maharashtra, do hereby appoint, retain, and authorise:

        ADVOCATE SURESH KRISHNASWAMY IYER
        Bar Council Enrolment No.: MH/1234/2010
        Chamber No. 14, High Court Chambers Building,
        Fort, Mumbai – 400032, Maharashtra
        Mobile: +91-98XXXXXXXX
        Email: suresh.iyer@legalchambers.in

(hereinafter referred to as "My Advocate")

to be my Advocate, Pleader, and Authorised Representative in the above-captioned
matter and to appear, plead, and act for me before the Hon'ble High Court of
Judicature at Bombay, and in all proceedings connected therewith, including but
not limited to:

  (a) Filing and presenting all petitions, applications, affidavits, replies,
      rejoinders, written arguments, and any other documents as may be required
      in the above matter;
  (b) Appearing and arguing before the Hon'ble Court on all hearing dates,
      including the scheduled hearing on 25th June 2024, and any subsequent
      dates as may be fixed by the Hon'ble Court;
  (c) Making applications for adjournments, interim relief, or any interlocutory
      orders as deemed necessary in the interest of justice;
  (d) Accepting service of all processes, orders, notices, and other documents
      on my behalf;
  (e) Filing appeals, revisions, or applications arising out of any order or
      judgment passed in the above matter;
  (f) Engaging, briefing, and instructing any Senior Advocate or co-counsel
      as My Advocate deems appropriate;
  (g) Doing all such acts, deeds, and things in relation to this matter as My
      Advocate may consider necessary and expedient.

NATURE OF DISPUTE:
The above writ petition arises from a property dispute concerning immovable
property bearing Survey No. 142/B, CTS No. 789, situated at Versova Village,
Andheri (West), Mumbai – 400061, Maharashtra, admeasuring approximately
1,200 sq. ft. of built-up area. The Petitioner challenges the order dated
15-November-2023 passed by the Revenue Divisional Officer, Mumbai Suburban
District, in Mutation Entry Case No. RDO/MSD/2023/456.

NEXT HEARING DATE: 25th June 2024 before the Hon'ble Division Bench.

UNDERTAKING:
I agree to ratify and confirm all acts done by My Advocate in furtherance of
this authority. I further undertake to pay My Advocate's professional fees and
all out-of-pocket expenses incurred in connection with the conduct of this matter.

REVOCATION:
This Vakalatnama shall remain in force until it is revoked by me in writing
or until the conclusion of all proceedings in the above matter, including any
appeals therefrom.

------------------------------------------------------------------------
                           SIGNATURES
------------------------------------------------------------------------

SIGNATURE OF CLIENT:

Name:          Amit Ramesh Desai
Signature:     _______________________
Date:          12th June 2024
Place:         Mumbai

------------------------------------------------------------------------
ACCEPTED BY ADVOCATE:

Name:          Advocate Suresh Krishnaswamy Iyer
Bar Council No.: MH/1234/2010
Signature:     _______________________
Date:          12th June 2024
Place:         Mumbai

------------------------------------------------------------------------
                        NOTARISATION
------------------------------------------------------------------------

Sworn before me and signed in my presence on this 12th day of June 2024
at Mumbai, Maharashtra.

NOTARY PUBLIC:

Name:          Notary Dilip Sawant
Notary Registration No.: MH-MUM-00234
Seal & Signature: _______________________
Date:          12th June 2024

================================================================================
NOTE: This Vakalatnama is executed on non-judicial stamp paper of appropriate
denomination as required under the Maharashtra Stamp Act, 1958. This document
has been duly attested and notarised in accordance with the Notaries Act, 1952.
================================================================================
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 4. lease_agreement.pptx  (python-pptx)
# ──────────────────────────────────────────────────────────────────────────────
def make_lease_agreement():
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN

    path = os.path.join(OUT, "lease_agreement.pptx")
    prs = Presentation()
    prs.slide_width  = Inches(13.33)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]  # completely blank

    def add_slide_with_content(title_text, body_lines, title_bg=(0, 51, 102)):
        slide = prs.slides.add_slide(blank_layout)
        W = prs.slide_width
        H = prs.slide_height

        # Title bar
        title_box = slide.shapes.add_textbox(Inches(0), Inches(0), W, Inches(1.1))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = title_text
        run.font.size = Pt(20)
        run.font.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        title_box.fill.solid()
        title_box.fill.fore_color.rgb = RGBColor(*title_bg)

        # Body
        body_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.25),
                                            Inches(12.3), Inches(5.8))
        tf2 = body_box.text_frame
        tf2.word_wrap = True
        first = True
        for line in body_lines:
            if first:
                p2 = tf2.paragraphs[0]
                first = False
            else:
                p2 = tf2.add_paragraph()
            if line.startswith("##"):
                run2 = p2.add_run()
                run2.text = line[2:].strip()
                run2.font.bold = True
                run2.font.size = Pt(13)
                run2.font.color.rgb = RGBColor(0, 51, 102)
                p2.space_before = Pt(8)
            elif line == "":
                p2.add_run().text = ""
            else:
                run2 = p2.add_run()
                run2.text = line
                run2.font.size = Pt(10.5)
                run2.font.color.rgb = RGBColor(30, 30, 30)
        return slide

    # Slide 1 – Cover
    slide1 = prs.slides.add_slide(blank_layout)
    W, H = prs.slide_width, prs.slide_height
    bg = slide1.shapes.add_textbox(0, 0, W, H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(0, 51, 102)

    tb = slide1.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11), Inches(5))
    tf = tb.text_frame
    tf.word_wrap = True
    lines_cover = [
        ("RESIDENTIAL LEASE AGREEMENT", 28, True, RGBColor(255, 255, 255)),
        ("", 12, False, RGBColor(255, 255, 255)),
        ("Between", 14, False, RGBColor(200, 220, 255)),
        ("Kavitha Nair (Landlord)  &  Rohit Sharma (Tenant)", 18, True, RGBColor(255, 220, 100)),
        ("", 12, False, RGBColor(255, 255, 255)),
        ("Property: 2BHK Flat, Koramangala 5th Block, Bengaluru – 560095", 13, False, RGBColor(200, 220, 255)),
        ("Lease Period: 01-Mar-2024 to 31-Jan-2025  (11 Months)", 13, False, RGBColor(200, 220, 255)),
        ("Monthly Rent: ₹35,000/-", 13, False, RGBColor(200, 220, 255)),
        ("Stamp Duty Paid | Transfer of Property Act, 1882", 12, False, RGBColor(180, 200, 255)),
    ]
    for i, (txt, sz, bold, color) in enumerate(lines_cover):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = txt
        run.font.size = Pt(sz)
        run.font.bold = bold
        run.font.color.rgb = color

    # Slide 2 – Parties & Property
    add_slide_with_content("PARTIES TO THE AGREEMENT", [
        "## LANDLORD",
        "Name:      Mrs. Kavitha Suresh Nair",
        "Address:   No. 8, Indiranagar 100 Feet Road, Bengaluru – 560038, Karnataka",
        "PAN:       ABCPN1234X   |   Aadhaar: XXXX-XXXX-4521",
        "",
        "## TENANT",
        "Name:      Mr. Rohit Rajan Sharma",
        "Address:   (As per permanent address) C-42, Sector 18, Noida – 201301, Uttar Pradesh",
        "PAN:       DEFRS5678Y   |   Aadhaar: XXXX-XXXX-7834",
        "",
        "## PROPERTY DESCRIPTION",
        "Flat No. 204, 2nd Floor, Prestige Koramangala Residency, 5th Block,",
        "Koramangala, Bengaluru – 560095, Karnataka",
        "Built-up Area: Approximately 1,050 sq. ft. | Amenities: 2 Bedrooms, 2 Bathrooms,",
        "1 Living Room, 1 Kitchen, 1 Balcony, 1 Covered Parking.",
        "Furnishing Status: Semi-Furnished (as per Inventory List at Annexure B).",
    ])

    # Slide 3 – Financial Terms
    add_slide_with_content("FINANCIAL TERMS & SECURITY DEPOSIT", [
        "## MONTHLY RENT",
        "The Tenant agrees to pay a monthly rent of ₹35,000/- (Rupees Thirty-Five Thousand",
        "Only) payable on or before the 5th day of each calendar month.",
        "Mode of Payment: NEFT/RTGS/UPI to Landlord's bank account.",
        "",
        "## SECURITY DEPOSIT",
        "The Tenant shall deposit ₹2,10,000/- (Rupees Two Lakhs Ten Thousand Only),",
        "equivalent to six (6) months' rent, as security deposit prior to possession.",
        "This deposit shall be refunded within 30 days of vacating the premises, subject",
        "to deductions for unpaid rent or property damage.",
        "",
        "## MAINTENANCE CHARGES",
        "Society maintenance charges of approximately ₹3,500/- per month shall be borne",
        "by the Tenant. Electricity, water, and gas charges shall also be borne by the Tenant",
        "based on actual meter readings.",
        "",
        "## STAMP DUTY",
        "This Agreement has been duly adjudicated and stamp duty of ₹500/- has been paid",
        "as required under the Karnataka Stamp Act, 1957 for lease agreements not exceeding",
        "11 months.",
    ])

    # Slide 4 – Covenants
    add_slide_with_content("COVENANTS OF THE TENANT", [
        "The Tenant hereby covenants and agrees as follows:",
        "",
        "1. To use the demised premises only for bona fide residential purposes and not for",
        "   any commercial, illegal, or immoral purpose.",
        "2. To keep the premises in good and tenantable repair and condition throughout the",
        "   lease period.",
        "3. Not to sublet, assign, or part with possession of the premises or any part thereof",
        "   without the prior written consent of the Landlord.",
        "4. Not to carry out any structural alterations, additions, or modifications to the",
        "   premises without the Landlord's prior written approval.",
        "5. To permit the Landlord or the Landlord's authorised representative to inspect the",
        "   premises at reasonable times after giving 24 hours' prior notice.",
        "6. Not to store any hazardous, illegal, or inflammable materials on the premises.",
        "7. To comply with all rules and bye-laws of the Resident Welfare Association.",
        "8. To pay all municipal taxes, cesses, and levies as may be applicable during the",
        "   term of this Agreement.",
    ])

    # Slide 5 – Legal Framework
    add_slide_with_content("LEGAL PROVISIONS & JURISDICTION", [
        "## GOVERNING LAW",
        "This Agreement shall be governed by and construed in accordance with the provisions",
        "of the Transfer of Property Act, 1882, and other applicable laws of India.",
        "The rights and obligations of the Parties as lessor and lessee shall be as provided",
        "under Chapter V of the Transfer of Property Act, 1882.",
        "",
        "## JURISDICTION",
        "Any dispute, claim, or difference arising out of or in connection with this Agreement",
        "shall be subject to the exclusive jurisdiction of the competent courts located at",
        "Bengaluru, Karnataka, India.",
        "",
        "## RENEWAL",
        "Upon expiry of the lease period on 31st January 2025, this Agreement shall not be",
        "automatically renewed. Any renewal shall be subject to fresh negotiations and execution",
        "of a new agreement at mutually agreed terms.",
        "",
        "NOTE: This Agreement does not contain a termination clause governing early exit.",
        "Parties are advised to negotiate termination terms separately if required.",
    ])

    # Slide 6 – Signatures
    add_slide_with_content("SIGNATURES & EXECUTION", [
        "IN WITNESS WHEREOF the Parties have hereunto set their hands on this 1st day",
        "of March 2024 at Bengaluru, Karnataka.",
        "",
        "## LANDLORD",
        "Name:          Mrs. Kavitha Suresh Nair",
        "Signature:     _______________________",
        "Date:          01-Mar-2024    Place: Bengaluru",
        "",
        "## TENANT",
        "Name:          Mr. Rohit Rajan Sharma",
        "Signature:     _______________________",
        "Date:          01-Mar-2024    Place: Bengaluru",
        "",
        "## WITNESSES",
        "1. Name: Mr. Arun Pillai, Signature: _____________, Address: 12, Indiranagar, Bengaluru",
        "2. Name: Ms. Deepa Krishnan, Signature: __________, Address: 7, Koramangala, Bengaluru",
        "",
        "Notarised by: Notary Public Mr. G. S. Rao, Reg. No. KA-BLR-0456, Date: 01-Mar-2024",
    ])

    prs.save(path)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 5. case_tracker.xlsx  (openpyxl)
# ──────────────────────────────────────────────────────────────────────────────
def make_case_tracker():
    from openpyxl import Workbook
    from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                                  GradientFill)
    from openpyxl.utils import get_column_letter

    path = os.path.join(OUT, "case_tracker.xlsx")
    wb = Workbook()
    ws = wb.active
    ws.title = "Active Matters"

    today = date.today()
    soon  = (today + timedelta(days=4)).strftime("%d-%b-%Y")   # within 5 days
    past  = (today - timedelta(days=10)).strftime("%d-%b-%Y")  # overdue

    headers = ["Matter ID", "Client Name", "Case Type", "Assigned To",
               "Status", "Next Hearing Date", "Court", "Priority"]

    matters = [
        ["LF/2024/001", "Amit Desai",         "Property Dispute",       "Adv. Suresh Iyer",
         "ACTIVE",   soon,                   "Bombay High Court",          "HIGH"],
        ["LF/2024/002", "Sunita Agarwal",      "Rent Recovery",           "Adv. Ramesh Gupta",
         "ACTIVE",   "15-Jul-2024",          "Delhi Rent Controller",       "HIGH"],
        ["LF/2024/003", "Mahindra Industries", "Commercial Arbitration",  "Adv. Preethi Rao",
         "ACTIVE",   "20-Jul-2024",          "Mumbai Arbitration Centre",   "HIGH"],
        ["LF/2024/004", "TechSolutions Pvt.",  "IP Infringement",         "Adv. Kiran Mehta",
         "OVERDUE",  past,                   "Delhi High Court",            "MEDIUM"],
        ["LF/2024/005", "Kavitha Nair",        "Landlord-Tenant Dispute", "Adv. Suresh Iyer",
         "ACTIVE",   "05-Aug-2024",          "Civil Court, Bengaluru",      "MEDIUM"],
        ["LF/2024/006", "Rohit Sharma",        "Consumer Complaint",      "Adv. Anita Bose",
         "ACTIVE",   "12-Aug-2024",          "DCDRC, Bengaluru",            "LOW"],
    ]

    # Header row style
    header_fill = PatternFill("solid", fgColor="003366")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    thin = Side(style="thin", color="AAAAAA")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.fill = header_font and header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border

    ws.row_dimensions[1].height = 28

    # Priority colours
    priority_fills = {
        "HIGH":   PatternFill("solid", fgColor="FFCCCC"),
        "MEDIUM": PatternFill("solid", fgColor="FFF2CC"),
        "LOW":    PatternFill("solid", fgColor="E2EFDA"),
    }
    status_fills = {
        "ACTIVE":   PatternFill("solid", fgColor="D9EAD3"),
        "OVERDUE":  PatternFill("solid", fgColor="FF4444"),
    }
    status_fonts = {
        "ACTIVE":   Font(size=10),
        "OVERDUE":  Font(bold=True, color="FFFFFF", size=10),
    }

    for row_idx, matter in enumerate(matters, 2):
        priority = matter[7]
        status   = matter[4]
        for col_idx, value in enumerate(matter, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
            cell.font = Font(size=10)
            if col_idx == 8:  # Priority column
                cell.fill = priority_fills.get(priority, PatternFill())
                cell.font = Font(bold=True, size=10)
            if col_idx == 5:  # Status column
                cell.fill = status_fills.get(status, PatternFill())
                cell.font = status_fonts.get(status, Font(size=10))
        ws.row_dimensions[row_idx].height = 22

    # Column widths
    widths = [15, 22, 25, 22, 12, 18, 28, 10]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Summary info row
    ws.append([])
    ws.append(["", "", "", "", "", "", "Generated:", today.strftime("%d-%b-%Y")])
    ws.append(["", "", "", "", "", "", "Total Matters:", len(matters)])

    wb.save(path)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 6. arbitration_agreement.pdf  (reportlab)
# ──────────────────────────────────────────────────────────────────────────────
def make_arbitration_agreement():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    from reportlab.lib import colors

    path = os.path.join(OUT, "arbitration_agreement.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=2.5*cm, rightMargin=2.5*cm,
                            topMargin=2.5*cm, bottomMargin=2.5*cm)

    styles = getSampleStyleSheet()
    title_s  = ParagraphStyle("T",  parent=styles["Heading1"], alignment=TA_CENTER,
                               fontSize=15, spaceAfter=4)
    sub_s    = ParagraphStyle("S",  parent=styles["Normal"],   alignment=TA_CENTER,
                               fontSize=10, spaceAfter=14)
    body_s   = ParagraphStyle("B",  parent=styles["Normal"],   alignment=TA_JUSTIFY,
                               fontSize=10, leading=15, spaceAfter=10)
    clause_s = ParagraphStyle("C",  parent=body_s, leftIndent=18)
    head_s   = ParagraphStyle("H",  parent=styles["Heading3"], fontSize=10, spaceAfter=4)

    story = []

    story.append(Paragraph("ARBITRATION AGREEMENT", title_s))
    story.append(Paragraph(
        "Made pursuant to the Arbitration and Conciliation Act, 1996 (as amended)", sub_s))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#003366")))
    story.append(Spacer(1, 0.4*cm))

    story.append(Paragraph(
        "This Arbitration Agreement (<b>\"Agreement\"</b>) is entered into on "
        "<b>10th January 2024</b> between:", body_s))

    data = [
        ["Party", "Details"],
        ["Claimant", "Mahindra Industries Ltd., a company incorporated under the Companies Act, "
                     "2013, having its registered office at Gateway Building, Apollo Bunder, "
                     "Mumbai – 400001, Maharashtra, represented by its Authorised Signatory."],
        ["Respondent", "Tata Ventures Pvt. Ltd., a company incorporated under the Companies "
                       "Act, 2013, having its registered office at Bombay House, 24 Homi Mody "
                       "Street, Fort, Mumbai – 400001, Maharashtra, represented by its Director."],
    ]
    table = Table(data, colWidths=[3.5*cm, 13*cm])
    table.setStyle(TableStyle([
        ("BACKGROUND",  (0,0), (-1,0), colors.HexColor("#003366")),
        ("TEXTCOLOR",   (0,0), (-1,0), colors.white),
        ("FONTNAME",    (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",    (0,0), (-1,-1), 9),
        ("GRID",        (0,0), (-1,-1), 0.5, colors.grey),
        ("VALIGN",      (0,0), (-1,-1), "TOP"),
        ("BACKGROUND",  (0,1), (0,-1), colors.HexColor("#E8F0FE")),
        ("FONTNAME",    (0,1), (0,-1), "Helvetica-Bold"),
        ("PADDING",     (0,0), (-1,-1), 6),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F5F5F5")]),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.4*cm))

    story.append(Paragraph(
        "WHEREAS, a commercial dispute has arisen between the Parties arising out of and "
        "in connection with a Software Development and Licensing Agreement dated "
        "01-April-2023 (\"Underlying Agreement\"), involving a disputed amount of "
        "<b>Rs. 2,50,00,000/- (Rupees Two Crore Fifty Lakhs Only)</b>;", body_s))

    clauses_arb = [
        ("1. AGREEMENT TO ARBITRATE",
         "The Parties hereby agree that any dispute, controversy, or claim arising out of "
         "or relating to the Underlying Agreement, or the breach, termination, or invalidity "
         "thereof, shall be finally resolved by arbitration in accordance with the provisions "
         "of the <b>Arbitration and Conciliation Act, 1996</b>, as amended by the Arbitration "
         "and Conciliation (Amendment) Act, 2015 and the Arbitration and Conciliation "
         "(Amendment) Act, 2019."),

        ("2. SOLE ARBITRATOR",
         "The arbitral tribunal shall consist of a <b>Sole Arbitrator</b> to be appointed "
         "by mutual agreement of the Parties within fifteen (15) days of a dispute being "
         "referred to arbitration. In the event of failure to agree upon a sole arbitrator, "
         "either Party may apply to the High Court of Judicature at Bombay for appointment "
         "of an arbitrator under Section 11 of the Arbitration and Conciliation Act, 1996."),

        ("3. QUALIFICATIONS OF ARBITRATOR",
         "The Sole Arbitrator shall be a retired Judge of a High Court or a person with "
         "at least twenty (20) years of experience as an advocate, with expertise in "
         "commercial disputes, technology law, or contract law. The Arbitrator shall be "
         "independent and impartial and shall not have any conflict of interest with "
         "either Party."),

        ("4. SEAT AND VENUE OF ARBITRATION",
         "The seat of arbitration shall be <b>Mumbai, Maharashtra, India</b>. The venue "
         "of hearings may be Mumbai or such other place as the Parties may mutually agree. "
         "The language of arbitration shall be English."),

        ("5. GOVERNING LAW",
         "This Agreement and the arbitral proceedings shall be governed by the laws of "
         "India. The substantive law applicable to the dispute shall be the laws of India, "
         "including relevant provisions of the Indian Contract Act, 1872, and the "
         "Information Technology Act, 2000."),

        ("6. INTERIM MEASURES",
         "Nothing in this Agreement shall prevent either Party from seeking urgent interim "
         "or conservatory measures from a competent court before or during the arbitral "
         "proceedings, as permitted under Section 9 of the Arbitration and Conciliation "
         "Act, 1996."),

        ("7. AWARD",
         "The Sole Arbitrator shall pass a reasoned award within twelve (12) months from "
         "the date of entry upon reference, unless extended by the court under Section 29A "
         "of the Arbitration and Conciliation Act, 1996. The award shall be final and "
         "binding upon the Parties and may be enforced as a decree of a civil court."),

        ("8. COSTS",
         "The costs of arbitration, including the Arbitrator's fees, administrative "
         "charges, and legal costs, shall be apportioned by the Arbitrator in the award "
         "having regard to the conduct of the Parties and the outcome of the proceedings."),

        ("9. CONFIDENTIALITY",
         "The existence of the arbitral proceedings and any disclosure made thereunder "
         "shall be kept strictly confidential by the Parties, except as required by law "
         "or for enforcement of the award."),
    ]

    for heading, text in clauses_arb:
        story.append(Paragraph(heading, head_s))
        story.append(Paragraph(text, clause_s))

    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "<i>Note: This Agreement does not contain a limitation period clause specifying "
        "the time within which claims must be raised.</i>",
        ParagraphStyle("Note", parent=body_s, fontSize=8, textColor=colors.HexColor("#888888"))))

    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph(
        "IN WITNESS WHEREOF the authorised representatives of the Parties have executed "
        "this Agreement on the date first written above.", body_s))

    story.append(Spacer(1, 0.8*cm))
    for party, name, desig in [
        ("For Mahindra Industries Ltd.", "Mr. Anand Mahindra (Auth. Signatory)", "Managing Director"),
        ("For Tata Ventures Pvt. Ltd.",  "Mr. Noel Tata (Auth. Signatory)",      "Director"),
    ]:
        story.append(Paragraph(
            f"<b>{party}</b><br/>Signature: _______________________<br/>"
            f"Name: {name}<br/>Designation: {desig}<br/>Date: 10-Jan-2024<br/>Place: Mumbai",
            body_s))
        story.append(Spacer(1, 0.4*cm))

    doc.build(story)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# 7. legal_notice.docx  (python-docx)
# ──────────────────────────────────────────────────────────────────────────────
def make_legal_notice():
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    path = os.path.join(OUT, "legal_notice.docx")
    doc = Document()

    for section in doc.sections:
        section.top_margin    = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin   = Inches(1.2)
        section.right_margin  = Inches(1.2)

    def centre(text, size=11, bold=False, color=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.size = Pt(size)
        run.font.bold = bold
        if color:
            run.font.color.rgb = color
        return p

    def para(text, size=10.5, bold=False, justified=True, indent=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justified else WD_ALIGN_PARAGRAPH.LEFT
        if indent:
            p.paragraph_format.left_indent = Inches(0.4)
        run = p.add_run(text)
        run.font.size = Pt(size)
        run.font.bold = bold
        return p

    # Header – Law firm letterhead
    centre("GUPTA & ASSOCIATES", 16, bold=True, color=RGBColor(0, 51, 102))
    centre("Advocates, Solicitors & Legal Consultants", 10, color=RGBColor(80, 80, 80))
    centre("Chamber No. 22, Lawyers' Chambers, Patiala House Courts, New Delhi – 110001", 9)
    centre("Ph: +91-11-XXXXXXXX  |  Email: ramesh.gupta@guptaassociates.in", 9)
    centre("Bar Council of Delhi Reg. No. D/1456/2005", 9)
    doc.add_paragraph()

    p_line = doc.add_paragraph()
    p_line.add_run("─" * 85).font.color.rgb = RGBColor(0, 51, 102)

    centre("LEGAL NOTICE", 14, bold=True, color=RGBColor(180, 0, 0))
    centre("(Issued Under Section 106, Transfer of Property Act, 1882)", 10)
    doc.add_paragraph()

    # Date and ref
    p_ref = doc.add_paragraph()
    p_ref.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_ref.add_run("Date: ").bold = True
    p_ref.add_run("01st June 2024")
    p_ref2 = doc.add_paragraph()
    p_ref2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_ref2.add_run("Our Ref: ").bold = True
    p_ref2.add_run("GA/LN/2024/089")
    doc.add_paragraph()

    para("TO,", bold=True)
    para("Mr. Mohan Lal Verma", bold=True)
    para("S/o Late Ramji Lal Verma")
    para("H. No. 14-B, Ground Floor,")
    para("Lajpat Nagar – II,")
    para("New Delhi – 110024")
    doc.add_paragraph()

    para("SUBJECT: LEGAL NOTICE FOR NON-PAYMENT OF RENT AND RECOVERY OF ARREARS – "
         "PROPERTY AT LAJPAT NAGAR, NEW DELHI", bold=True)
    doc.add_paragraph()

    para("Dear Sir,")
    doc.add_paragraph()

    para(
        "Under instructions from and on behalf of our client, Mrs. SUNITA AGARWAL, "
        "widow of Mr. Prem Agarwal, residing at H. No. 12-A, First Floor, Lajpat Nagar – II, "
        "New Delhi – 110024 (hereinafter referred to as \"our Client\" or \"the Landlord\"), "
        "we hereby issue this Legal Notice to you, Mr. Mohan Lal Verma "
        "(hereinafter referred to as \"you\" or \"the Tenant\"):"
    )
    doc.add_paragraph()

    para("BACKGROUND AND FACTS:", bold=True)
    facts = [
        "1.  Our Client is the absolute owner and landlord of the property bearing "
            "H. No. 14-B, Ground Floor, Lajpat Nagar – II, New Delhi – 110024, "
            "admeasuring approximately 650 sq. ft. of covered area "
            "(\"the Premises\").",

        "2.  You are in occupation of the Premises as a monthly tenant under a Rent "
            "Agreement dated 01st February 2023 executed between our Client and yourself, "
            "at a monthly rent of Rs. 30,000/- (Rupees Thirty Thousand Only) payable on "
            "or before the 5th day of each calendar month.",

        "3.  It is a matter of grave concern that you have willfully, deliberately, and "
            "without any justifiable cause failed and neglected to pay the monthly rent "
            "due to our Client for the months of February 2024, March 2024, April 2024, "
            "and May 2024, amounting in aggregate to Rs. 1,20,000/- "
            "(Rupees One Lakh Twenty Thousand Only) (\"Arrear Rent\").",

        "4.  Our Client has on several occasions, both orally and in writing, requested and "
            "demanded that you clear the outstanding arrears. Despite repeated reminders, "
            "including a written reminder dated 10th April 2024 and 15th May 2024, you have "
            "neither paid the Arrear Rent nor offered any explanation for non-payment.",

        "5.  Your continued occupation of the Premises without payment of rent constitutes "
            "a clear breach of the terms of the Rent Agreement and your obligations as "
            "a tenant under the Transfer of Property Act, 1882, and the "
            "Delhi Rent Control Act, 1958.",
    ]
    for fact in facts:
        para(fact, indent=True)

    doc.add_paragraph()
    para("LEGAL BASIS:", bold=True)
    para(
        "Our Client's right to recover possession and arrears of rent is duly established "
        "under the following provisions of law:"
    )
    legal_bases = [
        "(a) Section 106 of the Transfer of Property Act, 1882, which governs the "
            "duration of certain leases and the notice required to terminate the same;",
        "(b) Section 108(q) of the Transfer of Property Act, 1882, which entitles the "
            "lessor to repossess the property upon the lessee's failure to pay rent;",
        "(c) The Delhi Rent Control Act, 1958, including Section 14 thereof, which "
            "provides grounds for eviction of a tenant for non-payment of rent;",
        "(d) The applicable provisions of the Indian Contract Act, 1872, in respect of "
            "the contractual obligations of the Tenant.",
    ]
    for b in legal_bases:
        para(b, indent=True)

    doc.add_paragraph()
    para("DEMAND:", bold=True)
    para(
        "By this Legal Notice, our Client hereby calls upon you to pay the entire "
        "Arrear Rent of <b>Rs. 1,20,000/- (Rupees One Lakh Twenty Thousand Only)</b> "
        "within <b>FIFTEEN (15) DAYS</b> from the date of receipt of this Notice, "
        "failing which our Client shall be constrained, without further notice to you, to:"
    )
    demands = [
        "(i)  Initiate proceedings for eviction before the Rent Controller, Delhi, "
             "under the Delhi Rent Control Act, 1958;",
        "(ii) File a suit for recovery of Arrear Rent and damages before the competent "
             "civil court in Delhi;",
        "(iii) Take all other legal steps as may be advised, including but not limited to "
              "seeking injunction and costs of this notice, entirely at your risk and expense.",
    ]
    for d in demands:
        para(d, indent=True)

    doc.add_paragraph()
    para(
        "Please note that the costs of this Legal Notice, amounting to Rs. 5,000/-, "
        "shall also be recoverable from you as part of the litigation costs."
    )
    doc.add_paragraph()
    para(
        "This Notice is issued without prejudice to all other rights and remedies "
        "available to our Client under law and equity, all of which are expressly reserved."
    )
    doc.add_paragraph()
    para("Yours faithfully,")
    doc.add_paragraph()
    para("For GUPTA & ASSOCIATES", bold=True)
    doc.add_paragraph()
    doc.add_paragraph()
    para("Advocate Ramesh Gupta", bold=True)
    para("Counsel for Mrs. Sunita Agarwal")
    para("Enrollment No.: D/1456/2005")
    doc.add_paragraph()
    para("Place: New Delhi")
    para("Date:  01st June 2024")
    doc.add_paragraph()
    p_foot = doc.add_paragraph()
    p_foot.add_run("─" * 85).font.color.rgb = RGBColor(0, 51, 102)
    centre("Copy to: Client file | Sent via Registered Post AD & Email", 8,
           color=RGBColor(100, 100, 100))

    doc.save(path)
    print(f"  ✓ Created {path}")


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Generating sample Indian legal documents …\n")
    make_nda()
    make_employment_contract()
    make_vakalatnama()
    make_lease_agreement()
    make_case_tracker()
    make_arbitration_agreement()
    make_legal_notice()
    print("\nAll 7 documents created successfully in ./sample_documents/")
