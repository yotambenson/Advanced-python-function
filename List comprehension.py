import random
from typing import List, Dict

def generate_odd_numbers_list(random_value: int) -> Dict[str, List[int]]:
    """
    Task 1: Generate two lists of odd numbers
    - First list: All odd numbers under the random value
    - Second list: Odd numbers for comparison (up to the random value)
    """
    odd_under_value = [num for num in range(1, random_value) if num % 2 != 0]
    odd_comparison_list = [num for num in range(1, random_value + 1) if num % 2 != 0]
    
    return {
        "odd_under_value": odd_under_value,
        "odd_comparison_list": odd_comparison_list
    }


def capitalize_fruit_list(fruits: List[str]) -> Dict[str, List[str]]:
    """
    Task 2: Capitalize first letter of every fruit
    - Original fruits list
    - Capitalized fruits list
    """
    capitalized_fruits = [fruit.capitalize() for fruit in fruits]
    
    return {
        "original_fruits": fruits,
        "capitalized_fruits": capitalized_fruits
    }


def main():
    """
    Main function: Execute all advanced list operations
    """
    print("=" * 70)
    print("ADVANCED PYTHON LIST OPERATIONS")
    print("=" * 70)
    
    
    print("\n[TASK 1] ODD NUMBERS GENERATION")
    print("-" * 70)
    
    
    random_value = random.randint(10, 100)
    print(f"Random value selected: {random_value}")
    
    odd_numbers_dict = generate_odd_numbers_list(random_value)
    
    print(f"\nOdd numbers under {random_value}:")
    print(f"  {odd_numbers_dict['odd_under_value']}")
    print(f"  Count: {len(odd_numbers_dict['odd_under_value'])}")
    
    print(f"\nOdd numbers for comparison (including {random_value} if odd):")
    print(f"  {odd_numbers_dict['odd_comparison_list']}")
    print(f"  Count: {len(odd_numbers_dict['odd_comparison_list'])}")
    
    
    print("\n\n[TASK 2] FRUIT LIST WITH CAPITALIZATION")
    print("-" * 70)
    
    fruits = ["apple", "banana", "cherry", "date", "elderberry", "fig"]
    fruits_dict = capitalize_fruit_list(fruits)
    
    print(f"\nOriginal fruits list:")
    print(f"  {fruits_dict['original_fruits']}")
    
    print(f"\nCapitalized fruits list:")
    print(f"  {fruits_dict['capitalized_fruits']}")
    
    
    print("\n\n[COMBINED RESULTS] MASTER DICTIONARY")
    print("-" * 70)
    
    master_results = {
        "random_value": random_value,
        "odd_numbers": odd_numbers_dict,
        "fruits": fruits_dict,
        "summary": {
            "total_odd_under_value": len(odd_numbers_dict['odd_under_value']),
            "total_fruits_processed": len(fruits_dict['capitalized_fruits'])
        }
    }
    
    print("\nMaster Results Dictionary:")
    for key, value in master_results.items():
        print(f"  {key}: {value}")
    
    
    print("\n\n[ADVANCED] ADDITIONAL LIST COMPREHENSIONS")
    print("-" * 70)
    
    # Nested comprehension: Pairs of (odd_number, fruit)
    pairs = [(num, fruit) for num in odd_numbers_dict['odd_under_value'][:3] 
             for fruit in fruits_dict['capitalized_fruits'][:2]]
    print(f"\nSample pairs (odd_number, fruit):")
    print(f"  {pairs[:6]}")
    
    # Dictionary comprehension: Map odd numbers to their squares
    odd_squares = {num: num**2 for num in odd_numbers_dict['odd_under_value']}
    print(f"\nOdd numbers to their squares mapping:")
    print(f"  {dict(list(odd_squares.items())[:5])}... (showing first 5)")
    
    # Dictionary comprehension: Fruits and their lengths
    fruit_lengths = {fruit: len(fruit) for fruit in fruits_dict['capitalized_fruits']}
    print(f"\nFruits and their character lengths:")
    print(f"  {fruit_lengths}")
    
    return master_results


if __name__ == "__main__":
    results = main()
    
    print("\n" + "=" * 70)
    print("EXECUTION COMPLETE")
    print("=" * 70)