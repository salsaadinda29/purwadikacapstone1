# LIBRARY
from prettytable import PrettyTable
table = PrettyTable()


# FUNCTIONS
def print_menu(): # Print Menu
    print(''' 
    Service options:     
    1. View students' score
    2. Add new data
    3. Update data
    4. Delete data    
    5. Exit program
''')
    
def display_data(): # Displaying All Data
    table = PrettyTable() 
    table.field_names = ['Index', 'Name', 'Mat', 'Phy', 'Bio', 'Chem', 'Eng', 'Mean']
    index = 0
    for name, all_score in data_nilai_siswa.items():
        data_nilai_siswa[name]['Index'] = index
        table.add_row([index, name, all_score['Mathematics'], all_score['Physics'], all_score['Biology'], all_score['Chemistry'], all_score['English'], round((all_score['Mathematics']+all_score['Physics']+all_score['Biology']+all_score['Chemistry']+all_score['English'])/5, 2)])
        index += 1
    print('\n-------------------- Class Scores --------------------')
    print(table)
    print('------------------------------------------------------\n')

def display_personal(student): # Displaying Data Per Student
    table = PrettyTable() 
    table.field_names = ['Index', 'Subject', 'Score']
    index = 0
    for subject, score in student.items():
        student['Index'] = index
        if subject != 'Index':
            table.add_row([index, subject, score])
            index += 1
    avg = round((student['Mathematics']+student['Physics']+student['Biology']+student['Chemistry']+student['English'])/5, 2)
    print('\n-----------------------------------')
    print(f'Student Name : {name}')
    print(f'Score Average: {avg}')
    print(f'\n              Scores')
    print(table)
    print('-----------------------------------')
    
def indices_to_subject(idx): # Subject indices to title
    if idx == 0:
        return('Mathematics')
    elif idx == 1:
        return('Physics')
    elif idx == 2:
        return('Biology')
    elif idx == 3:
        return('Chemistry')
    elif idx == 4:
        return('English')

def confirmation(action): # Confirming action
    confirm = input(f"Are you sure want to {action}? (y/n)")
    if confirm.lower() == 'y':
        return(True)
    elif confirm.lower() == 'n':
        return(False)

def restart_program(): # Back to 1st input
    print('Wanna do another job? ')
    print_menu()
    menu_choice = input('\nPlease select menu : ') 

def add_data():
    data_nilai_siswa[new_name] = {
                        'Mathematics':new_mat, 
                        'Physics': new_phy, 
                        'Biology': new_bio, 
                        'Chemistry': new_chem, 
                        'English': new_eng}
    
def delete(student_name):
    del data_nilai_siswa[student_name]

def update_name(old_name, new_name):
    data_nilai_siswa[new_name] = data_nilai_siswa.pop(old_name)

def update_score(updated_score):
    data_nilai_siswa[name][indices_to_subject(altered_subject_idx)] = updated_score

# DATA
data_nilai_siswa = {
    'Lala': {
        'Mathematics':100, 
        'Physics': 90, 
        'Biology': 98, 
        'Chemistry': 88, 
        'English': 95},
    'Nana': {
        'Mathematics':90, 
        'Physics': 100, 
        'Biology': 99, 
        'Chemistry': 90, 
        'English': 80},
    'Sasa': {
        'Mathematics':100, 
        'Physics': 100, 
        'Biology': 99, 
        'Chemistry': 97, 
        'English': 95}}


# MAIN PROGRAM
print_menu()
menu_choice = input('Please select menu : ')

while True:
    if menu_choice == '1': #R
        print('''Display Option : 
    [1] All Data
    [2] Per-Student Data''')
        read_choice = input('Select display format (1/2) : ')
        while True:
            if read_choice == '1':
                display_data()
                break
            elif read_choice == '2':
                print()
                table = PrettyTable() 
                table.field_names = ['Index', 'Name']
                index = 0
                for name, all_score in data_nilai_siswa.items():
                    data_nilai_siswa[name]['Index'] = index
                    table.add_row([index, name])
                    index += 1
                print(table)
                selected_student_idx = input('Input student index : ')
                while True:
                    for name in data_nilai_siswa.keys():
                        if str(data_nilai_siswa[name]['Index']) == selected_student_idx:
                            display_personal(data_nilai_siswa[name])
                            found = True
                            break
                        else:
                            found = False
                    if found == True:
                        break
                    else:
                        print('Data Invalid!!')      
                        selected_student_idx = input('Input student index : ')
                break
        print('Wanna do another job? ')
        print_menu()
        menu_choice = input('\nPlease select menu : ')            
    elif menu_choice == '2': #C
        new_name = input('Student Name : ')
        new_mat = int(input('Math Score : '))
        new_phy = int(input('Phy Score : '))
        new_bio = int(input('Bio Score : '))
        new_chem = int(input('Chem Score : '))
        new_eng = int(input('Eng Score : '))
        confirm = confirmation('add data')
        while True:
            if confirm == True:
                add_data()
                display_data()
                break
            elif confirm == False:
                print('Action Cancelled')
                break
            else:
                print('Input invalid!')
                confirm = confirmation('add data')
        print('Wanna do another job? ')
        print_menu()
        menu_choice = input('\nPlease select menu : ')  
    elif menu_choice == '3': #U
        display_data()
        selected_student_idx = input('Input student index : ')
        valid = False
        while True:
            for name in data_nilai_siswa.keys():
                if str(data_nilai_siswa[name]['Index']) == selected_student_idx:
                    display_personal(data_nilai_siswa[name])
                    valid = True
                    print(f'Update [1] Name [2] Score subject')
                    choice_update = input('Input choice : ')
                    if choice_update == '1':
                        updated_name = input('Input updated name : ')
                        update_name(name, updated_name)
                        name = updated_name
                        display_personal(data_nilai_siswa[updated_name])
                        break
                    elif choice_update == '2':
                        altered_subject_idx = int(input('Input selected subject index : '))
                        updated_score = int(input('Input updated score : '))
                        update_score(updated_score)
                        display_personal(data_nilai_siswa[name])  
                        break      
                if valid == True:
                    break
                else:
                    selected_student_idx = input('Please input valid option! Input index : ')
            break
        print('Wanna do another job? ')
        print_menu()
        menu_choice = input('\nPlease select menu : ')          
    elif menu_choice == '4': #D
        display_data()
        select_data = int(input('Input student index : '))
        for name in data_nilai_siswa.keys():
            if data_nilai_siswa[name]['Index'] == select_data:
                confirm = confirmation('delete')
                if confirm == True:
                    delete(name)
                elif confirm == False:
                    print('Action Cancelled')
                break
        display_data()
        print('Wanna do another job? ')
        print_menu()
        menu_choice = input('\nPlease select menu : ')  
    elif menu_choice == '5':
        confirm = confirmation('terminate the program')
        if confirm == True:
            break
        else:
            print('Wanna do another job? ')
            print_menu()
        menu_choice = input('\nPlease select menu : ')  
    else:
        print('Invalid input, please retry!')
        print_menu()
        menu_choice = input('\nPlease select menu : ')
