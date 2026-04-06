from pyscript import display, document 

class Classmate:
    def __init__(self, name, section, favorite_Subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_Subject
    def introduce(self):
        return (f"Hi! My name is {self.name}. I am from grade 10 {self.section}, and my favorite subject is {self.favorite_subject}.")



classmate1 = Classmate("Mergal", "Sapphire", "Math")
classmate2 = Classmate("Ko", "Sapphire", "Social Studies")
classmate3 = Classmate("Intalan", "Sapphire", "English")
classmate4 = Classmate("Macabago", "Sapphire", "Science")
classmate5 = Classmate("Rivera", "Sapphire", "PE")

classmates = [classmate1, classmate2, classmate3, classmate4, classmate5]




def show_classmates(e):
    document.getElementById("output").innerHTML = "   "


    display("Introductions:", target="output")

    for classmate in classmates:
        display(classmate.introduce(), target="output")

def show_classmates(e):
    document.getElementById("output").innerHTML = "   "

    for classmate in classmates:
        display(classmate.introduce(), target="output")



def add_classmate(e):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    favorite_subject = document.getElementById("favorite_subject").value

    if name != "" and section != "" and favorite_subject != "":


        new_classmate = Classmate(name, section, favorite_subject)

   
        classmates.append(new_classmate)
        document.getElementById("name").value = "   "
        document.getElementById("section").value = "   "
        document.getElementById("favorite_subject").value = "   "
        document.getElementById("output").innerHTML = "   "
        display(f"Classmate added successfully", target="output")

    else:
        display(f"please fill all fields!", target='output')