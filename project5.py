class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print('name',self.name)
        print('age',self.age)
        
class employee:
    def __init__(self,emp_id=0,name=' ' ,age=0,salary=0):
        self.__emp_id=emp_id
        self.name=name
        self.age=age
        self.__salary=salary

    #setter
    def set_emp_id(self,emp_id):
        self.__emp_id=emp_id
    def set_salary(self,salary):
        self.__salary=salary

    #getter
    def get_emp_id(self):
        return self.emp_id
    def get_salary(self):
        return self.salary

    def display(self):
        print('Employee id:',self.emp_id)
        print('Employee name:',self.name)
        print('Employee age:',self.age)
        print('Employee salary:',self.salary)

    def __del__(self):
        pass

class manager(employee):
    def __init__(self,emp_id, name, age,salary,department):
        super().__init__(emp_id, name, age,salary)
        self.department=department

    def display(self):
        super().display()
        print('department :',self.department)

class developer(employee):
    def __init__(self,emp_id, name, age,salary,p_language):
        super().__init__(emp_id, name, age,salary)
        self.p_langauge=-p_language
    def display(self):
        super().display()
        print('p_langauge:',self.p_langauge)
        
print('\nInheritance checking') 
print('manager:',issubclass(manager,employee))
print('developer:',issubclass(developer,employee))


data=[]
while True:

    print('\n-----Employee Management System')
    print('1.create a person')
    print('2.create an employee')
    print('3.create a manager')
    print('4.show details')
    print('5.exit')

    choice=int(input('Enter your choice:'))
    match choice:
        case 1:
            name=input('Enter name:-')
            age=int(input('Enter age:-'))
            obj=person(name,age)
            data.append(obj)
            print(f'person created with name: {name} and age: {age}.')
            print('---choose another operation---')

        case 2:
            name=input('Enter name:-')
            age=int(input('Enter age:-'))
            emp_id=input('Enter Employee id:-')
            salary=int(input('Enter salary:-'))
            obj=employee(emp_id,name,age,salary)
            data.append(obj)
            print(f'person created with name: {name},age: {age},id:{emp_id} and salary:{salary}')
            print('---choose another operation---')

        case 3:
            name=input('Enter name:-')
            age=int(input('Enter age:-'))
            emp_id=int(input('Enter Employee id:-'))
            salary=int(input('Enter salary:-'))
            department=input('Enter department:-')
            obj=manager(emp_id,name,age,salary,department)
            data.append(obj)
            print(f'person created with name: {name},age: {age},id:{emp_id} , salary:{salary} and department:{department}')
            print('---choose another operation---')

        case 4:
            print('\n---choose details to show---')
            print('1.Person')
            print('2.Employee')
            print('3.Manager')

            sub_choice=int(input('Enter your choice:-'))
            match sub_choice:
                case 1:
                    name=input('Enter name:-')
                    age=int(input('Enter age:-'))
                    obj=person(name,age)
                    data.append(obj)
                    print('person details:-')
                    print('name:',name)
                    print('age:',age)  

                case 2:
                    name=input('Enter name:-')
                    age=int(input('Enter age:-'))
                    emp_id=input('Enter Employee id:-')
                    salary=int(input('Enter salary:-'))
                    obj=employee(emp_id,name,age,salary)
                    data.append(obj)
                    print('employee details:-')
                    print('name:',name)
                    print('age:',age)     
                    print('emp_id:',emp_id)
                    print('salary:',salary)

                    
                case 3:
                    name=input('Enter name:-')
                    age=int(input('Enter age:-'))
                    emp_id=int(input('Enter Employee id:-'))
                    salary=int(input('Enter salary:-'))
                    department=input('Enter department:-')
                    obj=manager(emp_id,name,age,salary,department)
                    data.append(obj)
                    print('manager details:-')
                    print('employee details:-')
                    print('name:',name)
                    print('age:',age)     
                    print('emp_id:',emp_id)
                    print('salary:',salary)
                    print('department:',department)
                case _:
                    print('invalid choice....')
        case 5:
            print('Exiting the system.All resources have been feed..')
            print('GOODBYE..!!!')
        case _:
            print('invalid choice...sorry..!!!')

#issubclass()
'''print('\nInheritance checking') 
print('manager:',issubclass(manager,employee))
print('developer:',issubclass(developer,employee))'''



























        