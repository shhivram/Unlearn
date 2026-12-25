GLOSSARY = {"PMP": "PMP", "stakeholder": "干系人"}

def lookup(term):
    return GLOSSARY.get(term, "not found")