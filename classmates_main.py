from pyscript import document, display

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."

classmates = [
    Classmate("Ebtisam A Al Hazmi",      "Ruby", "Science"),
    Classmate("Yaniszsol Aeiou Alvarez",  "Ruby", "English"),
    Classmate("Ethan Drei S Belsa",       "Ruby", "Math"),
    Classmate("Giana Zoe Bernas",         "Ruby", "Arts"),
    Classmate("Julianna Calaycay",        "Ruby", "English"),
    Classmate("Jamie Alyanna Castelo",    "Ruby", "Science"),
    Classmate("Francesca Meyer Cruz",     "Ruby", "History"),
    Classmate("Ely Defensor",             "Ruby", "Math"),
    Classmate("Dannielle Luna Dimasuhid", "Ruby", "Filipino"),
    Classmate("Althea Mauri Francisco",   "Ruby", "English"),
    Classmate("Cristina Wen Hsu",         "Ruby", "Science"),
    Classmate("Denise Juatchon",          "Ruby", "Math"),
    Classmate("Judah Judge",              "Ruby", "PE"),
    Classmate("Francis Lilagan",          "Ruby", "ICT"),
    Classmate("Sam Luna",                 "Ruby", "Music"),
    Classmate("Enzo Josh Macaranas",      "Ruby", "Math"),
    Classmate("Pain Adler Mateo",         "Ruby", "Science"),
    Classmate("Ashley Mondragon",         "Ruby", "Philosophy"),
    Classmate("Lance Naldoza",            "Ruby", "Math"),
    Classmate("Gabriel Emilio Natividad", "Ruby", "ICT"),
    Classmate("Sofia Ng",                 "Ruby", "English"),
    Classmate("Hendrich Mathis Ong",      "Ruby", "Math"),
    Classmate("Trisha Paz",               "Ruby", "Arts"),
    Classmate("Miguel Ramos",             "Ruby", "PE"),
    Classmate("Queeny Haraj Ramos",       "Ruby", "Science"),
    Classmate("Samantha Ramos",           "Ruby", "English"),
    Classmate("Ashlei Reodica",           "Ruby", "Filipino"),
    Classmate("Vaughn Repolona",          "Ruby", "ICT"),
]

def show_list(event=None):
    output = ""
    for c in classmates:
        output += c.introduce() + "<br>"
    document.getElementById("output").innerHTML = output

def add_classmate(event=None):
    name    = document.getElementById("nameInput").value
    section = document.getElementById("sectionInput").value
    subject = document.getElementById("subjectInput").value

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))
        document.getElementById("nameInput").value    = ""
        document.getElementById("sectionInput").value = ""
        document.getElementById("subjectInput").value = ""
        show_list()
    else:
        document.getElementById("output").innerHTML = "Please fill in all fields!"

show_list()