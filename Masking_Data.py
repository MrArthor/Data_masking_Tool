import pandas as pd
import re
import stanza
import torch

# Check GPU availability
use_gpu = torch.cuda.is_available()
print(f"GPU Available: {use_gpu}")
if use_gpu:
    print(f"Using GPU: {torch.cuda.get_device_name(0)}")

stanza.download('hi')
stanza.download('en')

nlp_hi = stanza.Pipeline('hi', processors='tokenize,ner', use_gpu=use_gpu)
nlp_en = stanza.Pipeline('en', processors='tokenize,ner', use_gpu=use_gpu)

def mask_text_comprehensive(text):
    if not text or pd.isna(text) or str(text).strip() == "":
        return text
    
    text = str(text)

    patterns = {
        "PAN": r'[A-Z]{5}[0-9]{4}[A-Z]{1}',
        "AADHAAR": r'\b[2-9][0-9]{3}\s[0-9]{4}\s[0-9]{4}\b|\b[2-9][0-9]{11}\b',
        "MOBILE": r'\b(?:\+91|91|0)?[6-9]\d{9}\b',
        # Updated Email Regex to catch "name gmail.com" or "name@gmail.com"
        "EMAIL": r'[a-zA-Z0-9._%+-]+\s?(@|at| )?\s?(gmail|yahoo|outlook|hotmail|rediffmail|icloud|protonmail)\s?(\.|dot)\s?[a-zA-Z]{2,}',
        "UDYAM": r'(?i)UDYAM-[A-Z]{2}-\d{2}-\d{7,10}',
        "UAM": r'(?i)[A-Z]{2}\d{2}[A-Z]\d{7,12}'
    }

    for label, pattern in patterns.items():
        text = re.sub(pattern, f"[{label}_MASKED]", text)

    def apply_stanza_ner(nlp_model, current_text):
        doc = nlp_model(current_text)
        entities = sorted([(ent.start_char, ent.end_char) for ent in doc.ents 
                          if ent.type in ["PERSON", "LOC", "GPE", "FAC", "ORG"]], reverse=True)
        for start, end in entities:
            current_text = current_text[:start] + "[MASKED]" + current_text[end:]
        return current_text

    text = apply_stanza_ner(nlp_en, text)
    text = apply_stanza_ner(nlp_hi, text)

    return text

def run_masking(input_path, col1, col2, output_path="final_masked_data.xlsx"):
    df = pd.read_excel(input_path)
    
    for col in [col1, col2]:
        if col in df.columns:
            df[col] = df[col].apply(mask_text_comprehensive)
            
    df.to_excel(output_path, index=False)
    print(f"File processed and saved to {output_path}")

if __name__ == "__main__":
    run_masking("input.xlsx", "Column1", "Column2")