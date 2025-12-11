from typing import List

def naive_string_matcher(text: str, pattern: str) -> List[int]:
    """
    Finds all occurrences of 'pattern' in 'text' using the Naive approach.
    
    Time Complexity: O((n - m + 1) * m)
    
    Returns:
        List of starting indices where pattern is found.
    """
    n = len(text)
    m = len(pattern)
    occurrences = []

    if m == 0: 
        return []

    # Sliding window
    for s in range(n - m + 1):
        match = True
        for i in range(m):
            if text[s + i] != pattern[i]:
                match = False
                break
        
        if match:
            occurrences.append(s)
            
    return occurrences

def visualize_match(text: str, pattern: str):
    """Console helper to visualize the matching process."""
    print(f"Searching for '{pattern}' in '{text}'...\n")
    matches = naive_string_matcher(text, pattern)
    
    if not matches:
        print("No matches found.")
        return

    print(f"Found matches at indices: {matches}")
    for idx in matches:
        # Create a visual pointer string
        pointer = " " * idx + "^" * len(pattern)
        print(f"Pos {idx}: {text}")
        print(f"        {pointer}")