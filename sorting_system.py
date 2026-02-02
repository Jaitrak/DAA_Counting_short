
import time
import os
import random

# =================================================================================================
# Project: Student Marks Sorting and Performance Analysis System Using Counting Sort Algorithm
# =================================================================================================

def counting_sort(arr):
    """
    Sorts an array of student marks using the Counting Sort algorithm.
    
    Algorithm Steps:
    1. Find the maximum mark (range is roughly 0-100).
    2. Create a count array initialized to 0.
    3. Count frequency of each mark.
    4. Calculate cumulative counts to find positions.
    5. Build the sorted output array.
    
    Time Complexity:
    - O(N + K) where N is number of students, K is range of marks (101).
    - Justification: We iterate over the input array once (O(N)), then the count array (O(K)), then input again (O(N)).
    
    Space Complexity:
    - O(K) for the count array.
    - O(N) for the output array.
    - Total: O(N + K).
    """
    max_val = 100  # Detailed marks range is 0-100
    count = [0] * (max_val + 1)
    
    # Step 1: Count frequencies
    for num in arr:
        count[num] += 1
        
    # Step 2: Reconstruct sorted array (Stable version not strictly needed for just integers, 
    # but good for general DAA context. Here we can just rebuild from details for simplicity,
    # or use standard stable implementation. Let's use the stable implementation approach
    # to demonstrate full DAA understanding.)
    
    # Cumulative Count
    for i in range(1, len(count)):
        count[i] += count[i-1]
        
    output = [0] * len(arr)
    
    # Build output array (Iterate in reverse for stability)
    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i]] - 1] = arr[i]
        count[arr[i]] -= 1
        
    return output

def analyze_performance(marks):
    """
    Analyzes student performance: Frequency, High/Low, Mode, Grades.
    Returns a dictionary of statistics.
    """
    if not marks:
        return None
        
    sorted_marks = counting_sort(marks)
    
    # Frequency Analysis
    frequency = {}
    for m in sorted_marks:
        if m in frequency:
            frequency[m] += 1
        else:
            frequency[m] = 1
            
    # Stats
    highest = sorted_marks[-1]
    lowest = sorted_marks[0]
    
    # Mode (Most Frequent)
    max_freq = 0
    modes = []
    for m, freq in frequency.items():
        if freq > max_freq:
            max_freq = freq
            modes = [m]
        elif freq == max_freq:
            modes.append(m)
            
    return {
        "sorted_marks": sorted_marks,
        "frequency": frequency,
        "highest": highest,
        "lowest": lowest,
        "modes": modes
    }

def assign_grade(mark):
    """Assigns a letter grade based on the mark."""
    if mark >= 90: return 'A'
    elif mark >= 80: return 'B'
    elif mark >= 70: return 'C'
    elif mark >= 60: return 'D'
    else: return 'F'

def print_performance_report(marks, analysis):
    """Prints the full performance report to the console."""
    print("\n" + "="*60)
    print("       STUDENT PERFORMANCE ANALYSIS REPORT")
    print("="*60)
    
    print(f"\n[1] Original List of Marks ({len(marks)} students):")
    print(marks)
    
    print(f"\n[2] Sorted List of Marks (Counting Sort):")
    print(analysis['sorted_marks'])
    
    print("\n[3] Frequency Table & Grades:")
    print("-" * 45)
    print(f"{'Mark':<10} | {'Count':<10} | {'Grade':<10}")
    print("-" * 45)
    
    # We iterate 0-100 to show distribution in order, or just present ones.
    # Showing present ones is cleaner.
    unique_marks = sorted(analysis['frequency'].keys())
    for m in unique_marks:
        count = analysis['frequency'][m]
        grade = assign_grade(m)
        print(f"{m:<10} | {count:<10} | {grade:<10}")
        
    print("-" * 45)
    
    print("\n[4] Statistical Summary:")
    print(f" -> Highest Mark: {analysis['highest']}")
    print(f" -> Lowest Mark : {analysis['lowest']}")
    print(f" -> Most Frequent Mark(s) (Mode): {analysis['modes']}")
    print("="*60 + "\n")

def get_manual_marks():
    """Gets validated input for manual entry."""
    print("\n--- Manual Entry Mode ---")
    print("Enter marks separated by spaces (e.g., 85 92 70).")
    print("Range allowed: 0 to 100.")
    print("Type 'back' to return to input menu.")
    
    while True:
        try:
            entry = input("Input Marks > ").strip()
            if not entry:
                print("Error: Input cannot be empty.")
                continue
            
            if entry.lower() in ['exit', 'back']:
                return None
                
            parts = entry.split()
            marks = []
            valid = True
            for p in parts:
                val = int(p)
                if val < 0 or val > 100:
                    print(f"Error: Mark {val} is out of range (0-100). Please try again.")
                    valid = False
                    break
                marks.append(val)
            
            if valid:
                return marks
                
        except ValueError:
            print("Error: Invalid input. Please enter numbers only.")

def generate_random_marks():
    """Generates N random marks."""
    print("\n--- Generate Random Marks ---")
    while True:
        try:
            entry = input("Enter number of students (N) or 'back': ").strip()
            if entry.lower() in ['exit', 'back']:
                return None
                
            n = int(entry)
            if n <= 0:
                print("Error: Number of students must be positive.")
                continue
                
            # Generate random marks 0-100
            marks = [random.randint(0, 100) for _ in range(n)]
            print(f"\n[SUCCESS] Generated {n} random marks.")
            return marks
            
        except ValueError:
            print("Error: Please enter a valid integer.")

def handle_input_menu():
    """Sub-menu for Option 1."""
    while True:
        print("\n   [ OPTION 1: INPUT MODES ]")
        print("   1. Enter Marks Manually (Space separated)")
        print("   2. Generate Random Marks (Enter No. of Students)")
        print("   3. Back to Main Menu")
        
        sub_choice = input("\n   Select Input Mode (1-3): ").strip()
        
        if sub_choice == '1':
            return get_manual_marks()
        elif sub_choice == '2':
            return generate_random_marks()
        elif sub_choice == '3' or sub_choice.lower() == 'back':
            return None
        else:
            print("   Invalid choice.")

def main():
    current_marks = []
    current_analysis = None
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n" + "*"*60)
        print(" STUDENT MARKS SORTING & ANALYSIS SYSTEM (DAA PROJECT)")
        print(" Algorithm: Counting Sort")
        print("*"*60)
        print("1. Input / Generate Student Marks")
        print("2. Use Sample Data (Demo Mode)")
        print("3. View Algorithm Analysis (Time/Space/Complexity)")
        print("4. Exit")
        print("*"*60)
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            new_marks = handle_input_menu()
            if new_marks:
                current_marks = new_marks
                current_analysis = analyze_performance(current_marks)
                print_performance_report(current_marks, current_analysis)
                input("Press Enter to return to menu...")
            # If None, it just loops back to main menu
            
        elif choice == '2':
            sample_marks = [
                85, 92, 75, 60, 85, 100, 45, 92, 85, 30, 
                75, 75, 60, 92, 88, 55, 40, 95, 85, 72
            ]
            print(f"\n[INFO] Loaded {len(sample_marks)} sample marks.")
            current_marks = sample_marks
            current_analysis = analyze_performance(current_marks)
            print_performance_report(current_marks, current_analysis)
            input("Press Enter to return to menu...")
            
        elif choice == '3':
            print("\n" + "="*60)
            print(" ALGORITHM ANALYSIS: COUNTING SORT")
            print("="*60)
            print("Counting Sort is an integer sorting algorithm that operates by")
            print("counting the number of objects that have each distinct key value.")
            print("\n[1] STEPS:")
            print("    1. Determine the range of input values (K).")
            print("    2. Count the frequency of each value in the input array.")
            print("    3. Calculate prefix sums (cumulative counts) to determine positions.")
            print("    4. Place elements into a sorted output array based on cumulative counts.")
            print("\n[2] TIME COMPLEXITY:")
            print("    - Best Case : O(N + K)")
            print("    - Avg Case  : O(N + K)")
            print("    - Worst Case: O(N + K)")
            print("    (Where N = number of students, K = range of marks [0-100])")
            print("\n[3] SPACE COMPLEXITY:")
            print("    - O(N + K) : Requires auxiliary space for Count and Output arrays.")
            print("    - This makes it efficient when K is small (like marks 0-100).")
            
            if current_analysis:
                n = len(current_marks)
                k = 101 # 0 to 100
                print("\n" + "-"*60)
                print(" ANALYSIS ON CURRENT DATA (FROM OPTION 1 OR 2)")
                print("-"*60)
                print(f"[DATA] Number of Students (N) : {n}")
                print(f"[DATA] Range of Marks (K)     : {k} (0-100)")
                print(f"[CALC] Total Operations (~N+K): {n + k}")
                print(f"[STAT] Highest Mark           : {current_analysis['highest']}")
                print(f"[STAT] Lowest Mark            : {current_analysis['lowest']}")
                print(f"[STAT] Mode                   : {current_analysis['modes']}")
                print("--> Efficiency: Since N+K is linear, sorting is extremely fast.")
            else:
                print("\n[NOTE] No data loaded yet. Run interaction 1 or 2 to see analysis on real data.")
            
            print("="*60)
            input("\nPress Enter to return to menu...")
            
        elif choice == '4' or choice.lower() == 'exit':
            print("\nExiting system. Best of luck with your DAA evaluation!")
            break
        else:
            print("Invalid choice. Please try again.")
            time.sleep(1)

if __name__ == "__main__":
    main()
