GLOSSARY = {"PMP": "PMP", "stakeholder": "干系人", "risk": "风险"}

def lookup(term):
    return GLOSSARY.get(term, "not found")