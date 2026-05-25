def check_compliance(text: str) -> str:
    if "gdpr" in text.lower():
        return "Il testo sembra riferirsi al GDPR."
    return "Nessun riferimento esplicito al GDPR trovato."

if __name__ == "__main__":
    sample = "This internal policy must comply with GDPR requirements."
    print(check_compliance(sample))
