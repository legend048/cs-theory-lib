from algorithms.string_matching import visualize_match
from number_theory.crt import chinese_remainder_theorem
from automata.pda_visualizer import demo_palindrome_pda

def main():
    print("=== 1. Naive String Matching Demo ===")
    text = "AABACAADAABAA"
    pattern = "AABA"
    visualize_match(text, pattern)
    
    print("\n=== 2. Chinese Remainder Theorem Demo ===")
    # Solve: x = 2 mod 3, x = 3 mod 5, x = 2 mod 7
    a = [2, 3, 2]
    n = [3, 5, 7]
    result = chinese_remainder_theorem(a, n)
    print(f"System: x≡2(mod 3), x≡3(mod 5), x≡2(mod 7)")
    print(f"Solution: x = {result}")  # Should be 23
    
    print("\n=== 3. PDA Visualizer Demo ===")
    demo_palindrome_pda()
    print("Check the folder for 'palindrome_pda.png'")

if __name__ == "__main__":
    main()