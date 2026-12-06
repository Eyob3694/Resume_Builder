import sys
import json

class CreateView:
    def __init__(self, persona_information,skilles, education, work_experince, projects):
        self.persona_information = persona_information
        self.skilles = skilles
        self.education = education
        self.work_experince = work_experince
        self.projects = projects
    def display(self):

        print("========== persona_information Information ==========")
        for key, value in self.persona_information.items():
            print(f"{key}: {value}")
        print("+++++++++ Skills Information +++++++++++++")
        for index,skill in enumerate(self.s, start=1):
            print(f"Skill {index}: {skill}")
        print("+++++++++ Education Information +++++++++++++")
        for index,edu in enumerate(self.education, start=1):
            print(f"Education Record {index}:")
            for key, value in edu.items():
                print(f"{key}: {value}")
        print("+++++++++ Work Experience Information +++++++++++++")
        for index, work in enumerate(self.work_experince, start=1):
            print(f"Work Experience Record {index}:")
            for key, value in work.items():
                print(f"{key}: {value}")
        print("+++++++++ Projects Information +++++++++++++")
        for index, project in enumerate(self.projects, start=1):
            print(f"Project Record {index}:")
            for key, value in project.items():
                print(f"{key}: {value}")
    def save_file(self):
        resume = {
            "personal_information": self.persona_information,
            "skilles": self.skilles,
            "education": self.education,
            "work_experince": self.work_experince,
            "projects": self.projects
        }
        with open("resume.json", "w") as file:
            json.dump(resume, file, indent=4)
        print("Resume saved suscessfully")
    def load_resume(self):
        try:
            with open("resume.json", "r") as file:
                resume_data = json.load(file)

            self.personal_information = resume_data["personal_information"]
            self.Skills = resume_data["skills"]
            self.education = resume_data["education"]
            self.work_experince = resume_data["work_experience"]
            self.projects = resume_data["projects"]

            print("Resume loaded successfully!")

        except FileNotFoundError:
            print("No saved resume found. Create a new resume.")
class Main:
    def __init__(self):
        self.personal_information = {}
        self.Skills = []
        self.education = []
        self.work_experince = [] 
        self.projects = []
        self.p = CreateView(self.personal_information,self.Skills, self.education, self.work_experince, self.projects)
        
    def mainu(self):
        while True:                        
            print("++++++++++++++Resume Builder +++++++++++++++")
            mainu_list = ["Create Resume", "View Resume","Update Resume","Delete Resume", "Exit"]
            for index, item in enumerate(mainu_list, start=1):
                print(f"{index}. {item}")
            try:    
                ip = int(input("enter the number: "))
                if ip in [1,2,3,4,5]:
                           if ip == 1: 
                               for x in ["FullName","Age","Email","PhoneNumber"]:
                                   choice = input(f"enter your {x}: ")
                                   self.personal_information[f"{x}"] = choice
                                
                               while True:
                                   inp_t = input(("Enter your Skills(no for quit): "))
                                   if inp_t.strip() == "":
                                      print("it can be empty")
                                      continue
                                   if inp_t.lower() == "no":
                                       break
                                   self.Skills.append(inp_t)

                               self.education_record = {}
                               while True:
                                     self.education_record = {}
                                     for x in ["institution", "qualification", "year_of_passing"]:

                                        inp_t = input(f"Enter your {x}: ")

                                        if inp_t.strip() == "":
                                            print("It cannot be empty!")
                                            continue

                                        self.education_record[x] = inp_t

                                     self.education.append(self.education_record)
                                     cont = input("Do you want to add another education record? (yes/no): ")
                                     if cont.lower() != "yes":
                                         break
                               while True:
                                   self.work_experince_record = {}
                                   for x in ["company_name", "position", "start_date", "end_date", "responsibilities"]:
                                       inp_t = input(f"Enter your {x}: ")
                                       if inp_t.strip() == "":
                                           print("It cannot be empty!")
                                           continue
                                       self.work_experince_record[x] = inp_t
                                   self.work_experince.append(self.work_experince_record)
                                   cont = input("Do you want to add another work experience record? (yes/no): ")
                                   if cont.lower() != "yes":
                                       break
                               while True:
                                    self.project_record = {}
                                    for x in ["project_name", "description", "technologies_used"]:
                                        inp_t = input(f"Enter your {x}: ")
                                        if inp_t.strip() == "":
                                            print("It cannot be empty!")
                                            continue
                                        self.project_record[x] = inp_t
                                    self.projects.append(self.project_record)
                                    cont = input("Do you want to add another project record? (yes/no): ")
                                    if cont.lower() != "yes":
                                        break
                           elif ip  == 2:
                              self.p.display()
                           elif ip == 3:
                              print("Update Class")
                           elif ip == 4:
                              print("Delete CLAss")
                           elif ip == 5:
                              p.save_file()
                           elif ip == 6:
                              sys.exit()  
                else:
                   print("You enter the Number out of range") 
            except ValueError:
                print("Invalid input! Please enter numbers only.")

v = Main()
v.mainu()