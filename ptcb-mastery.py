#!/usr/bin/env python3
"""PTCB mastery trainer: original practice questions and study notes.

Independent study aid. Not affiliated with PTCB. Verify current exam
content, laws, and USP standards with official sources before relying
on them. This is not medical advice.
"""

import json
import os
import random
import re
import shutil
import sys
import textwrap

PROGRESS_FILE = os.path.expanduser("~/.ptcb-mastery-progress.json")

USE_COLOR = sys.stdout.isatty()
COLOR_CODES = {
    "reset": "0",
    "bold": "1",
    "dim": "2",
    "red": "31",
    "green": "32",
    "yellow": "33",
    "blue": "34",
    "magenta": "35",
    "cyan": "36",
}


def color(name, text):
    if not USE_COLOR:
        return text
    return "\033[" + COLOR_CODES[name] + "m" + text + "\033[0m"


PHARM = "Pharmacology & Medications"
CALC = "Pharmacy Calculations"
RX = "Prescriptions & Order Entry"
LAW = "Federal Law & Controlled Substances"
COMP = "Compounding & Sterile Products"
SAFE = "Medication Safety & Quality Assurance"
BILL = "Billing, Inventory & Reimbursement"
CARE = "Patient Care, Terminology & Communication"

CATEGORIES = [PHARM, CALC, RX, LAW, COMP, SAFE, BILL, CARE]


def mc(qid, category, question, choices, answer, explanation, shuffle=True):
    choices = list(choices)
    correct = choices[answer]
    if shuffle and len(choices) > 1:
        random.shuffle(choices)
    return {
        "id": qid,
        "category": category,
        "question": question,
        "choices": choices,
        "answer": choices.index(correct),
        "explanation": explanation,
    }


def typed(qid, category, question, answer_text, explanation, accept=None):
    return {
        "id": qid,
        "category": category,
        "question": question,
        "answer_text": answer_text,
        "explanation": explanation,
        "accept": accept or [],
    }


QUESTIONS = []

QUESTIONS += [
    mc(
        "pharm-metformin",
        PHARM,
        "Metformin is best classified as which type of medication?",
        ["Biguanide", "Sulfonylurea", "Statin", "ACE inhibitor"],
        0,
        "Metformin is a biguanide used for type 2 diabetes. It lowers glucose without causing hypoglycemia by itself, is monitored with renal function, and is often held before contrast imaging.",
    ),
    mc(
        "pharm-lisinopril",
        PHARM,
        "Lisinopril belongs to which drug class?",
        ["ACE inhibitor", "Beta blocker", "Calcium channel blocker", "Loop diuretic"],
        0,
        "Lisinopril is an ACE inhibitor used for hypertension and heart failure. Watch for dry cough, hyperkalemia, and angioedema; it is contraindicated in pregnancy.",
    ),
    mc(
        "pharm-warfarin-inr",
        PHARM,
        "Which laboratory test is used to monitor warfarin therapy?",
        ["INR", "aPTT", "Hemoglobin A1c", "Creatinine"],
        0,
        "Warfarin is monitored with the INR. The antidote for serious bleeding is vitamin K, often with clotting factor replacement.",
    ),
    mc(
        "pharm-heparin-aptt",
        PHARM,
        "Which laboratory test is used to monitor unfractionated heparin?",
        ["aPTT", "INR", "Platelet count only", "Blood glucose"],
        0,
        "Unfractionated heparin is monitored with the aPTT. Protamine sulfate is the antidote. Platelets are also monitored for heparin-induced thrombocytopenia.",
    ),
    mc(
        "pharm-levothyroxine",
        PHARM,
        "Which instruction is correct for a patient starting levothyroxine?",
        [
            "Take it on an empty stomach, 30 to 60 minutes before breakfast",
            "Take it with calcium and iron for absorption",
            "Take it only at bedtime with a fatty meal",
            "Double the dose if a dose is missed",
        ],
        0,
        "Levothyroxine is best taken on an empty stomach 30 to 60 minutes before breakfast. Calcium, iron, and antacids should be separated by at least 4 hours.",
    ),
    mc(
        "pharm-nitroglycerin",
        PHARM,
        "Which is a common side effect of sublingual nitroglycerin?",
        ["Headache", "Constipation", "Dry cough", "Photosensitivity"],
        0,
        "Nitroglycerin causes vasodilation, producing headache, flushing, dizziness, and hypotension. Patients should sit down when taking it.",
    ),
    mc(
        "pharm-furosemide",
        PHARM,
        "Which electrolyte should be monitored closely during furosemide therapy?",
        ["Potassium", "Calcium", "Iron", "Phosphate"],
        0,
        "Furosemide is a loop diuretic that can cause hypokalemia, so potassium and renal function are monitored. Patients may also need potassium supplements.",
    ),
    mc(
        "pharm-amoxicillin",
        PHARM,
        "Amoxicillin is a member of which antibiotic class?",
        ["Penicillins", "Macrolides", "Tetracyclines", "Aminoglycosides"],
        0,
        "Amoxicillin is a penicillin antibiotic. Check for penicillin allergy, and counsel patients to complete the prescribed course.",
    ),
    mc(
        "pharm-azithromycin",
        PHARM,
        "Azithromycin belongs to which antibiotic class?",
        ["Macrolides", "Penicillins", "Fluoroquinolones", "Sulfonamides"],
        0,
        "Azithromycin is a macrolide. Macrolides can prolong the QT interval, so use caution with other QT-prolonging drugs.",
    ),
    mc(
        "pharm-ciprofloxacin",
        PHARM,
        "Which counseling point is appropriate for ciprofloxacin?",
        [
            "Separate it from antacids, dairy, and iron by at least 2 hours",
            "Take it with a multivitamin for better absorption",
            "Crush extended-release tablets routinely",
            "It is safe in pregnancy without restriction",
        ],
        0,
        "Fluoroquinolones bind to polyvalent cations such as calcium, iron, and magnesium, reducing absorption. They also carry risks of tendon rupture and photosensitivity.",
    ),
    mc(
        "pharm-omeprazole",
        PHARM,
        "Omeprazole is best classified as which type of medication?",
        ["Proton pump inhibitor", "H2 receptor antagonist", "Antacid", "Prokinetic"],
        0,
        "Omeprazole is a proton pump inhibitor. Long-term use is associated with low magnesium, low vitamin B12, and possible fracture risk.",
    ),
    mc(
        "pharm-albuterol",
        PHARM,
        "Albuterol is used primarily as which type of inhaler?",
        [
            "Short-acting beta agonist for rescue",
            "Long-acting controller taken twice daily",
            "Inhaled corticosteroid",
            "Anticholinergic maintenance",
        ],
        0,
        "Albuterol is a short-acting beta-2 agonist used for quick relief of bronchospasm. It is not a controller medication for long-term asthma control.",
    ),
    mc(
        "pharm-prednisone",
        PHARM,
        "Which statement about long-term prednisone therapy is correct?",
        [
            "It should be tapered rather than stopped abruptly",
            "It never raises blood glucose",
            "It is safe to stop suddenly after months of use",
            "It has no interaction with NSAIDs",
        ],
        0,
        "Long-term corticosteroids suppress the adrenal axis and must be tapered. They can raise blood glucose, increase infection risk, and cause GI irritation, especially with NSAIDs.",
    ),
    mc(
        "pharm-lispro",
        PHARM,
        "Insulin lispro is best described as which type of insulin?",
        ["Rapid-acting", "Short-acting", "Intermediate-acting", "Long-acting"],
        0,
        "Lispro, aspart, and glulisine are rapid-acting insulins usually given within about 15 minutes of a meal. Regular insulin is short-acting.",
    ),
    mc(
        "pharm-glargine",
        PHARM,
        "Insulin glargine is typically used as which type of insulin?",
        [
            "Long-acting basal insulin",
            "Rapid-acting mealtime insulin",
            "Intermediate-acting insulin",
            "Inhaled insulin",
        ],
        0,
        "Glargine and detemir are long-acting basal insulins, usually given once daily. They should not be mixed with other insulins in the same syringe.",
    ),
    mc(
        "pharm-metoprolol",
        PHARM,
        "Which counseling point applies to metoprolol?",
        [
            "Do not stop it abruptly because of rebound effects",
            "It commonly causes diarrhea and hypertension",
            "It is a bronchodilator",
            "It should always be taken with grapefruit juice",
        ],
        0,
        "Metoprolol is a beta blocker. Abrupt withdrawal can worsen angina or blood pressure, and it can mask hypoglycemia symptoms in patients with diabetes.",
    ),
    mc(
        "pharm-sertraline",
        PHARM,
        "Sertraline belongs to which antidepressant class?",
        [
            "Selective serotonin reuptake inhibitor",
            "Tricyclic antidepressant",
            "Monoamine oxidase inhibitor",
            "Benzodiazepine",
        ],
        0,
        "Sertraline is an SSRI. Full benefit can take several weeks, and combining serotonergic drugs raises the risk of serotonin syndrome.",
    ),
    mc(
        "pharm-acetaminophen-antidote",
        PHARM,
        "What is the antidote for acetaminophen overdose?",
        ["N-acetylcysteine", "Naloxone", "Flumazenil", "Protamine sulfate"],
        0,
        "N-acetylcysteine replenishes glutathione and treats acetaminophen hepatotoxicity. Acetaminophen doses above the maximum daily limit can cause liver injury.",
    ),
    mc(
        "pharm-naloxone",
        PHARM,
        "Which medication reverses opioid overdose?",
        ["Naloxone", "N-acetylcysteine", "Vitamin K", "Atropine"],
        0,
        "Naloxone is an opioid antagonist that reverses respiratory depression. Its effect may wear off before the opioid does, so monitoring is essential.",
    ),
    mc(
        "pharm-methotrexate",
        PHARM,
        "Which medication is dosed weekly rather than daily for many non-cancer uses?",
        ["Methotrexate", "Metformin", "Metoprolol", "Methylphenidate"],
        0,
        "Methotrexate is often taken once weekly for inflammatory conditions. Daily dosing can cause severe toxicity. It is teratogenic, and folic acid is commonly supplemented.",
    ),
]

QUESTIONS += [
    typed(
        "calc-g-to-mg",
        CALC,
        "Convert 0.5 grams to milligrams.",
        "500",
        "1 gram equals 1000 milligrams, so 0.5 g x 1000 = 500 mg.",
        ["500 mg", "500mg"],
    ),
    typed(
        "calc-mcg-to-mg",
        CALC,
        "Convert 250 micrograms to milligrams.",
        "0.25",
        "1 milligram equals 1000 micrograms, so 250 mcg / 1000 = 0.25 mg.",
        ["0.25 mg", ".25", ".25 mg"],
    ),
    typed(
        "calc-kg-to-lb",
        CALC,
        "Convert 70 kilograms to pounds. Use 2.2 pounds per kilogram.",
        "154",
        "70 kg x 2.2 lb/kg = 154 lb.",
        ["154 lb", "154 pounds"],
    ),
    typed(
        "calc-days-supply-tabs",
        CALC,
        "A prescription is written for 1 tablet by mouth twice daily for 30 days. How many tablets should be dispensed?",
        "60",
        "Twice daily is 2 tablets per day. 2 x 30 days = 60 tablets.",
        ["60 tablets", "60 tabs"],
    ),
    typed(
        "calc-qty-dispense-caps",
        CALC,
        "A prescription reads: take 2 capsules by mouth three times daily for 10 days. How many capsules are needed?",
        "60",
        "Three times daily with 2 capsules each is 6 capsules per day. 6 x 10 = 60 capsules.",
        ["60 capsules", "60 caps"],
    ),
    typed(
        "calc-days-supply-liquid",
        CALC,
        "A bottle contains 120 mL. The directions are 1 teaspoonful three times daily. How many days will it last?",
        "8",
        "One teaspoon is 5 mL, so the patient uses 5 x 3 = 15 mL per day. 120 mL / 15 mL per day = 8 days.",
        ["8 days"],
    ),
    typed(
        "calc-iv-mlhr",
        CALC,
        "An IV bag contains 1000 mL to infuse over 8 hours. What is the flow rate in mL per hour?",
        "125",
        "Divide the volume by the time: 1000 mL / 8 h = 125 mL/h.",
        ["125 ml/hr", "125 ml/h", "125ml/hr"],
    ),
    typed(
        "calc-gtt-min",
        CALC,
        "An IV of 500 mL is to run over 4 hours using a drop factor of 20 gtt/mL. What is the rate in drops per minute?",
        "42",
        "Use (volume x drop factor) / minutes. (500 x 20) / (4 x 60) = 10000 / 240 = 41.7, which rounds to 42 gtt/min.",
        ["42 gtt/min", "42 gtts/min", "41.7", "41.7 gtt/min"],
    ),
    typed(
        "calc-concentration-mgml",
        CALC,
        "A 250 mL bag contains 500 mg of a drug. What is the concentration in mg/mL?",
        "2",
        "Divide the amount by the volume: 500 mg / 250 mL = 2 mg/mL.",
        ["2 mg/ml", "2mg/ml"],
    ),
    typed(
        "calc-dilution-dextrose",
        CALC,
        "How many mL of 50% dextrose are needed to prepare 500 mL of a 10% dextrose solution?",
        "100",
        "Use C1V1 = C2V2. 50% x V1 = 10% x 500 mL, so V1 = 5000 / 50 = 100 mL.",
        ["100 ml", "100ml"],
    ),
    typed(
        "calc-ratio-1-1000",
        CALC,
        "A 1:1000 solution contains how many milligrams per milliliter?",
        "1",
        "A 1:1000 ratio means 1 g in 1000 mL. That is 1000 mg in 1000 mL, or 1 mg/mL.",
        ["1 mg/ml", "1mg/ml"],
    ),
    typed(
        "calc-percent-wv",
        CALC,
        "A 5% w/v solution contains how many milligrams per milliliter?",
        "50",
        "Percent w/v means grams per 100 mL. 5% = 5 g/100 mL = 5000 mg/100 mL = 50 mg/mL.",
        ["50 mg/ml", "50mg/ml"],
    ),
    typed(
        "calc-weight-dose",
        CALC,
        "A child weighs 20 kg. The order is 15 mg/kg/day divided into two doses. How many milligrams are in each dose?",
        "150",
        "15 mg/kg/day x 20 kg = 300 mg/day. Divided into two doses, each dose is 150 mg.",
        ["150 mg", "150mg"],
    ),
    typed(
        "calc-temp-f",
        CALC,
        "Convert 37 degrees Celsius to degrees Fahrenheit.",
        "98.6",
        "Use F = (C x 9/5) + 32. (37 x 9/5) + 32 = 66.6 + 32 = 98.6 degrees F.",
        ["98.6 f", "98.6f", "98.6 degrees f"],
    ),
    typed(
        "calc-insulin-ml",
        CALC,
        "A patient uses 18 units of U-100 insulin daily. How many mL are needed for 30 days?",
        "5.4",
        "18 units/day x 30 days = 540 units. U-100 contains 100 units/mL, so 540 / 100 = 5.4 mL.",
        ["5.4 ml", "5.4ml"],
    ),
]

QUESTIONS += [
    mc(
        "rx-po",
        RX,
        "What does the sig code PO mean?",
        ["By mouth", "By rectum", "Under the tongue", "In each eye"],
        0,
        "PO comes from the Latin per os and means by mouth. PR is per rectum, SL is sublingual, and OU means both eyes.",
    ),
    mc(
        "rx-prn",
        RX,
        "What does PRN mean on a prescription?",
        ["As needed", "At bedtime", "Before meals", "Every other day"],
        0,
        "PRN means as needed. Directions should also state the maximum frequency or amount when appropriate.",
    ),
    mc(
        "rx-qhs",
        RX,
        "What does the sig code QHS mean?",
        ["At bedtime", "Every morning", "Four times daily", "After meals"],
        0,
        "QHS means at bedtime. QAM means every morning, and QID means four times daily.",
    ),
    mc(
        "rx-ac",
        RX,
        "What does AC mean in a prescription direction?",
        ["Before meals", "After meals", "At bedtime", "With food"],
        0,
        "AC means before meals, while PC means after meals. These abbreviations can be confused, so read the full direction carefully.",
    ),
    mc(
        "rx-bid",
        RX,
        "What does BID mean?",
        ["Twice daily", "Three times daily", "Four times daily", "Once daily"],
        0,
        "BID means twice daily, TID means three times daily, QID means four times daily, and QD means once daily, though QD is on the do-not-use list.",
    ),
    mc(
        "rx-gtt",
        RX,
        "What does the abbreviation gtt mean?",
        ["Drop", "Gram", "Teaspoon", "Milliliter"],
        0,
        "gtt means drop, and gtts is drops. It is commonly used for eye and ear preparations.",
    ),
    mc(
        "rx-od-eye",
        RX,
        "Which abbreviation means right eye?",
        ["OD", "OS", "OU", "AS"],
        0,
        "OD is the right eye, OS is the left eye, and OU is both eyes. AU means both ears and AS means the left ear.",
    ),
    mc(
        "rx-dea-valid",
        RX,
        "A DEA number reads AB1234563. Is this DEA number valid by the check-digit rule?",
        ["Yes, it is valid", "No, the check digit is wrong", "No, the first letter is not allowed", "There is not enough information"],
        0,
        "Add digits 1, 3, and 5 (1 + 3 + 5 = 9). Add digits 2, 4, and 6 and double the result (2 + 4 + 6 = 12, doubled is 24). 9 + 24 = 33, so the last digit is 3, matching the number.",
    ),
    mc(
        "rx-refills-ciii",
        RX,
        "Under federal law, what is the maximum number of refills for a Schedule III to V prescription?",
        ["5 refills within 6 months", "2 refills within 1 year", "Unlimited refills within 1 year", "No refills are allowed"],
        0,
        "Schedule III to V prescriptions may be refilled up to 5 times within 6 months of the date written, unless the prescriber specifies a shorter limit or state law is stricter.",
    ),
    mc(
        "rx-cii-refills",
        RX,
        "How many refills are allowed on a Schedule II prescription under federal law?",
        ["None", "One", "Up to five within six months", "Unlimited within one year"],
        0,
        "Schedule II prescriptions may not be refilled. A new prescription is required, subject to rules for partial fills and multiple prescriptions.",
    ),
    mc(
        "rx-ndc-parts",
        RX,
        "An NDC number is divided into which three parts?",
        ["Labeler, product, package", "Patient, drug, prescriber", "Schedule, strength, form", "Wholesaler, pharmacy, insurer"],
        0,
        "The National Drug Code identifies the labeler, the product, and the package size. Common segment formats include 4-4-2, 5-3-2, and 5-4-1.",
    ),
    mc(
        "rx-daw",
        RX,
        "What does DAW mean on a prescription claim?",
        ["Dispense as written", "Drug available wholesale", "Dose adjusted weekly", "Do not administer with warfarin"],
        0,
        "DAW tells the payer that the prescriber or patient requested the brand product rather than a generic substitution.",
    ),
    mc(
        "rx-sig-ii",
        RX,
        "Interpret this direction: ii tabs PO BID.",
        ["2 tablets by mouth twice daily", "1 tablet by mouth twice daily", "2 tablets by mouth four times daily", "12 tablets by mouth daily"],
        0,
        "ii means 2, PO means by mouth, and BID means twice daily. Roman numerals are still seen in some directions.",
    ),
]

QUESTIONS += [
    mc(
        "law-schedule-no-medical",
        LAW,
        "Which controlled substance schedule has no currently accepted medical use in the United States?",
        ["Schedule I", "Schedule II", "Schedule III", "Schedule V"],
        0,
        "Schedule I substances, such as heroin and LSD, have a high abuse potential and no currently accepted medical use. They cannot be prescribed.",
    ),
    mc(
        "law-oxycodone-sched",
        LAW,
        "Oxycodone is placed in which controlled substance schedule?",
        ["Schedule II", "Schedule III", "Schedule IV", "Schedule V"],
        0,
        "Oxycodone is a Schedule II opioid. Other Schedule II examples include morphine, fentanyl, hydromorphone, and amphetamine.",
    ),
    mc(
        "law-alprazolam-sched",
        LAW,
        "Alprazolam is placed in which controlled substance schedule?",
        ["Schedule IV", "Schedule II", "Schedule III", "Schedule V"],
        0,
        "Benzodiazepines such as alprazolam, diazepam, and lorazepam are Schedule IV. Zolpidem and tramadol are also Schedule IV.",
    ),
    mc(
        "law-testosterone-sched",
        LAW,
        "Testosterone is placed in which controlled substance schedule?",
        ["Schedule III", "Schedule II", "Schedule IV", "Schedule V"],
        0,
        "Anabolic steroids, including testosterone, are Schedule III. Ketamine and buprenorphine are also Schedule III examples.",
    ),
    mc(
        "law-form-222",
        LAW,
        "Which DEA form is used to order Schedule II controlled substances from a supplier?",
        ["DEA Form 222", "DEA Form 106", "DEA Form 41", "DEA Form 224"],
        0,
        "DEA Form 222, or its electronic equivalent through CSOS, orders Schedule II substances. Form 222a grants power of attorney to sign those forms.",
    ),
    mc(
        "law-form-106",
        LAW,
        "Which DEA form is used to report theft or significant loss of controlled substances?",
        ["DEA Form 106", "DEA Form 222", "DEA Form 224", "DEA Form 41"],
        0,
        "DEA Form 106 reports theft or significant loss. DEA Form 41 documents destruction, and Form 224 is used to register a pharmacy.",
    ),
    mc(
        "law-inventory-biennial",
        LAW,
        "How often must a registrant take a complete controlled substance inventory?",
        ["Every 2 years", "Every 6 months", "Every year", "Every 5 years"],
        0,
        "Federal law requires a biennial inventory, meaning every two years. Many states require more frequent counts, so know both.",
    ),
    mc(
        "law-records-2yr",
        LAW,
        "Under federal regulations, how long must controlled substance records generally be kept?",
        ["2 years", "6 months", "5 years", "10 years"],
        0,
        "Federal records must generally be kept for 2 years, though some states require longer. Inventory records and prescriptions follow specific rules.",
    ),
    mc(
        "law-emergency-cii",
        LAW,
        "An emergency oral Schedule II order must be followed by a written prescription within how many days?",
        ["7 days", "24 hours", "14 days", "30 days"],
        0,
        "For an emergency oral Schedule II order, the prescriber must provide a written prescription within 7 days, and the quantity is limited.",
    ),
    mc(
        "law-csa-1970",
        LAW,
        "Which federal law created the controlled substance schedules and the DEA registration system?",
        ["Controlled Substances Act of 1970", "Food, Drug, and Cosmetic Act of 1938", "Durham-Humphrey Amendment", "HIPAA"],
        0,
        "The Controlled Substances Act of 1970 established the five schedules and the framework enforced by the DEA.",
    ),
    mc(
        "law-hipaa-phi",
        LAW,
        "What does HIPAA primarily protect?",
        ["Protected health information", "Pharmacy inventory", "Controlled substance schedules", "Drug prices"],
        0,
        "HIPAA protects protected health information (PHI). Share only the minimum necessary information with authorized people.",
    ),
    mc(
        "law-pseudoephedrine",
        LAW,
        "Under the Combat Methamphetamine Epidemic Act, what is the daily sales limit for pseudoephedrine to one customer?",
        ["3.6 grams", "9 grams", "1 gram", "30 grams"],
        0,
        "The daily limit is 3.6 g, and the 30-day limit is 9 g. Sales require behind-the-counter storage, identification, and a written log.",
    ),
    mc(
        "law-dscsa",
        LAW,
        "What is the main purpose of the Drug Supply Chain Security Act (DSCSA)?",
        [
            "Track and verify prescription drugs through the supply chain",
            "Set the maximum price of generic drugs",
            "Regulate pharmacy technician certification",
            "Replace state pharmacy boards",
        ],
        0,
        "DSCSA requires an interoperable, electronic system to identify and trace prescription drugs, including serialization and verification with authorized trading partners.",
    ),
    mc(
        "law-fda-approval",
        LAW,
        "Which federal agency is responsible for approving new prescription drugs for marketing?",
        ["Food and Drug Administration", "Drug Enforcement Administration", "Centers for Medicare and Medicaid Services", "Occupational Safety and Health Administration"],
        0,
        "The FDA reviews and approves new drugs. The DEA enforces controlled substance laws, and CMS administers Medicare and Medicaid.",
    ),
]

QUESTIONS += [
    mc(
        "comp-usp797",
        COMP,
        "Which USP chapter sets standards for sterile compounding?",
        ["USP <797>", "USP <795>", "USP <800>", "USP <61>"],
        0,
        "USP <797> covers sterile compounding. USP <795> covers nonsterile compounding, and USP <800> covers hazardous drugs.",
    ),
    mc(
        "comp-usp795",
        COMP,
        "Which USP chapter sets standards for nonsterile compounding?",
        ["USP <795>", "USP <797>", "USP <800>", "USP <71>"],
        0,
        "USP <795> governs nonsterile compounding, including facilities, equipment, and beyond-use dates.",
    ),
    mc(
        "comp-usp800",
        COMP,
        "Which USP chapter addresses safe handling of hazardous drugs?",
        ["USP <800>", "USP <797>", "USP <795>", "USP <1176>"],
        0,
        "USP <800> sets requirements for handling hazardous drugs, including engineering controls, PPE, deactivation, and spill response.",
    ),
    mc(
        "comp-hazardous-hood",
        COMP,
        "Which primary engineering control is appropriate for sterile compounding of hazardous drugs?",
        ["A Class II biological safety cabinet or containment isolator", "A horizontal laminar airflow hood", "A fume hood in the general pharmacy", "An open benchtop with a face mask"],
        0,
        "Hazardous sterile drugs require containment, such as a Class II biological safety cabinet or a compounding aseptic containment isolator, to protect the worker and the product.",
    ),
    mc(
        "comp-hepa",
        COMP,
        "A HEPA filter removes what percentage of particles at least 0.3 micrometers in size?",
        ["99.97%", "95%", "90%", "99.999%"],
        0,
        "HEPA filters are rated to remove 99.97% of particles 0.3 micrometers or larger.",
    ),
    mc(
        "comp-iso5",
        COMP,
        "The direct compounding area of a sterile compounding hood should meet which ISO classification during use?",
        ["ISO 5", "ISO 7", "ISO 8", "ISO 9"],
        0,
        "The critical direct compounding area must be ISO 5. The surrounding buffer room is typically ISO 7, and the ante room relates to the buffer area.",
    ),
    mc(
        "comp-cstd",
        COMP,
        "Which device helps reduce occupational exposure to hazardous drugs during compounding?",
        ["Closed system transfer device", "Gravity set", "Tourniquet", "Nebulizer"],
        0,
        "Closed system transfer devices prevent transfer of hazardous drug contaminants between the vial, syringe, and tubing.",
    ),
    mc(
        "comp-clean-ipa",
        COMP,
        "Which agent is commonly used to disinfect surfaces in the sterile compounding area?",
        ["70% isopropyl alcohol", "Plain tap water", "10% bleach only", "Soap and water only"],
        0,
        "70% isopropyl alcohol is commonly used for disinfecting surfaces in the sterile compounding area, following the facility's written procedures.",
    ),
    mc(
        "comp-geometric-dilution",
        COMP,
        "When mixing two powders of very different amounts, which technique helps ensure an even mixture?",
        ["Geometric dilution", "Decanting", "Trituration in water", "Weighing only the larger powder"],
        0,
        "Geometric dilution mixes a small amount of the potent ingredient with an equal volume of diluent, then repeatedly adds more until the whole mixture is uniform.",
    ),
    mc(
        "comp-bud-oral-14d",
        COMP,
        "Under USP <795>, a water-containing oral compounded preparation made from nonsterile ingredients commonly has which beyond-use date when refrigerated?",
        ["14 days", "180 days", "1 year", "6 months"],
        0,
        "USP <795> commonly assigns a 14-day refrigerated beyond-use date to water-containing oral preparations. Always verify against the current USP chapter and your policy.",
    ),
    mc(
        "comp-hood-cert",
        COMP,
        "How often must primary engineering controls for sterile compounding be certified?",
        ["Every 6 months", "Every month", "Every 2 years", "Only when moved"],
        0,
        "USP <797> requires certification of primary engineering controls every 6 months, and after certain moves or repairs.",
    ),
    mc(
        "comp-csp",
        COMP,
        "What does CSP stand for in pharmacy compounding?",
        ["Compounded sterile preparation", "Certified safety protocol", "Controlled substance prescription", "Compounded semi-solid product"],
        0,
        "CSP means compounded sterile preparation. CSPs carry specific requirements for preparation, storage, and beyond-use dating.",
    ),
]

QUESTIONS += [
    mc(
        "safe-high-alert",
        SAFE,
        "Which of these is considered a high-alert medication?",
        ["Insulin", "Acetaminophen", "Amoxicillin", "Loratadine"],
        0,
        "High-alert medications carry a heightened risk of significant harm when used in error. Common examples include insulin, opioids, anticoagulants, and concentrated electrolytes.",
    ),
    mc(
        "safe-tall-man",
        SAFE,
        "What is the purpose of tall man lettering, such as hydrOXYzine and hydrALAZINE?",
        [
            "To help distinguish look-alike and sound-alike drug names",
            "To show the drug's controlled substance schedule",
            "To indicate the drug is expired",
            "To mark high-cost medications",
        ],
        0,
        "Tall man lettering highlights the differing parts of look-alike, sound-alike names to reduce selection errors.",
    ),
    mc(
        "safe-ismp",
        SAFE,
        "What does ISMP stand for?",
        ["Institute for Safe Medication Practices", "International Society of Medication Professionals", "Institute for Sterile Medication Preparation", "Independent Safety Monitoring Program"],
        0,
        "ISMP is the Institute for Safe Medication Practices. It publishes error reports, high-alert lists, and do-not-use abbreviations.",
    ),
    mc(
        "safe-do-not-use-u",
        SAFE,
        "Which abbreviation is on the do-not-use list and should be written out as the word unit?",
        ["U", "mL", "mg", "tab"],
        0,
        "The letter U can be mistaken for a zero or the number four, so write unit. Other do-not-use abbreviations include IU, QD, QOD, and MS.",
    ),
    mc(
        "safe-five-rights",
        SAFE,
        "Which set lists the five rights of medication administration?",
        [
            "Right patient, drug, dose, route, time",
            "Right patient, drug, prescriber, pharmacy, insurer",
            "Right drug, price, brand, refill, schedule",
            "Right dose, route, time, storage, disposal",
        ],
        0,
        "The five rights are patient, drug, dose, route, and time. Many organizations add right documentation and right reason.",
    ),
    mc(
        "safe-barcode",
        SAFE,
        "Barcode scanning during medication administration primarily helps prevent which error?",
        ["Selecting the wrong patient or medication", "Expired insurance claims", "Slow inventory turnover", "Incorrect drug pricing"],
        0,
        "Barcode medication administration verifies the patient and the medication against the order before administration.",
    ),
    mc(
        "safe-recall-class1",
        SAFE,
        "A Class I drug recall means which of the following?",
        [
            "Reasonable probability of serious adverse health consequences or death",
            "A minor labeling issue with no health risk",
            "A temporary or reversible health problem",
            "The drug is merely past its expiration date",
        ],
        0,
        "Class I is the most serious recall. Class II involves temporary or reversible harm, and Class III involves minor violations unlikely to cause harm.",
    ),
    mc(
        "safe-medwatch",
        SAFE,
        "Which FDA program is used to report serious adverse events and medication errors?",
        ["MedWatch", "DEA Form 106", "ISMP MERP only", "DSCSA"],
        0,
        "MedWatch is the FDA safety reporting program. Internal event reports and ISMP reports are also important.",
    ),
    mc(
        "safe-fridge-temp",
        SAFE,
        "What is the standard refrigerated temperature range for most medications?",
        ["2 to 8 degrees Celsius", "0 to 2 degrees Celsius", "8 to 15 degrees Celsius", "15 to 25 degrees Celsius"],
        0,
        "Refrigerated storage is generally 2 to 8 degrees Celsius (36 to 46 degrees Fahrenheit). Freezing can damage many medications.",
    ),
    mc(
        "safe-room-temp",
        SAFE,
        "What is the usual controlled room temperature range for medications?",
        ["20 to 25 degrees Celsius", "2 to 8 degrees Celsius", "0 to 10 degrees Celsius", "30 to 40 degrees Celsius"],
        0,
        "Controlled room temperature is generally 20 to 25 degrees Celsius (68 to 77 degrees Fahrenheit), with allowed excursions per the label.",
    ),
    mc(
        "safe-lasa-action",
        SAFE,
        "Which practice best reduces errors involving look-alike, sound-alike medications?",
        [
            "Separate storage, tall man lettering, and independent double checks",
            "Store all similar products side by side",
            "Use abbreviations whenever possible",
            "Skip the second check to save time",
        ],
        0,
        "LASA risks fall when similar names are separated, labeled with tall man lettering, and double-checked at high-risk steps.",
    ),
    mc(
        "safe-rca",
        SAFE,
        "What is the purpose of root cause analysis after a medication error?",
        [
            "Identify system weaknesses and prevent recurrence",
            "Determine which individual to punish",
            "Decide how to bill the patient",
            "Replace the need for incident reporting",
        ],
        0,
        "Root cause analysis focuses on systems and processes, not blame. The goal is to find and fix the underlying causes.",
    ),
    mc(
        "safe-sharps",
        SAFE,
        "Where should a used needle be placed?",
        ["Immediately in a puncture-resistant sharps container", "In the regular trash", "Recapped and placed in a pocket", "In a paper bag until the end of the shift"],
        0,
        "Used sharps go directly into a puncture-resistant, closable sharps container. Do not recap by hand unless the device requires it.",
    ),
]

QUESTIONS += [
    mc(
        "safe-hand-hygiene",
        SAFE,
        "What is the single most effective way to prevent the spread of infection in the pharmacy?",
        ["Hand hygiene", "Wearing a lab coat only", "Using scented lotion", "Keeping the lights on"],
        0,
        "Hand hygiene at the right moments is the most effective infection-control measure. Use soap and water or an alcohol-based hand rub per policy.",
    ),
    mc(
        "bill-awp",
        BILL,
        "What does AWP stand for in pharmacy reimbursement?",
        ["Average wholesale price", "Actual written prescription", "Annual wholesale payment", "Automated work profile"],
        0,
        "AWP is the average wholesale price, a published benchmark. Payers often reimburse at a percentage of AWP or another basis such as WAC or MAC.",
    ),
    mc(
        "bill-daw-claim",
        BILL,
        "A DAW code on a claim generally indicates what?",
        [
            "The brand product was dispensed as written",
            "The prescription was transferred",
            "The drug is controlled",
            "The claim was reversed",
        ],
        0,
        "DAW codes tell the payer why a brand was dispensed instead of a generic, often affecting reimbursement.",
    ),
    mc(
        "bill-prior-auth",
        BILL,
        "When is prior authorization usually required?",
        [
            "When the plan requires approval before covering a medication",
            "Whenever a generic is available",
            "Only for over-the-counter products",
            "When the patient pays cash",
        ],
        0,
        "Prior authorization is a coverage requirement. The prescriber submits clinical information so the plan can approve, deny, or require alternatives.",
    ),
    mc(
        "bill-formulary",
        BILL,
        "What is a formulary?",
        ["A list of medications covered by a health plan", "A count of controlled substances", "A type of compounding record", "A DEA registration form"],
        0,
        "A formulary is the plan's list of covered or preferred drugs, often organized into tiers that affect copays.",
    ),
    mc(
        "bill-ndc-identify",
        BILL,
        "What does an NDC identify?",
        ["A specific drug product and package", "A patient's insurance plan", "A prescriber's DEA number", "A pharmacy's license"],
        0,
        "The National Drug Code identifies the labeler, product, and package. It is used for billing and inventory.",
    ),
    mc(
        "bill-fifo",
        BILL,
        "What does first-in, first-out (FIFO) mean for inventory?",
        [
            "Use or sell older stock before newer stock",
            "Buy the newest product first",
            "Store the oldest product at the back",
            "Discard all stock on the first of the month",
        ],
        0,
        "FIFO rotation puts older stock in front so it is used first, reducing waste from expiration.",
    ),
    mc(
        "bill-reverse-distributor",
        BILL,
        "Which of these is typically used to handle expired or unwanted controlled substances?",
        ["A reverse distributor", "A retail wholesaler", "The regular trash", "A compounding pharmacy"],
        0,
        "A reverse distributor receives expired or unwanted controlled substances for return or destruction under DEA rules. DEA Form 41 documents destruction.",
    ),
    mc(
        "bill-copay",
        BILL,
        "What is a copay?",
        ["The fixed amount a patient pays for a covered prescription", "The total price of the drug", "The pharmacy's profit", "The manufacturer's rebate"],
        0,
        "A copay is the patient's fixed share. Coinsurance is a percentage, and a deductible is the amount paid before coverage begins.",
    ),
    mc(
        "care-npo",
        CARE,
        "What does NPO mean?",
        ["Nothing by mouth", "Normal postoperative order", "New prescription only", "No pain observed"],
        0,
        "NPO means nothing by mouth, usually before surgery or certain procedures.",
    ),
    mc(
        "care-pr-route",
        CARE,
        "Which route is abbreviated PR?",
        ["Rectal", "By mouth", "Sublingual", "Intramuscular"],
        0,
        "PR means per rectum. Suppositories and some enemas use this route.",
    ),
    mc(
        "care-sl-route",
        CARE,
        "Which route is abbreviated SL?",
        ["Sublingual", "Subcutaneous", "Intramuscular", "Intravenous"],
        0,
        "SL means sublingual, under the tongue. Subcutaneous is often abbreviated SubQ or SC.",
    ),
    mc(
        "care-subcut",
        CARE,
        "Where is a subcutaneous injection given?",
        ["Into the fatty tissue under the skin", "Into a muscle", "Into a vein", "Into the eyeball"],
        0,
        "Subcutaneous injections go into fatty tissue, often the abdomen or thigh. Insulin is commonly given this way.",
    ),
    mc(
        "care-first-pass-sl",
        CARE,
        "Which route avoids the first-pass effect through the liver?",
        ["Sublingual", "Oral", "Rectal (upper)", "Enteral"],
        0,
        "Sublingual absorption drains into the systemic circulation, avoiding the first-pass metabolism that oral drugs undergo.",
    ),
    mc(
        "care-enteric",
        CARE,
        "Why are some tablets enteric-coated?",
        [
            "To protect the stomach or delay release until the intestine",
            "To make them taste sweet",
            "To allow crushing and chewing",
            "To increase the dose",
        ],
        0,
        "Enteric coatings resist stomach acid and dissolve in the intestine. Do not crush or chew them unless the label says it is safe.",
    ),
    mc(
        "care-er",
        CARE,
        "What does the abbreviation ER or XR on a medication usually mean?",
        ["Extended release", "Extra refills", "Emergency route", "External use only"],
        0,
        "ER, XR, SR, and CR indicate modified-release products. They often must be swallowed whole and not crushed or chewed.",
    ),
    mc(
        "care-counseling",
        CARE,
        "Who is responsible for providing clinical medication counseling to patients?",
        ["The pharmacist", "The pharmacy technician alone", "The cashier", "The wholesaler"],
        0,
        "Pharmacists provide clinical counseling. Technicians can support the process and refer clinical questions to the pharmacist.",
    ),
    mc(
        "care-hipaa-violation",
        CARE,
        "Which action would violate patient confidentiality?",
        [
            "Discussing a patient's prescription with an unauthorized person",
            "Checking a prescription with the patient present",
            "Using the minimum necessary information to process a claim",
            "Following the pharmacy's HIPAA policy",
        ],
        0,
        "Only authorized people with a need to know may access protected health information. Sharing it unnecessarily violates confidentiality.",
    ),
    mc(
        "care-adherence",
        CARE,
        "Which practice best supports medication adherence?",
        [
            "Medication synchronization, reminders, and clear instructions",
            "Increasing the number of daily doses without discussion",
            "Discouraging questions about side effects",
            "Removing labels from containers",
        ],
        0,
        "Adherence improves with simplified schedules, refill synchronization, reminders, and clear, respectful communication.",
    ),
    mc(
        "care-nka",
        CARE,
        "What does NKA mean on a patient profile?",
        ["No known allergies", "New kidney assignment", "No known address", "Not keeping appointment"],
        0,
        "NKA means no known allergies. Document allergy information accurately and update it when patients report reactions.",
    ),
    mc(
        "care-btc",
        CARE,
        "Which product is commonly kept behind the counter and requires identification under federal law?",
        ["Pseudoephedrine", "Acetaminophen", "Vitamin C", "Sunscreen"],
        0,
        "Pseudoephedrine is a behind-the-counter product regulated by the Combat Methamphetamine Epidemic Act, with sales limits, ID checks, and a logbook.",
    ),
]

STUDY = {}

STUDY[PHARM] = """
Core drug classes and suffixes:
  -olol beta blocker, -pril ACE inhibitor, -sartan ARB, -dipine calcium channel blocker
  -statin HMG-CoA reductase inhibitor, -prazole proton pump inhibitor
  -mycin macrolide or aminoglycoside, -cycline tetracycline, -floxacin fluoroquinolone
  -azepam and -azolam benzodiazepine, -oxetine SSRI

High-yield monitoring:
  Warfarin: INR; antidote vitamin K.
  Unfractionated heparin: aPTT; antidote protamine sulfate.
  Insulin: blood glucose; know rapid, short, intermediate, and long types.
  Metformin: renal function; hold before contrast if directed.
  Digoxin: drug level and potassium; toxicity causes nausea and visual changes.
  Furosemide: potassium; can cause hypokalemia.
  Levothyroxine: TSH; take on an empty stomach, separate from calcium and iron.

Counseling points:
  Complete antibiotic courses. Fluoroquinolones: separate from antacids and dairy.
  Do not crush enteric-coated or extended-release products unless labeled.
  Corticosteroids: taper long-term therapy. NSAIDs: GI and renal risks.
  Opioids: constipation and respiratory depression; naloxone reverses overdose.
  Acetaminophen: liver injury; N-acetylcysteine is the antidote.

Know common side effects, interactions, and the schedule of controlled drugs.
"""

STUDY[CALC] = """
Essential conversions:
  1 kg = 2.2 lb          1 g = 1000 mg        1 mg = 1000 mcg
  1 L = 1000 mL          1 tsp = 5 mL          1 tbsp = 15 mL
  1 oz = 30 mL           1 kg = 1000 g

Days supply:
  quantity dispensed / amount used per day
  Example: 60 tablets, 1 tab BID = 2/day, so 60 / 2 = 30 days.

Quantity to dispense:
  amount per day x number of days
  Example: 2 caps TID = 6/day; 6 x 10 days = 60 caps.

IV flow rate:
  mL/hour = total volume / hours
  gtt/min = (volume in mL x drop factor) / minutes

Concentration and dilution:
  concentration = amount / volume
  C1 x V1 = C2 x V2
  1:1000 means 1 g per 1000 mL, or 1 mg/mL
  Percent w/v means grams per 100 mL; 5% = 50 mg/mL

Weight-based dosing:
  dose = mg/kg/day x weight, then divide by number of doses per day.

Temperature:
  F = (C x 9/5) + 32

Round only at the end, and check whether the question asks for a rate,
a volume, a number of tablets, or a number of days.
"""

STUDY[RX] = """
Parts of a prescription:
  patient name and address, date, drug name, strength, dosage form,
  quantity, directions (sig), refills, prescriber name and credentials.

Common sig codes:
  PO by mouth, PR by rectum, SL under the tongue, SubQ subcutaneous
  QD once daily (avoid), BID twice daily, TID three times daily,
  QID four times daily, QHS at bedtime, QAM every morning
  AC before meals, PC after meals, PRN as needed
  gtt drop, tab tablet, cap capsule, susp suspension, ung ointment
  OD right eye, OS left eye, OU both eyes

DEA number check digit:
  Add digits 1, 3, and 5. Add digits 2, 4, and 6, then double that sum.
  Add the two results; the last digit must equal the seventh digit.

NDC: labeler, product, package (formats such as 4-4-2, 5-3-2, 5-4-1).
DAW: dispense as written. Refills: CII none; CIII to V up to 5 in 6 months.

Always clarify unclear or unsafe directions with the pharmacist.
"""

STUDY[LAW] = """
Controlled substance schedules:
  I    no accepted medical use, high abuse (heroin, LSD)
  II   high abuse, severe dependence (oxycodone, morphine, fentanyl,
       amphetamine, methadone); no refills
  III  moderate (testosterone, ketamine, buprenorphine, Tylenol #3)
  IV   lower (benzodiazepines, zolpidem, tramadol)
  V    lowest (some codeine cough preparations, pregabalin)

Key DEA forms:
  222   order Schedule II drugs (CSOS is the electronic version)
  222a  power of attorney to sign Form 222
  106   report theft or significant loss
  41    destruction record
  224   new pharmacy registration

Records: biennial inventory every 2 years; federal records generally 2 years.
Emergency oral CII: written prescription within 7 days.

Other federal rules:
  HIPAA protects PHI; use the minimum necessary.
  Pseudoephedrine: 3.6 g/day and 9 g/30 days; behind the counter; ID and log.
  DSCSA: trace and verify prescription drugs through the supply chain.
  FDA approves drugs and issues recalls; DEA enforces controlled substances.
  Recall classes: I serious harm or death, II temporary or reversible, III minor.

State law can be stricter than federal law. Know your state board rules.
"""

STUDY[COMP] = """
USP chapters:
  <795> nonsterile compounding
  <797> sterile compounding
  <800> hazardous drug handling

Sterile compounding:
  Critical direct compounding area must be ISO 5.
  HEPA filters remove 99.97% of particles 0.3 micrometers or larger.
  Primary engineering controls are certified every 6 months.
  Use proper hand hygiene, garb, and disinfection with 70% isopropyl alcohol.
  Aseptic technique: keep airflow undisturbed, swab ports, do not touch sterile parts.

Hazardous drugs:
  Use a Class II biological safety cabinet or containment isolator.
  Use closed system transfer devices, PPE, and a spill kit.
  Follow deactivation, decontamination, and disposal procedures.

Nonsterile compounding:
  Use an accurate balance, graduates, spatulas, and mortar and pestle.
  Use geometric dilution for powders of unequal amounts.
  Follow the master formulation record and document the compound.

Beyond-use dates depend on the preparation, preservative, storage, and
current USP chapter. Always verify against the current standard and
your pharmacy's policy.
"""

STUDY[SAFE] = """
High-alert medications: insulin, opioids, anticoagulants, concentrated
electrolytes, chemotherapy, and neuromuscular blockers.

Look-alike, sound-alike (LASA) names: use tall man lettering, separate
storage, and independent double checks. Examples: hydrOXYzine versus
hydrALAZINE, glipiZIDE versus glyBURIDE.

Five rights: right patient, drug, dose, route, and time. Many add
documentation and reason.

Do-not-use abbreviations: write out unit instead of U, international
units instead of IU, daily instead of QD, every other day instead of
QOD, and use complete drug names instead of MS or MSO4.

Error prevention:
  Barcode scanning and smart pumps reduce wrong-patient and dosing errors.
  Report errors and near misses without blame.
  Root cause analysis looks for system causes and prevents recurrence.
  Report serious adverse events to FDA MedWatch.

Storage temperatures:
  Refrigerator 2 to 8 C (36 to 46 F)
  Controlled room temperature 20 to 25 C (68 to 77 F)
  Protect medications from light, heat, and moisture as labeled.

Infection control: hand hygiene is the most effective measure. Use PPE,
clean work surfaces, and dispose of sharps immediately in a sharps container.
"""

STUDY[BILL] = """
Common reimbursement terms:
  Premium: amount paid for insurance coverage.
  Deductible: amount paid before coverage begins.
  Copay: fixed patient share. Coinsurance: percentage patient share.
  Formulary: plan's covered or preferred drug list, often with tiers.
  Prior authorization: plan approval required before coverage.
  Step therapy: try preferred drugs first.
  Quantity limit: maximum covered amount per period.
  DUR: drug utilization review for safety and appropriateness.

Claim terms:
  NDC identifies the product and package.
  DAW means dispense as written.
  Adjudication processes the claim; reversal cancels a submitted claim.
  Rejections have codes that explain what to fix.
  Coordination of benefits (COB) handles multiple plans.

Inventory:
  FIFO: first in, first out, so older stock is used first.
  Rotate stock and check expiration dates regularly.
  Receiving and storage follow label requirements and DSCSA.
  Expired or unwanted controlled substances go to a reverse distributor,
  with destruction documented on DEA Form 41.
"""

STUDY[CARE] = """
Terminology and routes:
  PO by mouth, PR by rectum, SL sublingual, SubQ subcutaneous,
  IM intramuscular, IV intravenous, topical on the skin,
  ophthalmic eye, otic ear, nasal nose, inhaled into the lungs.
  NPO nothing by mouth, NKA no known allergies, PRN as needed.

Dosage forms:
  tablet, capsule, solution, suspension, syrup, elixir, emulsion,
  ointment, cream, gel, lotion, paste, suppository, patch,
  inhaler, nebulizer solution, vial, ampule, prefilled syringe, IV bag.

Modified release: ER, XR, SR, CR, and DR usually must not be crushed
or chewed unless the label says it is safe.

Communication and safety:
  Pharmacists provide clinical counseling; technicians refer questions.
  Use plain language and confirm understanding with teach-back.
  Protect privacy under HIPAA; share only the minimum necessary.
  Support adherence with reminders, pill organizers, and medication sync.
  Ask about allergies, pregnancy, breastfeeding, and other medications.
  Be respectful and culturally aware; use qualified interpreters when needed.
"""

def term_width():
    return min(max(shutil.get_terminal_size((80, 24)).columns, 40), 88)


def wrap(text, width, indent=""):
    return textwrap.fill(
        text, width=width, initial_indent=indent, subsequent_indent=indent
    )


def clear_screen():
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


def normalize(text):
    text = text.strip().lower()
    text = text.replace(",", "")
    text = re.sub(r"\s+", " ", text)
    return text.rstrip(".")


def is_typed_correct(question, raw):
    n = normalize(raw)
    accepted = [normalize(question["answer_text"])]
    accepted += [normalize(a) for a in question.get("accept", [])]
    if n in accepted:
        return True
    try:
        expected = float(question["answer_text"].split()[0])
    except (ValueError, IndexError):
        return False
    match = re.search(r"-?\d+(?:\.\d+)?", raw.replace(",", ""))
    if match:
        return abs(float(match.group()) - expected) < 1e-6
    return False


class QuitTest(Exception):
    pass


def ask_question(question, width):
    print()
    print(color("bold", "[" + question["category"] + "]"))
    print(wrap(question["question"], width, "  "))
    choices = question.get("choices")
    letters = "abcd"
    if choices:
        for i, choice in enumerate(choices):
            print(
                textwrap.fill(
                    choice,
                    width=width,
                    initial_indent="    " + letters[i] + ") ",
                    subsequent_indent="       ",
                )
            )
        while True:
            raw = input(color("cyan", "  Your answer (a-d, skip, quit): ")).strip()
            low = raw.lower()
            if low in ("quit", "q"):
                raise QuitTest
            if low in ("skip", "s"):
                correct = False
                break
            if len(low) == 1 and low in letters[: len(choices)]:
                correct = letters.index(low) == question["answer"]
                break
            if low.isdigit() and 1 <= int(low) <= len(choices):
                correct = int(low) - 1 == question["answer"]
                break
            if any(normalize(raw) == normalize(c) for c in choices):
                correct = normalize(raw) == normalize(choices[question["answer"]])
                break
            print("  Enter a letter, the option number, skip, or quit.")
        correct_text = choices[question["answer"]]
    else:
        raw = input(color("cyan", "  Your answer (skip, quit): ")).strip()
        low = raw.lower()
        if low in ("quit", "q"):
            raise QuitTest
        if low in ("skip", "s"):
            correct = False
        else:
            correct = is_typed_correct(question, raw)
        correct_text = question["answer_text"]

    if correct:
        print(color("green", "  Correct."))
    else:
        print(color("red", "  Incorrect.") + " Correct answer: " + correct_text)
    print()
    print(wrap(question["explanation"], width, "  "))
    print()
    input(color("dim", "  Press Enter to continue..."))
    return correct


def save_progress(progress):
    data = {
        "mastered": sorted(progress["mastered"]),
        "stats": progress["stats"],
    }
    try:
        with open(PROGRESS_FILE, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    except OSError as error:
        print(color("yellow", "Could not save progress: " + str(error)))


def load_progress():
    empty = {
        "mastered": set(),
        "stats": {"attempts": 0, "correct": 0, "wrong": 0},
    }
    if not os.path.exists(PROGRESS_FILE):
        return empty
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return empty
    if not isinstance(data, dict):
        return empty
    mastered = data.get("mastered", [])
    if not isinstance(mastered, list):
        mastered = []
    stats = data.get("stats", {})
    if not isinstance(stats, dict):
        stats = {}
    return {
        "mastered": set(str(x) for x in mastered),
        "stats": {
            "attempts": int(stats.get("attempts", 0)),
            "correct": int(stats.get("correct", 0)),
            "wrong": int(stats.get("wrong", 0)),
        },
    }


def category_counts(progress):
    counts = {}
    for category in CATEGORIES:
        total = sum(1 for q in QUESTIONS if q["category"] == category)
        done = sum(
            1
            for q in QUESTIONS
            if q["category"] == category and q["id"] in progress["mastered"]
        )
        counts[category] = (done, total)
    return counts


def run_mastery(questions, label, progress):
    mastered = progress["mastered"]
    total_ids = {q["id"] for q in questions}
    pool = [q for q in questions if q["id"] not in mastered]
    print()
    print(color("bold", "Mastery test: " + label))
    if not pool:
        print(
            color(
                "green",
                "All "
                + str(len(questions))
                + " questions in this set are already mastered. Use reset to review them.",
            )
        )
        input(color("dim", "Press Enter to return to the menu..."))
        return
    random.shuffle(pool)
    by_id = {q["id"]: q for q in questions}
    queue = [q["id"] for q in pool]
    first_seen = {}
    session_attempts = 0
    width = term_width()
    print(
        str(len(pool))
        + " question(s) to master. Missed questions return later. Answer every one correctly to finish."
    )
    while queue:
        qid = queue.pop(0)
        question = by_id[qid]
        session_attempts += 1
        try:
            correct = ask_question(question, width)
        except QuitTest:
            print()
            print(color("yellow", "Test paused. Mastered questions are saved."))
            input(color("dim", "Press Enter to return to the menu..."))
            return
        progress["stats"]["attempts"] += 1
        if correct:
            progress["stats"]["correct"] += 1
            progress["mastered"].add(qid)
            if qid not in first_seen:
                first_seen[qid] = True
            save_progress(progress)
            done = len(mastered & total_ids)
            print(
                color(
                    "green",
                    "  Mastered "
                    + str(done)
                    + "/"
                    + str(len(questions))
                    + ". "
                    + str(len(queue))
                    + " still in the queue.",
                )
            )
        else:
            progress["stats"]["wrong"] += 1
            if qid not in first_seen:
                first_seen[qid] = False
            queue.append(qid)
            print(
                color(
                    "yellow",
                    "  This one will come back. "
                    + str(len(queue))
                    + " question(s) left in the queue.",
                )
            )
    first_try = sum(1 for value in first_seen.values() if value)
    print()
    print(color("green", "All questions in this set are mastered."))
    print(
        "  Session attempts: "
        + str(session_attempts)
        + "   First-try correct: "
        + str(first_try)
        + "/"
        + str(len(first_seen))
    )
    input(color("dim", "Press Enter to return to the menu..."))


def show_study():
    print()
    print(color("bold", "Study guide"))
    for i, category in enumerate(CATEGORIES, 1):
        print("  " + str(i) + ". " + category)
    print("  b. Back")
    raw = input(color("yellow", "Choose a topic: ")).strip().lower()
    if raw in ("", "b", "back"):
        return
    if raw.isdigit() and 1 <= int(raw) <= len(CATEGORIES):
        category = CATEGORIES[int(raw) - 1]
        clear_screen()
        print(color("bold", category))
        print("=" * len(category))
        print(STUDY[category])
        input(color("dim", "Press Enter to return to the menu..."))


def choose_category():
    print()
    for i, category in enumerate(CATEGORIES, 1):
        print("  " + str(i) + ". " + category)
    raw = input(color("yellow", "Choose a topic number: ")).strip()
    if raw.isdigit() and 1 <= int(raw) <= len(CATEGORIES):
        return CATEGORIES[int(raw) - 1]
    print(color("red", "Invalid topic number."))
    return None


def show_progress(progress):
    ids = {q["id"] for q in QUESTIONS}
    done = len(progress["mastered"] & ids)
    print()
    print(color("bold", "Progress"))
    print("  Mastered " + str(done) + "/" + str(len(QUESTIONS)) + " questions.")
    counts = category_counts(progress)
    for category in CATEGORIES:
        d, t = counts[category]
        print("    " + str(d).rjust(2) + "/" + str(t).ljust(2) + "  " + category)
    stats = progress["stats"]
    print()
    print(
        "  Lifetime attempts: "
        + str(stats["attempts"])
        + "   correct: "
        + str(stats["correct"])
        + "   wrong: "
        + str(stats["wrong"])
    )
    if stats["attempts"]:
        accuracy = 100.0 * stats["correct"] / stats["attempts"]
        print("  Overall accuracy: " + str(round(accuracy, 1)) + "%")
    input(color("dim", "Press Enter to return to the menu..."))


def reset_progress(progress):
    print()
    print(color("bold", "Reset mastery"))
    for i, category in enumerate(CATEGORIES, 1):
        print("  " + str(i) + ". " + category)
    print("  a. All topics")
    raw = input(color("yellow", "Which set should be reset? ")).strip().lower()
    if raw in ("a", "all"):
        ids = {q["id"] for q in QUESTIONS}
        label = "all topics"
    elif raw.isdigit() and 1 <= int(raw) <= len(CATEGORIES):
        category = CATEGORIES[int(raw) - 1]
        ids = {q["id"] for q in QUESTIONS if q["category"] == category}
        label = category
    else:
        print(color("red", "Invalid choice."))
        return
    confirm = input("Reset mastery for " + label + "? [y/N] ").strip().lower()
    if confirm not in ("y", "yes"):
        print(color("dim", "Canceled."))
        return
    progress["mastered"] -= ids
    save_progress(progress)
    print(color("green", "Reset complete."))
    input(color("dim", "Press Enter to return to the menu..."))


def show_exam_overview():
    clear_screen()
    print(color("bold", "Exam overview and study plan"))
    print("=" * 30)
    print(
        """
The PTCB Pharmacy Technician Certification Exam (PTCE) is computer based
and multiple choice. Check ptcb.org for the current exam blueprint, number
of questions, time limit, eligibility requirements, and passing score,
because these can change.

Content domains commonly covered:
  1. Medications
  2. Federal requirements
  3. Patient safety and quality assurance
  4. Order entry and processing

How to use this trainer:
  - Work one topic at a time, then mix all topics together.
  - Every missed question returns until you answer it correctly.
  - Read each explanation, even after a correct answer.
  - Study the guide for a topic, then take its mastery test the same day.
  - Review the guide again the next day, then retake missed questions.

High-value study habits:
  - Practise calculations daily: days supply, IV rates, dilutions, percentages.
  - Learn the top drug classes, common side effects, and monitoring labs.
  - Memorize sig codes, DEA forms, schedules, and record retention.
  - Know USP <795>, <797>, <800> at a high level.
  - Know high-alert meds, LASA names, do-not-use abbreviations, and storage temps.
  - Understand billing terms, NDC, DAW, and inventory rotation.
  - Get plenty of sleep and simulate exam timing with mixed practice.

This is an independent study aid, not affiliated with PTCB, and the
content is not medical advice. Laws, exam content, and USP standards
change, so verify with official PTCB materials, current USP chapters,
and your state board of pharmacy.
"""
    )
    input(color("dim", "Press Enter to return to the menu..."))


def print_banner(progress):
    ids = {q["id"] for q in QUESTIONS}
    done = len(progress["mastered"] & ids)
    print()
    print(color("bold", "  PTCB Mastery Trainer"))
    print(color("dim", "  Practice until every question is correct."))
    print(
        color(
            "dim",
            "  Mastered "
            + str(done)
            + "/"
            + str(len(QUESTIONS))
            + "   Progress saved in "
            + PROGRESS_FILE,
        )
    )
    print("  " + "-" * 56)


def main_menu(progress):
    while True:
        clear_screen()
        print_banner(progress)
        print()
        print("  1. Study guide")
        print("  2. Mastery test: all topics")
        print("  3. Mastery test: one topic")
        print("  4. Progress and statistics")
        print("  5. Reset mastery")
        print("  6. Exam overview and study plan")
        print("  q. Quit")
        raw = input(color("yellow", "\nChoose an option: ")).strip().lower()
        if raw in ("q", "quit", "exit"):
            print(color("dim", "Keep studying. Good luck on the exam."))
            return
        if raw == "1":
            show_study()
        elif raw == "2":
            run_mastery(QUESTIONS, "all topics", progress)
        elif raw == "3":
            category = choose_category()
            if category:
                subset = [q for q in QUESTIONS if q["category"] == category]
                run_mastery(subset, category, progress)
        elif raw == "4":
            show_progress(progress)
        elif raw == "5":
            reset_progress(progress)
        elif raw == "6":
            show_exam_overview()
        else:
            print(color("red", "Unknown option. Choose 1-6 or q."))
            input(color("dim", "Press Enter to continue..."))


def main():
    progress = load_progress()
    clear_screen()
    print_banner(progress)
    print(
        color(
            "yellow",
            "\n  Study aid only. Verify current PTCB content, laws, and USP standards.",
        )
    )
    input(color("dim", "  Press Enter to begin..."))
    main_menu(progress)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n" + color("dim", "Session ended. Progress is saved."))
