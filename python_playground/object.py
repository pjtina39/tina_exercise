class Tina:
    job = 'ai researcher'
    years_at_company  = 3
    def get_job(self):
        return f"tina's job is {self.job}, she has been at the company for {self.years_at_company} years" # make f string variable inside curly brackets

a = Tina()
print(a.job) #access variable directly
print(a.get_job()) #access the funcion

a.years_at_company = 4 
print(a.get_job())

b= Tina()
b.years_at_company = 10
print(b.get_job())

