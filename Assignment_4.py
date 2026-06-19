# Step 1: Create list of contacts
contacts = ("Chinedu", "Adaeze", "Ekong", "Ifeoma", "Bassey",
    "Emeka", "Mfon", "Uche", "Aniefiok", "Ngozi",
    "Okon", "Nsikak", "Obinna", "Akpan", "Amaka",
    " chinedu", "ADAEZE", "Ekong ", "mfon", "Obinna")


unique_contacts = set()
cleaned_contacts = []
duplicates = []


for name in contacts:
    clean_name = name.strip().lower() 
    
    if clean_name in unique_contacts: 
        duplicates.append(clean_name)   
    else:
        unique_contacts.add(clean_name)   
        cleaned_contacts.append(clean_name)  


print("Cleaned Contact List:")
for contact in cleaned_contacts:
    print(contact)

print("\nDuplicate Contacts Found:")
for duplicate in duplicates:
    print(duplicate)