"""Short linked cases specific to the two Massachusetts regulation readers."""
from html import escape

BOARD = 'https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download'
DPH = 'https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download'
CASES = {
    '105': [
        ('Two products, one screen', '721.050', 'format-choice',
         'An office outside a hospital sends one record for two different creams. Both say “apply nightly.” Does one set of directions make this a single prescription?',
         'Count drug products. Each needs its own form or record here, even if the instructions match. The number of visits, signatures or delivery envelopes does not answer this question.',
         'Move the order to a hospital setting. One record can cover both products if it gives clear directions for use and interchange for each. “Apply nightly” addresses use alone. Interchange tells the dispenser about substituting a product.',
         'C03.02', 'V11-RECORD-COUNT'),
        ('A signature and a checkbox', '721.020(A)–(C)', 'format-choice',
         'A Massachusetts clinic uses an electronic prescription. Its software checks “no substitution” on every order when the practitioner signs. What would you flag?',
         'The signature authenticates the order. The practitioner needs a distinct way to choose the brand restriction. A preselected restriction and a restriction inferred from signing both fail this check. Include the required statement explaining mandatory interchange unless lawfully blocked.',
         'Now the practitioner actively selects a separate box. Check identity next. A clinic prescription needs the clinic name and address as well as the practitioner name and address. Fixing one field does not supply the others.',
         'C03.02', 'V11-APPLY-C0302-FOLLOWUP'),
        ('A power outage or a waiver?', '721.020(A), 721.070(A)(2)–(3), (C), 721.075(A)–(B)', 'exception-test',
         'A temporary power failure makes electronic prescribing unavailable. Is the prescriber waiting for the Commissioner to approve a waiver before the failure can qualify as an exception?',
         'Temporary unavailability from a technical or electrical failure has its own exception. A waiver is a different route. Applying alone does not grant it. For an otherwise valid written or oral prescription, the pharmacist has no separate duty under .070(C) to verify the exception. Other validity checks still apply.',
         'Change the facts to a request for a time-limited waiver. Document demonstrable economic hardship, technical limitations outside reasonable control or other exceptional circumstances in writing. Temporary noncompliance must be safe for individuals and the public. Acceptable safeguards must already be in place. The Commissioner may grant the waiver. A promise to install safeguards later leaves a gap.',
         'C03.02', 'V11-WAIVER-REVIEW')],
    '247': [
        ('The printer fails after intake', '9.04(1)–(3)', 'validation',
         'A retail pharmacy has received a valid electronic prescription. During an emergency period its label printer fails. Must the practitioner issue a replacement prescription just to change the label method?',
         'Separate the prescription received from the label attached to the package. During the emergency period caused by printing or equipment failure, the label may be legibly handwritten or typed. The pharmacist remains responsible for final validation. This label rule supplies no reason to rewrite the incoming order.',
         'Now only the queue is long and the equipment works. The failure exception drops out. Use the computerized pharmacy system to print a clear label. If the failure occurs at the prescribing office instead, check the separate 105 CMR prescription rules.',
         'C04.01', 'ma247-9-04-20'),
        ('The offer at the register', '9.18(1)–(5), (8)–(10)', 'offer-role',
         'A trained technician offers pharmacist counseling on a new outpatient liquid medication. The patient accepts and asks how to measure a dose. Who takes the next step?',
         'The pharmacist must ensure the designee is trained to make the offer. A pharmacist or pharmacy intern provides the counseling. A technician cannot take over that conversation. The pharmacy and pharmacist must also dispense or recommend a proper measuring device for the liquid.',
         'Switch to an unchanged liquid refill. Keep the offer and measuring-device check. Ask whether the pharmacist judges the therapy significant for health or safety. A refill can still require counseling. Keep counseling available throughout opening hours. Pharmacists practicing in an inpatient setting are exempt from this section unless another law or regulation requires otherwise.',
         'C05.02', 'offer-role')]
}


def casebook(code):
    source = BOARD if code == '247' else DPH
    other = '105' if code == '247' else '247'
    blocks = []
    for title, cite, anchor, prompt, reasoning, variant, unit, item in CASES[code]:
        practice = f'learn/{unit}.html#{item}' if item != anchor else f'ma-core.html#{anchor}'
        label = 'Try a related case' if item != anchor else 'Practice recall'
        blocks.append(f"""<article><h3>{escape(title)}</h3><p>{escape(prompt)}</p>
<details><summary>Explain the decision</summary><p>{escape(reasoning)}</p>
<p><strong>Change the facts.</strong> {escape(variant)}</p>
<a href="{practice}">{label}</a> · <a href="ma-core.html#{anchor}">Review the rule</a> · <a href="{source}">{code} CMR {cite}</a></details></article>""")
    return f"""<section id="casebook"><h2>Work through a prescription</h2>
<p>Say who must act, which document is involved and what fact changes the decision.</p>
{''.join(blocks)}<a href="ma-{other}.html#casebook">Compare the {other} CMR cases</a></section>"""
