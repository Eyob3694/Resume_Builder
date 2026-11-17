package name
class Student {
  
      String name;
      int age;
      String department;
   
      Student() {
          this("Unknown",0,"Undeclared");

      }
      Student(String name) {
          this(name,0,"Undeclared");
      }
         
      Student(String name, int age) {
          this(name, age, "Undeclared");
      }
      Student(String name, int age, String department) {
         this.name = name;
         this.age = age;
         this.department = department;
     }
     
     public static  void main(String[] args) {
     int r = 18;
     Student s1 = new Student("Eyob",21 ,"Software Engineering");
     System.out.println(s1.name);
     System.out.println(s1.age);
     System.out.println(s1.department);
     }
}
