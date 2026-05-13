import json

ALLOWED_SKILLS = [
    "CSS", "Database design", "DevOps", "Docker", "Git", "Google Cloud",
    "HTML", "JavaScript", "Machine learning", "Python", "MongoDB",
    "Natural language processing"
]

MAPPING = {
    "html5": "HTML",
    "bootstrap": "CSS",
    "vanilla css": "CSS",
    "ui design": "CSS",
    "javascript": "JavaScript",
    "flask": "Python",
    "django": "Python",
    "gemini": "Google Cloud",
    "firebase": "Google Cloud",
    "firestore": "Database design",
    "database": "Database design",
    "rest api": "Database design",
    "api integration": "Google Cloud",
    "prompt engineering": "Machine learning",
    "nlp": "Natural language processing",
    "docker": "Docker",
    "git": "Git",
    "devops": "DevOps",
    "mongodb": "MongoDB",
    "python": "Python",
    "css": "CSS"
}

def fix_skills(skills):
    new_skills = set()
    for s in skills:
        s_lower = s.lower()
        found = False
        # Direct check
        for allowed in ALLOWED_SKILLS:
            if allowed.lower() == s_lower:
                new_skills.add(allowed)
                found = True
                break
        if found: continue
        
        # Mapping check
        for key, val in MAPPING.items():
            if key in s_lower:
                new_skills.add(val)
                found = True
                break
        
        # Default to Python if no match found (safest bet for this project)
        if not found:
            new_skills.add("Python")
            
    return list(new_skills)

with open('entries.json', 'r') as f:
    entries = json.load(f)

for entry in entries:
    entry['skills'] = fix_skills(entry['skills'])

with open('entries.json', 'w') as f:
    json.dump(entries, f, indent=2)

print("Successfully updated entries.json with allowed skills!")
