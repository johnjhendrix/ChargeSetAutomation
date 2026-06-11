import re
import pyperclip
import os
from PyPDF2 import PdfReader

SECTION_KEYWORDS = ["Sutures", "Medications", "Instruments", "Supplies"]

REPLACEMENTS = {
    "FOAM EGGCRATE ARM FP-ARMB1": "FOAM EGGCRATE ARM",
    "STYLET 14FR IS14L": "STYLET 14FR",
    "ORAL AIRWAY {SHARN} #8 1-1505-80": "ORAL AIRWAY (SHARN) #8",
    "FLEX EXTENSION KIT 37IN XF37": "FLEX EXTENSION KIT 37IN",
    "UNIVERSAL PACK DYNJP1050": "UNIVERSAL PACK",
    "SHEET LARGE 9446": "SHEET LARGE",
    "STERI DRAPE 1016 {HIP}": "STERI DRAPE 1016 (HIP)",
    "TOWEL SURGICAL 4PK 28700-004": "TOWEL SURGICAL 4PK",
    "DRAIN JP SUCTION RESERVOIR SU130-1305": "DRAIN JP SUCTION RESERVOIR",
    "SYRINGE 50CC LUER-LOK BF309653": "SYRINGE 50CC LUER-LOK",
    "FLUID DECANTER FOR BAG 9 TUBE": "FLUID DECANTER FOR BAG 9",
    "TUBING LIPOSUCTION B5558": "TUBING LIPOSUCTION",
    "SMOKE EVACUATION ATTACHMENT E3510A": "SMOKE EVACUATION ATTACHMENT",
    "LAP SPONGE 18X18 23250-400A": "LAP SPONGE 18X18",
    "STOCKINETTE PRE-CUT 4 X36 23657-543": "STOCKINETTE PRE-CUT 4 X36",
    "MINI KIT 4FM100SBBL": "MINI KIT",
    "BLADE #10 D2865-10": "BLADE #10",
    "MEGADYN 6.5 BLD 0014": "MEGADYN 6.5",
    "GAUZE KERLIX 6 PLY FLUFF ROLL 6715-": "GAUZE KERLIX 6 PLY FLUFF ROLL",
    "KLING CONFORM BANDAGE 3 2232": "KLING CONFORM BANDAGE 3",
    "BIOPATCH JJ4150": "BIOPATCH",
    "FOAM HEAD REST SLOTTED FP-HEADSL": "FOAM HEAD REST SLOTTED",
    "SHEET CHEST/BREAST 29420": "SHEET CHEST/BREAST",
    "STERI DRAPE 1000 M1000": "STERI DRAPE 1000",
    "BLADE CLIPPER BLUE 4406": "BLADE CLIPPER BLUE",
    "SYRINGE 3CC W/NEEDLE 23G 1 1/2 BF309589": "SYRINGE 3CC W/NEEDLE 23G 1 1/2",
    "SYRINGE 20CC LUER-LOK BF302830": "SYRINGE 20CC LUER-LOK",
    "PREP TRAY GEL DYND70356": "PREP TRAY GEL",
    "STERI DRAPE IOBAN LG 6650EZ": "STERI DRAPE IOBAN LG",
    "TABLE COVER 44X76 8376": "TABLE COVER 44X76",
    "TAPE MEDIPORE 4IN M2864": "TAPE MEDIPORE 4IN",
    "ET ORAL RAE CUFFED 6.5 76265": "ET ORAL RAE CUFFED 6.5",
    "STERI DRAPE IOBAN SM M6640EZ": "STERI DRAPE IOBAN SM",
    "MANIFOLD 4 PORT 0702-020-000": "MANIFOLD 4 PORT",
    "TAPE MICROFOAM 4 M1528-4": "TAPE MICROFOAM 4",
    "KIT INSERTION PERC AR-1923PK": "KIT INSERTION PERC",
    "CANNULA BUTTON 10MMX4CM AR-6592-10-40": "CANNULA BUTTON 10MMX4CM",
    "CANNULA BUTTON 10MMX5CM AR-6592-10-50": "CANNULA BUTTON 10MMX5CM",
    "NEEDLE 25GA 1 1/2 1188825112": "NEEDLE 25GA 1 1/2",
    "NEEDLE SCORPION MULTIFIRE AR-13999HDN": "NEEDLE SCORPION MULTIFIRE",
    "VIAL DECANTER 6 DYNJDEC06": "VIAL DECANTER 6",
    "STERISTRIP 1/2X4 CLEAR R1547": "STERISTRIP 1/2X4 CLEAR",
    "MONOCRYL 4-0 PS-2 18 Y496G": "MONOCRYL 4-0 PS-2 18",
    "PLASTER SPLINT 3X15 JJ7390": "PLASTER SPLINT 3X15",
    "PLASTER SPLINT 4X15 JJ7391": "PLASTER SPLINT 4X15",
    "PLASTER SPLINT 5X30 JJ7392": "PLASTER SPLINT 5X30",
    "COBAN STERILE 3 M2083S": "COBAN STERILE 3",
    "BIPOLAR CORD DISPOSABLE 135166": "BIPOLAR CORD DISPOSABLE",
    "NEEDLE SPINAL 18G x 3.5 333350": "NEEDLE SPINAL 18G x 3.5",
    "SYRINGE 3CC LUER-LOK 309657": "SYRINGE 3CC LUER-LOK",
    "SYRINGE 5CC LUER-LOK BF309646A": "SYRINGE 5CC LUER-LOK",
    "STOCKINETTE 6 DELTA-NET JJ6866": "STOCKINETTE 6",
    "BLADE 10 PERSONNA 73-0410": "BLADE 10 PERSONNA",
    "TEGADERM 4X4 M1626W": "TEGADERM 4X4",
    "PDS 2-0 CT-2 VIOLET Z333H {TFCC ONLY}": "PDS 2-0 CT-2 VIOLET Z333H",
    "IV INTERLINK SYSTEM 3C0062": "IV INTERLINK SYSTEM",
    "DRAPE U SPLIT 8476": "DRAPE U SPLIT",
    "STOCKINETTE BIAS 4X4YD 23646-144": "STOCKINETTE BIAS 4X4YD",
    "CONTAINER SPECIMEN CHB13903": "CONTAINER SPECIMEN",
    "NEEDLE FREE MAYO 217003 {TR}": "NEEDLE FREE MAYO 217003",
    "STOCKINETTE PRECUT 6 X54 NON22425": "STOCKINETTE PRECUT 6 X54",
    "STERI DRAPE 1015 M1015A": "STERI DRAPE 1015",
    "TEGADERM 2 3/8 X 2 3/4 M1624WA": "TEGADERM 2 3/8 X 2 3/4",
    "TELFA 3X4 2132-": "TELFA 3X4",
    "SYRINGE 10CC W/CANNULA BF303348": "SYRINGE 10CC W/CANNULA",
    "WEBRIL 2 STERILE 2283-": "WEBRIL 2",
    "EKG ELECTRODES PEDI 31439725": "EKG ELECTRODES PEDI",
    "MONOCRYL 4-0 P-3 Y494G": "MONOCRYL 4-0 P-3",
    "TOWEL W ADHESIVE 7553": "TOWEL W ADHESIVE",
    "BLADE 15 D2865-12": "BLADE 15",
    "EZ CLEAN 2.5 6.4CM LENGH MEGADYN ME0012": "EZ CLEAN 2.5",
    "STRAP SAFETY SS-100": "STRAP SAFETY",
    "NEEDLE 20GA 1 BF305175": "NEEDLE 20GA 1",
    "FIBERWIRE 2 AR-7201": "FIBERWIRE 2",
    "SUTURETAPE 1.3MM AR-7500": "SUTURETAPE",
    "CANNULA KIT AR-6540": "CANNULA KIT",
    "NEEDLE 18GA 1 1/2 BF305196": "NEEDLE 18GA 1 1/2",
    "WEBRIL 4 STERILE 2502-": "WEBRIL 4",
    "BLADE 11 371111": "BLADE 11",
    "WEBRIL 3 STERILE 2394-": "WEBRIL 3",
    "NASAL CANNULA CO2 SALTE 4707-25": "NASAL CANNULA CO2 SALTE",
    "MASK PEDI SIZE 2": "MASK PEDI",
    "FIBERWIRE 2 AR-7200": "FIBERWIRE 2",
    "MONOCRYL 2-0 CT-1 Y339H": "MONOCRYL 2-0 CT-1",
    "ETHIBOND 3-0 RB1 30 X872H": "ETHIBOND 3-0 RB1 30",
    "WEBRIL 4 UNSTERILE 3175-": "WEBRIL 4",
    "PLASTER ROLL 3 JJ7363": "PLASTER ROLL 3",
    "PLASTER ROLL 4 JJ7367": "PLASTER ROLL 4",
    "PLASTER ROLL 2 JJ7362": "PLASTER ROLL 2",
    "K WIRE DOUBLE END TROCAR .035 OM71-0022": "K WIRE DOUBLE END TROCAR .035",
    "K WIRE DOUBLE END TROCAR .045 OM71-0023": "K WIRE DOUBLE END TROCAR .045",
    "K WIRE DOUBLE END TROCAR .062 OM71-0025": "K WIRE DOUBLE END TROCAR .062",
    "DRAPE SHOULDER BEACH CHAIR 29369": "DRAPE SHOULDER BEACH CHAIR",
    "TAPE MICROFOAM 3 M1528-3": "TAPE MICROFOAM 3",
    "MEGADYN 2.75 BLD 0013M": "MEGADYN 2.75",
    "DRAPE C-ARM LARGE 22-22505H": "DRAPE C-ARM LARGE",
    "TEGADERM 6X8 M1628": "TEGADERM 6X8",
    "POSITIONER {S&N} SPIDER 7210570": "POSITIONER (S&N) SPIDER 7210570",
    "SYRINGE 10CC CONTROL PLASTIC BF309695": "SYRINGE 10CC CONTROL PLASTIC",
    "FIBERTAPE AR-7237-17N": "FIBERTAPE",
    "ELECTRODE EDGE COATED 4 SNGL USE E1455": "ELECTRODE EDGE COATED 4",
    "STERI DRAPE 1010 M1010": "STERI DRAPE 1010",
    "PACK EXTREMITY 29189": "PACK EXTREMITY",
    "VICRYL 3-0 STRANDS J110T": "VICRYL 3-0 STRANDS",
    "MONOCRYL 2-0 CT-1 Y945H": "MONOCRYL 2-0 CT-1 Y945H",
    "SILK 5-0 P-3 18 BLACK 640G": "SILK 5-0 P-3 18",
    "PDS 5-0 P-3 {CLEAR} Z493G": "PDS 5-0 P-3 (CLEAR)",
    "QUILL MONODERM SZ 2-0 14X14 YA-1012Q": "QUILL MONODERM SZ 2-0",
    "PACK NSR SEN41NSSUN": "PACK NSR",
    "TEGADERM 8X12 M1629": "TEGADERM 8X12",
    "BOVIE PENCIL W/HOLSTER E2516H": "BOVIE PENCIL W/HOLSTER",
    "NEEDLE 27GA 1/2 BF305109": "NEEDLE 27GA",
    "EYE MASK SWISS 40-110": "EYE MASK SWISS",
    "NEEDLE 18GA 1 1/2 FILTER 11811022F": "NEEDLE 18GA 1 1/2 FILTER 11811022F",
    "DRAIN JP {BLAKE} 10FR ROUND HUBLESS": "DRAIN JP (BLAKE) 10FR ROUND HUBLESS",
    "NEEDLE 30GA 1 BF305128": "NEEDLE 30GA 1",
    "DRAPE BILATERAL LIMB 29416": "DRAPE BILATERAL LIMB",
    "PACK ARTHROSCOPY SOP41ARSUZ": "PACK ARTHROSCOPY",
    "STOCKINETTE STERILE LRG 1586": "STOCKINETTE",
    "CUTTER BONE COOLCUT AR-8400BC": "CUTTER BONE COOLCUT",
    "PACK SCHEINBERG HIP SCOPE SOP41AHSUB": "PACK SCHEINBERG HIP SCOPE", 
    "STERI DRAPE {HIP} M1014": "STERI DRAPE (HIP) M1014",
    "TOTAL MOP POROUS HIP {DEPUY} CAP 9632087": "TOTAL MOP POROUS HIP (DEPUY) CAP 9632087",
    "STOCKINETTE BIAS 6X4YD 23646-164": "STOCKINETTE BIAS 6X4YD",
    "CEMENT BONE 3092040": "CEMENT BONE",
    "BLADE SAGITTAL 6125-097-090": "BLADE SAGITTAL",
    "NASAL CANNULA O2 001365": "NASAL CANNULA",
    "SWABSTICK BETADINE 23405-015": "SWABSTICK BETADINE 23405-015",
    "DRAPE {OR SPECIFIC} BACK TABLE": "DRAPE (OR SPECIFIC) BACK TABLE",
    "MED 6.5 INS BLD E1455-6": "MED 6.5",

}

def list_pdfs():
    return [f for f in os.listdir() if f.lower().endswith(".pdf")]

def choose_pdf(files):
    print("\nAvailable PDFs:\n")
    for i, f in enumerate(files):
        print(f"{i+1}. {f}")

    while True:
        choice = input("\nSelect a file: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(files):
            return files[int(choice)-1]
        print("Invalid choice.")

def extract_text_from_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t + "\n"
    return text

def remove_footer(line):
    return re.sub(r'\s*TEXAS INSTITUTE FOR SURGERY\s*$', '', line, flags=re.IGNORECASE).strip()

def is_section_header(line):
    return any(k.lower() == line.lower() for k in SECTION_KEYWORDS)

def is_useless_line(line):
    lower = line.lower()
    normalized = re.sub(r'[^a-z0-9]+', '', lower)

    if "itemdescriptionqty" in normalized:
        return True
    if "preferencepicklist" in normalized:
        return True

    bad = ["suturecomments","procedure","setuptime","proceduretime","cleanuptime","mdstart","mdstop","page"]
    return any(b in normalized for b in bad)

def parse_charge_row(line):
    line = remove_footer(line)
    line = re.sub(r'^\d+\s+', '', line).strip()
    line = re.sub(r'\bHold\b', '', line, flags=re.IGNORECASE)
    line = re.sub(r'\s{2,}', ' ', line).strip()

    parts = line.split()

    if "GLOVE PROTEGRITY" in line.upper():
        for i in range(len(parts) - 1, -1, -1):
            if re.fullmatch(r'\d+\.\d+', parts[i]):
                val = float(parts[i])
                if val.is_integer():
                    return " ".join(parts[:i]).strip(), int(val)

    for i, p in enumerate(parts):
        if re.fullmatch(r'\d+\.\d+', p):
            val = float(p)
            if val.is_integer():
                remaining = parts[i+1:]
                if all(re.fullmatch(r'\d*\.\d+', x) for x in remaining):
                    return " ".join(parts[:i]).strip(), int(val)

    return None, None

def clean_item(line, current_section):
    name, qty = parse_charge_row(line)

    if name is None:
        name = remove_footer(line)
        name = re.sub(r'^\d+\s+', '', name)
        name = re.sub(r'\bHold\b', '', name, flags=re.IGNORECASE)
        name = re.sub(r'(\s+\d*\.\d+)+\s*$', '', name)
        name = re.sub(r'\s{2,}', ' ', name).strip()
        qty = None

    name = name.strip()
    name = re.sub(r'\s{2,}', ' ', name)

    display_name = name
    clipboard_name = REPLACEMENTS.get(name, name)

    if current_section in ["Medications", "Instruments"]:
        if qty and qty > 0:
            return display_name + f" (QTY {qty})", "HEADER", clipboard_name + f" (QTY {qty})"
        return display_name, "HEADER", clipboard_name

    return display_name, "ITEM", clipboard_name

def process_text(raw_text):
    lines = raw_text.split("\n")
    output = []
    current_section = None
    inside_section = False

    for raw_line in lines:
        raw_line = raw_line.strip()
        if not raw_line:
            continue

        raw_line = remove_footer(raw_line)

        if is_useless_line(raw_line):
            continue

        if is_section_header(raw_line):
            current_section = raw_line
            inside_section = True
            output.append((raw_line.upper(), "HEADER", raw_line.upper()))
            continue

        if not inside_section:
            continue

        cleaned, label, clipboard_val = clean_item(raw_line, current_section)
        output.append((cleaned, label, clipboard_val))

    return output

def run():
    files = list_pdfs()

    if not files:
        print("No PDFs found.")
        return

    selected = choose_pdf(files)
    print(f"\nUsing: {selected}\n")

    raw_text = extract_text_from_pdf(selected)
    processed = process_text(raw_text)

    print("Starting...\n")

    i = 0
    while True:
        display, label, clipboard_val = processed[i]
        pyperclip.copy(clipboard_val)

        cmd = input(
            f"[{i+1}/{len(processed)}] {label}: {display} -> "
            "(Enter=next, b=back, r=repeat, s=restart, q=quit): "
        ).strip().lower()

        if cmd == "q":
            return
        elif cmd == "b":
            i = max(0, i - 1)
        elif cmd == "r":
            continue
        elif cmd == "s":
            i = 0
        else:
            i += 1
            if i >= len(processed):
                print("\nDone.")
                return

if __name__ == "__main__":
    run()