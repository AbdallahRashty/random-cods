import cv2
import pytesseract
from PIL import Image
from mrz.checker.td1 import TD1CodeChecker, get_country


Name = ""
Last_name = ""
Date_of_Birth = ""
Gender = ""
ID_Type = ""
#ID_Number = ""
Date_of_Expiration = ""
Conutry = ""
Passport_Number = ""
MRZ = ""

Countries = {
    'US': 'United States',
    'AF': 'Afghanistan',
    'AL': 'Albania',
    'DZ': 'Algeria',
    'AS': 'American Samoa',
    'AD': 'Andorra',
    'AO': 'Angola',
    'AI': 'Anguilla',
    'AQ': 'Antarctica',
    'AG': 'Antigua And Barbuda',
    'AR': 'Argentina',
    'AM': 'Armenia',
    'AW': 'Aruba',
    'AU': 'Australia',
    'AT': 'Austria',
    'AZ': 'Azerbaijan',
    'BS': 'Bahamas',
    'BH': 'Bahrain',
    'BD': 'Bangladesh',
    'BB': 'Barbados',
    'BY': 'Belarus',
    'BE': 'Belgium',
    'BZ': 'Belize',
    'BJ': 'Benin',
    'BM': 'Bermuda',
    'BT': 'Bhutan',
    'BO': 'Bolivia',
    'BA': 'Bosnia And Herzegowina',
    'BW': 'Botswana',
    'BV': 'Bouvet Island',
    'BR': 'Brazil',
    'BN': 'Brunei Darussalam',
    'BG': 'Bulgaria',
    'BF': 'Burkina Faso',
    'BI': 'Burundi',
    'KH': 'Cambodia',
    'CM': 'Cameroon',
    'CA': 'Canada',
    'CV': 'Cape Verde',
    'KY': 'Cayman Islands',
    'CF': 'Central African Rep',
    'TD': 'Chad',
    'CL': 'Chile',
    'CN': 'China',
    'CX': 'Christmas Island',
    'CC': 'Cocos Islands',
    'CO': 'Colombia',
    'KM': 'Comoros',
    'CG': 'Congo',
    'CK': 'Cook Islands',
    'CR': 'Costa Rica',
    'CI': 'Cote Divoire',
    'HR': 'Croatia',
    'CU': 'Cuba',
    'CY': 'Cyprus',
    'CZ': 'Czech Republic',
    'DK': 'Denmark',
    'DJ': 'Djibouti',
    'DM': 'Dominica',
    'DO': 'Dominican Republic',
    'TP': 'East Timor',
    'EC': 'Ecuador',
    'EG': 'Egypt',
    'SV': 'El Salvador',
    'GQ': 'Equatorial Guinea',
    'ER': 'Eritrea',
    'EE': 'Estonia',
    'ET': 'Ethiopia',
    'FK': 'Falkland Islands (Malvinas)',
    'FO': 'Faroe Islands',
    'FJ': 'Fiji',
    'FI': 'Finland',
    'FR': 'France',
    'GF': 'French Guiana',
    'PF': 'French Polynesia',
    'TF': 'French S. Territories',
    'GA': 'Gabon',
    'GM': 'Gambia',
    'GE': 'Georgia',
    'DE': 'Germany',
    'GH': 'Ghana',
    'GI': 'Gibraltar',
    'GR': 'Greece',
    'GL': 'Greenland',
    'GD': 'Grenada',
    'GP': 'Guadeloupe',
    'GU': 'Guam',
    'GT': 'Guatemala',
    'GN': 'Guinea',
    'GW': 'Guinea-bissau',
    'GY': 'Guyana',
    'HT': 'Haiti',
    'HN': 'Honduras',
    'HK': 'Hong Kong',
    'HU': 'Hungary',
    'IS': 'Iceland',
    'IN': 'India',
    'ID': 'Indonesia',
    'IR': 'Iran',
    'IQ': 'Iraq',
    'IE': 'Ireland',
    'IL': 'Israel',
    'IT': 'Italy',
    'JM': 'Jamaica',
    'JP': 'Japan',
    'JO': 'Jordan',
    'KZ': 'Kazakhstan',
    'KE': 'Kenya',
    'KI': 'Kiribati',
    'KP': 'Korea (North)',
    'KR': 'Korea (South)',
    'KW': 'Kuwait',
    'KG': 'Kyrgyzstan',
    'LA': 'Laos',
    'LV': 'Latvia',
    'LB': 'Lebanon',
    'LS': 'Lesotho',
    'LR': 'Liberia',
    'LY': 'Libya',
    'LI': 'Liechtenstein',
    'LT': 'Lithuania',
    'LU': 'Luxembourg',
    'MO': 'Macau',
    'MK': 'Macedonia',
    'MG': 'Madagascar',
    'MW': 'Malawi',
    'MY': 'Malaysia',
    'MV': 'Maldives',
    'ML': 'Mali',
    'MT': 'Malta',
    'MH': 'Marshall Islands',
    'MQ': 'Martinique',
    'MR': 'Mauritania',
    'MU': 'Mauritius',
    'YT': 'Mayotte',
    'MX': 'Mexico',
    'FM': 'Micronesia',
    'MD': 'Moldova',
    'MC': 'Monaco',
    'MN': 'Mongolia',
    'MS': 'Montserrat',
    'MA': 'Morocco',
    'MZ': 'Mozambique',
    'MM': 'Myanmar',
    'NA': 'Namibia',
    'NR': 'Nauru',
    'NP': 'Nepal',
    'NL': 'Netherlands',
    'AN': 'Netherlands Antilles',
    'NC': 'New Caledonia',
    'NZ': 'New Zealand',
    'NI': 'Nicaragua',
    'NE': 'Niger',
    'NG': 'Nigeria',
    'NU': 'Niue',
    'NF': 'Norfolk Island',
    'MP': 'Northern Mariana Islands',
    'NO': 'Norway',
    'OM': 'Oman',
    'PK': 'Pakistan',
    'PW': 'Palau',
    'PA': 'Panama',
    'PG': 'Papua New Guinea',
    'PY': 'Paraguay',
    'PE': 'Peru',
    'PH': 'Philippines',
    'PN': 'Pitcairn',
    'PL': 'Poland',
    'PT': 'Portugal',
    'PR': 'Puerto Rico',
    'QA': 'Qatar',
    'RE': 'Reunion',
    'RO': 'Romania',
    'RU': 'Russian Federation',
    'RW': 'Rwanda',
    'KN': 'Saint Kitts And Nevis',
    'LC': 'Saint Lucia',
    'VC': 'St Vincent/Grenadines',
    'WS': 'Samoa',
    'SM': 'San Marino',
    'ST': 'Sao Tome',
    'SA': 'Saudi Arabia',
    'SN': 'Senegal',
    'SC': 'Seychelles',
    'SL': 'Sierra Leone',
    'SG': 'Singapore',
    'SK': 'Slovakia',
    'SI': 'Slovenia',
    'SB': 'Solomon Islands',
    'SO': 'Somalia',
    'ZA': 'South Africa',
    'ES': 'Sri Lanka',
    'SH': 'St. Helena',
    'PM': 'St.Pierre',
    'SD': 'Sudan',
    'SR': 'Suriname',
    'SZ': 'Swaziland',
    'SE': 'Sweden',
    'CH': 'Switzerland',
    'SY': 'Syrian Arab Republic',
    'TW': 'Taiwan',
    'TJ': 'Tajikistan',
    'TZ': 'Tanzania',
    'TH': 'Thailand',
    'TG': 'Togo',
    'TK': 'Tokelau',
    'TO': 'Tonga',
    'TT': 'Trinidad And Tobago',
    'TN': 'Tunisia',
    'TR': 'Turkey',
    'TM': 'Turkmenistan',
    'TV': 'Tuvalu',
    'UG': 'Uganda',
    'UA': 'Ukraine',
    'AE': 'United Arab Emirates',
    'UK': 'United Kingdom',
    'UY': 'Uruguay',
    'UZ': 'Uzbekistan',
    'VU': 'Vanuatu',
    'VA': 'Vatican City State',
    'VE': 'Venezuela',
    'VN': 'Viet Nam',
    'VG': 'Virgin Islands (British)',
    'VI': 'Virgin Islands (U.S.)',
    'EH': 'Western Sahara',
    'YE': 'Yemen',
    'YU': 'Yugoslavia',
    'ZR': 'Zaire',
    'ZM': 'Zambia',
    'ZW': 'Zimbabwe'
}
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
    elif id [ 0 ] == 'C' :
        id_type = 'Residency Card'
    elif id [ 0 ] == 'V' :
        id_type = 'Visa'
    elif id [ 0 :2 ] == 'IP' :
        id_type = 'US Passport Card'
    elif id [ 0 :2 ] == 'ID' :
        id_type = 'Non US Passport Card'
    else :
        id_type = 'Other'
    return id_type 


def check_contries(MRZ ,Countries):
    for key in Countries:
        if key == MRZ[2:4]:
            return Countries.get(key)
    return "error"
def is_special_character(char):
    return not char.isalpha()
def getmonth(MM):
    month_dict = {
        "01": "January",
        "02": "February",
        "03": "March",
        "03": "April",
        "03": "May",
        "03": "June",
        "03": "July",
        "03": "August",
        "03": "September",
        "03": "October",
        "03": "November",
        "03": "December",
    }
    if MM not in month_dict:
        print(f"Error: Invalid month code '{MM}'")
        return None
    return month_dict[MM]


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

# Correct implementation for date parsing
def get_date_Birth(date_str):
    """
    Converts date in YYMMDD format to a readable date.
    """
    if len(date_str) != 6:
        raise ValueError("Invalid date format. Expected YYMMDD.")
    
    year = int(date_str[:2])
    month = int(date_str[2:4])
    day = int(date_str[4:])
    
    # Adjust year for 2000s or 1900s
    year += 2000 if year < 50 else 1900
    
    if not (1 <= month <= 12):
        raise ValueError(f"Invalid month: {month}")
    
    return f"{day:02d} {months[month - 1]} {year}"
    
# Replace duplicate getmonth with the final version
def getmonth(m):
    if not (1 <= int(m) <= 12):
        return "Invalid month"
    return months[int(m) - 1]

# Correct usage of the get_date_Birth function
try:
    Date_of_Birth = get_date_Birth(MRZ[:6])
    MRZ = MRZ[7:]  # Shorten MRZ after extracting date of birth
    Gender = "Male" if MRZ[0] == "M" else "Female"
    MRZ = MRZ[1:]  # Shorten MRZ after extracting gender
    Date_of_Expiration = get_date_Birth(MRZ[:6])
except ValueError as e:
    print(f"Error parsing MRZ: {e}")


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
    

# Path to the image containing the MRZ
image_path = "images\People's_Republic_of_China_Passport.png"  # Replace with the actual path of your image

# Extract MRZ from the image
mrz_data = extract_mrz_from_image(image_path)

# Print the extracted MRZ
print(mrz_data)
print()
MRZ = find_and_get_MRZ(mrz_data)
print(MRZ)



ID_Type = get_idType(MRZ)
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
while c < len(MRZ) and is_special_character(MRZ[c]):
    MRZ = MRZ[1:]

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



print(Conutry)
print(Last_name)
print(Name)
print(Passport_Number)
print(Date_of_Birth)
print(Gender)
print(Date_of_Expiration)#
print()
print_table(Name ,Last_name , ID_Type , Conutry , Passport_Number , Date_of_Birth , Date_of_Expiration , Gender)

