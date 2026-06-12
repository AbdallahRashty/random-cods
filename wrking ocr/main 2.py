import cv2
import pytesseract
from PIL import Image
from mrz.checker.td1 import TD1CodeChecker, get_country
import pycountry

Name = ""
Last_name = ""
Date_of_Birth = ""
Gender = ""
ID_Type = ""
#ID_Number = ""
Date_of_Expiration = ""
country_name = ""
Passport_Number = ""
MRZ = ""

months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

# Function to extract MRZ from the image using pytesseract
def extract_mrz_from_image(image_path):
    # Load the image
    img = cv2.imread(image_path)

    # Convert the image to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Use pytesseract to extract text from the grayscale image
    mrz_text = pytesseract.image_to_string(gray_img)

    return mrz_text

def find_and_get_MRZ(mrz_data):
    result = mrz_data.find("P<")
    mrz = mrz_data[result::]
    return mrz

def get_idType ( id ) :
    if id [ 0 ] == 'P' :
        id_type = 'Passport'
        print("it is a Passport")
    elif id [ 0 ] == 'C' :
        id_type = 'Residency Card'
        print("it is a Residency Card")
    elif id [ 0 ] == 'V' :
        id_type = 'Visa'
        print("it is a Visa")
    elif id [ 0 :2 ] == 'IP' :
        id_type = 'US Passport Card'
        print("it is a US Passport Card")
    elif id [ 0 :2 ] == 'ID' :
        id_type = 'Non US Passport Card'
        print("it is a Non US Passport Card")
    else :
        id_type = 'Other'
        print("this card is unknown")
    return id_type 


def check_contries(MRZ ,Countries):
    for key in Countries:
        if key == MRZ[2:4]:
            return Countries.get(key)
    return "error"
def is_special_character(char):
    return not char.isalpha()

def get_date_Birth(M):
    YY = M[:2]
    MM = M[2:4]
    DD = M[4:]
    if YY >= "25":
        YY = "19"+YY
    else:
        YY = "20"+YY
    date = DD+"/"+getmonth(MM)+"/"+YY
    return date

def extract_last_name(full_name):
    # Split the full name into parts based on spaces
    name_parts = full_name.strip().split()
    # The last name is assumed to be the last part of the name
    last_name = name_parts[-1]
    return last_name



def getmonth(m):
    if m == "01":
        return ""+months[0]
    elif m == "02":
        return ""+months[1]    
    elif m == "03":
        return ""+months[2]  
    elif m == "04":
        return ""+months[3]  
    elif m == "05":
        return ""+months[4]  
    elif m == "06":
        return ""+months[5]  
    elif m == "07":
        return ""+months[6]  
    elif m == "08":
        return ""+months[7]  
    elif m == "09":
        return ""+months[8]  
    elif m == "10":
        return ""+months[9]  
    elif m == "11":
        return ""+months[10]  
    elif m == "12":
        return ""+months[11]  

def print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender ):
    print("___________________________________________")
    print("| Name:              |     "+Name+"            |")
    print("| Last name:         |     "+Last_name+"            |")
    print("| ID Type:           |     "+ID_Type+"         |")
    print("| Conutry:           |     "+Conutry+"          |")
    print("| Passport Number:   |     "+Passport_Number+"         |")
    print("| Date of Birth:     |     "+Date_of_Birth+"     |")
    print("| Date of Expiration:|     "+Date_of_Expiration+"|")
    print("| Gender:            |     "+Gender+"             |")
    print("|___________________________________________|")    
    return
def get_country_from_passport(passport_code):
    try:
        country = pycountry.countries.get(alpha_2=passport_code)
        if country:
            return country.name
        else:
            return "Country not found for the given passport code."
    except AttributeError:
        return "Invalid passport code format."
    
def extract_last_name(mrz_code):
    lines = mrz_code.split('\n')
    first_line = lines[0]
    # Assuming the last name is the first part of the first line, separated by '<<'
    parts = first_line.split('<<')
    if len(parts) > 1:
        last_name = parts[1].replace('<', ' ').strip()
        return last_name
    else:
        return "Last name not found in the MRZ code."

    
# Path to the image containing the MRZ
image_path = "images\An_example_for_a_nailed_note.jpg"  # Replace with the actual path of your image

# Extract MRZ from the image
mrz_data = extract_mrz_from_image(image_path)

# Print the extracted MRZ
print(mrz_data)
print()
MRZ = find_and_get_MRZ(mrz_data)
print(MRZ)


#lines = MRZ.split('\n')

# Print the second line
#print(lines[1])


passport_code = MRZ[2:4].upper()
country_name = get_country_from_passport(passport_code)
print("The passport is from:", country_name)

ID_Type = get_idType(MRZ)


lines = MRZ.split('\n')
line1 = lines[0]


i = line1.find("<<")

Last_name = line1[5:i]
print(Last_name)

j = 0
for j in range(len(line1)):
    if is_special_character(line1[j]):
        line1[j]= " "
Name = line1[i+2:]
print(Name)
Name = Name.replace("<"," ")
print(Name)



line2 = lines[1]
Passport_Number = line2[:8]
print(Passport_Number)





'''''

Conutry = check_contries(MRZ ,Countries)
MRZ = MRZ[5:] # making the MRZ shorter
print(MRZ)

#get last name
#i = 5
#while MRZ[i].isalpha():
#    i+=1
i=MRZ.find("<")
str = MRZ[:i]
#print(str)

print(MRZ[i+2:])

MRZ = MRZ[i+2::] # making the MRZ shorter
Last_name = str #the last name
print(MRZ)
#get name
#count = 0
#while count <= 2:
#    if is_special_character(MRZ[0]):
#        count+=1
#        MRZ = MRZ[1:]
        
#    elif MRZ[0].isalpha():
#        I = 0
#        while MRZ[I].isalpha():
#            str1 = MRZ[0:i]
#            name = ""+str1+" "
#            MRZ = MRZ[0:i] # making the MRZ shorter
#            I+=1
#            if is_special_character(MRZ[1]):
#                break
#    print(MRZ)
        

i = MRZ.find("<")

str1 = MRZ[0:i] #get name
print(MRZ[i:])

MRZ = MRZ[i:] # making the MRZ shorter
Name = str1 #the name

c = 0
while is_special_character(MRZ[c]):
    MRZ = MRZ[1:]
    c+=1
    c = 0
while is_special_character(MRZ[c]):
    MRZ = MRZ[1:]
    c+=1
    
#MRZ = MRZ[29:]# making the MRZ shorter
print(MRZ)

Passport_Number = MRZ[:8]
MRZ = MRZ[13:]# making the MRZ shorter
print(MRZ)

#MRZ = MRZ[7:]# making the MRZ shorter
print(MRZ)

Date_of_Birth = get_date_Birth(MRZ[:6])


MRZ = MRZ[7:]# making the MRZ shorter
print(MRZ)

if MRZ[0] == "M":
    Gender = "Male"
else:
    Gender = "Female"


MRZ = MRZ[1:]# making the MRZ shorter
print(MRZ)
Date_of_Expiration = get_date_Birth(MRZ[:6])


#print(ID_Type)
#print(Conutry)
#print(Last_name)
#print(Name)
#print(Passport_Number)
#print(Date_of_Birth)
#print(Gender)
#print(Date_of_Expiration)#
print()
print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)


exit = "0"
number = 0
while not exit == "-1":
    try:
        number = int(input("Enter an the number of what you want to change:\n1)name\n2)Last name\n3)ID Type\n4)Date of Birth\n5)Passport Number\n6)Gender\n7)Date of Expiration\n-1)to Exit\nenter the number here: "))
        print()
    except ValueError:
        print("error enter a number")    
    if number ==-1:
        print()
        print(">>>>>>>>>>...:...<<<<<<<<<<")
        print("thank you for using out services.\nHave a nice day Sir :)")
        break
    
    elif number == 1:
        Name = input("enter a the name:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 2:
        Last_name = input("enter a the Last name:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 3:
        ID_Type = input("enter a the ID Type:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 4:
        Date_of_Birth = input("enter a the Date of Birth:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 5:
        Passport_Number = input("enter a the Passport Number:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 6:
        Gender = input("enter a the Gender:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
        
    elif number == 7:
        Date_of_Expiration = input("enter a the Date of Expiration:")
        print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)
    else:
        print("^^^^^enter a number from the above ^^^^^")
    
    
'''