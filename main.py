from datetime import date

name=str(input("Employee Name:"))
emp_id=input("Employee ID:")
basic=int(input("Basic Pay:"))


hra=basic*0.20   #20% of basic
da=basic*0.10    #10% of basic
conveyance=1600.0  #fixed
total_allowance=hra+da+conveyance

gross=total_allowance+basic

pf=basic*0.12  #12% of basic
pt=200.0        #fixed
tds=gross*0.05 #5% of gross
total_deduction=pf+pt+tds

net_pay =gross-total_deduction


line="-"*50
today=date.today().strftime("%d/%m/%Y")



# print("\n"+line)
# print(f"{"SALARY SLIP":^50}")
# print(line)
# print(f"Date: {today:>6}")
# print(f"Employee Name: {name:<40}")
# print(f"Employee Id: {emp_id:<40}")
# print(f"Basic Pay: {basic:<40}")
# print(line)
# print(f"HRA (20%){hra:>37}")
# print(f"DA (10%){da:>38}")
# print(f"CONVEYANCE (fixed){conveyance:>28}")
# print(f"Gross Pay{gross:>37}")
# print(line)
# print(f"PF{pf:>44}")
# print(f"Profesional Tax{pt:>31}")
# print(f"TDS (5% of gross){tds:>29}")
# print(f"Total Deduction{total_deduction:>31}")
# print(line)
# print(f"Net Pay{net_pay:>39}")
# print(line)


file=open("salary_slip.txt","w")
file.write("\n"+line+"\n")
file.write(f"{"SALARY SLIP":^50}"+"\n")
file.write(line +"\n")
file.write(f"Date: {today:>6}"+"\n")
file.write(f"Employee Name: {name:<40}"+"\n")
file.write(f"Employee Id: {emp_id:<40}"+"\n")
file.write(f"Basic Pay: {basic:<40}"+"\n")
file.write(line +"\n")
file.write(f"HRA (20%){hra:>37}"+"\n")
file.write(f"DA (10%){da:>38}"+"\n")
file.write(f"CONVEYANCE (fixed){conveyance:>28}"+"\n")
file.write(f"Gross Pay{gross:>37}"+"\n")
file.write(line +"\n")
file.write(f"PF{pf:>44}"+"\n")
file.write(f"Profesional Tax{pt:>31}"+"\n")
file.write(f"TDS (5% of gross){tds:>29}"+"\n")
file.write(f"Total Deduction{total_deduction:>31}"+"\n")
file.write(line+"\n")
file.write(f"Net Pay{net_pay:>39}"+"\n")
file.write(line+"\n")


file=open("history.txt","a")
file.write(f"Date: {today:>6}"+"\n")
file.write(f"Employee Name: {name:<40}"+"\n")
file.write(f"Employee Id: {emp_id:<40}"+"\n")
file.write(line+"\n")



