# Program-4.py
# Count multiples of numbers from 1 to 9 in a given list

def count_multiples(numbers):
    multiples_count = {}
    for i in range(1, 10):  # from 1 to 9
        count = 0
        for num in numbers:
            if num % i == 0:
                count += 1
        multiples_count[i] = count
    return multiples_count

if __name__ == "__main__":
    # Taking dynamic input
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    
    result = count_multiples(numbers)
    print("Input:", numbers)
    print("Output:", result)

