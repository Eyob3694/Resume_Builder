import sys

class CreateView:
    def __init__(self, resume,skilles, education):
        self.resume = resume
        self.skille = skilles
        self.education = education
    def display(self):

        print("========== Resume Information ==========")
        for key, value in self.resume.items():
            print(f"{key}: {value}")
        print("+++++++++ Skills Information +++++++++++++")
        for index,skill in enumerate(self.skille, start=1):
            print(f"Skill {index}: {skill}")
        print("+++++++++ Education Information +++++++++++++")
        for index,edu in enumerate(self.education, start=1):
            print(f"Education Record {index}:")
            for key, value in edu.items():
                print(f"{key}: {value}")

class Main:
    def __init__(self):
        self.personal_information = {}
        self.Skills = []
        self.education = []
        
        self.p = CreateView(self.personal_information,self.Skills, self.education)
        
    def mainu(self):
        
       
        # self.work_experince = []
        # self.projects = []
            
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

                           elif ip  == 2:
                              self.p.display()
                           elif ip == 3:
                              print("Update Class")
                           elif ip == 4:
                              print("Delete CLAss")
                           elif ip == 5:
                              sys.exit()  
                else:
                   print("You enter the Number out of range") 
            except ValueError:
                print("Invalid input! Please enter numbers only.")

v = Main()
v.mainu()