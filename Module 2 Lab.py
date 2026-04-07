# Name: Yifeng Hu
# File Name: student_honors.py
# Description: This app accepts student names and GPAs, then determines if they qualify for the Dean's List (GPA >= 3.5) or the Honor Roll (GPA >= 3.25). The program will stop processing when the last name 'ZZZ' is entered.

def main():

    while True:
        
        last_name = input("Please enter the student's last name (enter 'ZZZ' to quit): ")
        
       
        if last_name == 'ZZZ':
            print("Exiting the program. Goodbye!")
            break
            
        
        first_name = input("Please enter the student's first name: ")
        
       
        try:
            gpa = float(input("Please enter the student's GPA: "))
        except ValueError:
            print("Invalid input. Please enter a numerical value for the GPA.")
            print("-" * 30)
            continue 
            
        # 
        if gpa >= 3.5:
            print(f"Congratulations! {first_name} {last_name} has made the Dean's List.")
        elif gpa >= 3.25:
            print(f"Congratulations! {first_name} {last_name} has made the Honor Roll.")
        else:
            print(f"{first_name} {last_name} did not make the Dean's List or Honor Roll.")
            
        print("-" * 30) 

if __name__ == "__main__":
    main()