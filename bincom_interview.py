import re
import random
import statistics
from collections import Counter
import psycopg2
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# ============================
# COMPLETE BINCOM COLORS ANALYSIS PROGRAM
# ============================

def extract_colors_from_html(filename="python_class_question.html"):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        
        pattern = re.compile(r'\b(red|blue|green|yellow|black|white|pink|purple|orange|brown|grey|gray|cyan|magenta|violet)\b', re.IGNORECASE)
        colors = pattern.findall(content)
        colors = [color.lower() for color in colors]
        
        if not colors:
            print("⚠️ No colors found. Using sample data.")
            colors = ['green', 'blue', 'red', 'blue', 'black', 'green', 'yellow', 'red', 
                     'blue', 'green', 'black', 'pink', 'blue', 'red', 'green', 'blue', 
                     'yellow', 'black', 'red', 'green', 'purple', 'orange']
        return colors
    except FileNotFoundError:
        print(f"❌ File '{filename}' not found. Using sample data.")
        return ['green', 'blue', 'red', 'blue', 'black', 'green', 'yellow', 'red', 
                'blue', 'green', 'black', 'pink', 'blue', 'red', 'green', 'blue']


# ============================
# MAIN EXECUTION
# ============================

if __name__ == "__main__":
    print("=== BINCOM STAFF DRESS COLORS ANALYSIS ===\n")
    
    # Extract colors
    colors = extract_colors_from_html()
    color_freq = Counter(colors)
    
    print(f"Total entries analyzed: {len(colors)}\n")
    
    # 1. Mean Color
    mean_color = color_freq.most_common(1)[0][0]
    print(f"1. Mean Color: {mean_color.capitalize()}")
    
    # 2. Most Worn Color
    most_worn = color_freq.most_common(1)[0][0]
    print(f"2. Most Worn Color: {most_worn.capitalize()}")
    
    # 3. Median Color
    sorted_colors = sorted(colors)
    n = len(sorted_colors)
    median_color = sorted_colors[n//2]
    print(f"3. Median Color: {median_color.capitalize()}")
    
    # 4. Variance
    frequencies = list(color_freq.values())
    variance = statistics.variance(frequencies) if len(frequencies) > 1 else 0
    print(f"4. Variance of Color Frequencies: {round(variance, 2)}")
    
    # 5. Probability of Red
    red_count = color_freq.get('red', 0)
    prob_red = red_count / len(colors) if colors else 0
    print(f"5. Probability that a random color is Red: {prob_red:.2%}")
    
    # Frequency Distribution
    print("\n--- Color Frequency Distribution ---")
    for color, freq in color_freq.most_common():
        print(f"{color.capitalize():<10}: {freq} times")
    
    # 6. Save to PostgreSQL using .env
    print("\n6. Saving to PostgreSQL Database...")
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
        cur = conn.cursor()
        
        cur.execute("""
            CREATE TABLE IF NOT EXISTS color_frequencies (
                color VARCHAR(50) PRIMARY KEY,
                frequency INTEGER NOT NULL
            )
        """)
        
        for color, freq in color_freq.items():
            cur.execute("""
                INSERT INTO color_frequencies (color, frequency)
                VALUES (%s, %s)
                ON CONFLICT (color) DO UPDATE 
                SET frequency = EXCLUDED.frequency
            """, (color, freq))
        
        conn.commit()
        print("✅ Successfully saved to PostgreSQL database!")
        
    except Exception as e:
        print(f"❌ Database Error: {e}")
        print("   → Check your .env file and make sure PostgreSQL is running.")
    finally:
        if 'cur' in locals(): cur.close()
        if 'conn' in locals(): conn.close()
    
    # 7. Recursive Binary Search (Bonus)
    print("\n7. Recursive Search Demo")
    sample_numbers = sorted([45, 23, 67, 12, 89, 34, 56, 78, 90, 11, 22, 33])
    try:
        target = int(input("Enter a number to search: "))
        
        def recursive_search(arr, target, low=0, high=None):
            if high is None: high = len(arr) - 1
            if low > high: return -1
            mid = (low + high) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                return recursive_search(arr, target, low, mid-1)
            else:
                return recursive_search(arr, target, mid+1, high)
        
        result = recursive_search(sample_numbers, target)
        print(f"→ {target} found at index {result}" if result != -1 else f"→ {target} not found")
    except ValueError:
        print("Invalid input. Skipping search.")
    
    # 8. Random 4-bit Binary to Decimal
    print("\n8. Random 4-digit Binary to Decimal")
    binary_str = ''.join(str(random.randint(0, 1)) for _ in range(4))
    decimal = int(binary_str, 2)
    print(f"Binary: {binary_str}  →  Decimal: {decimal}")
    
    # 9. Sum of First 50 Fibonacci Numbers
    print("\n9. Sum of First 50 Fibonacci Numbers")
    def sum_fibonacci(n=50):
        a, b = 0, 1
        total = 0
        for _ in range(n):
            total += a
            a, b = b, a + b
        return total
    
    print(f"Sum = {sum_fibonacci():,}")
    
    print("\n" + "="*60)
    print("🎉 ALL TASKS COMPLETED SUCCESSFULLY!")