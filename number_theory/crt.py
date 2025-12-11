from functools import reduce
from typing import List, Tuple, Optional

def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """
    Computes the Extended Euclidean Algorithm.
    Returns (gcd, x, y) such that ax + by = gcd(a, b).
    """
    if a == 0:
        return b, 0, 1
    else:
        gcd, x1, y1 = extended_gcd(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd, x, y

def chinese_remainder_theorem(remainders: List[int], moduli: List[int]) -> Optional[int]:
    """
    Solves x such that:
      x ≡ remainders[i] (mod moduli[i])
    for all i.
    
    Args:
        remainders: List of integer remainders (a_i).
        moduli: List of pairwise coprime integer moduli (n_i).
        
    Returns:
        The smallest positive solution x, or None if no solution exists.
    """
    if len(remainders) != len(moduli):
        raise ValueError("Remainders and moduli lists must have equal length.")

    total_product = reduce(lambda x, y: x * y, moduli)
    result = 0

    for a_i, n_i in zip(remainders, moduli):
        p = total_product // n_i
        
        # Find modular inverse of p modulo n_i
        gcd, inverse, _ = extended_gcd(p, n_i)
        
        if gcd != 1:
            raise ValueError(f"Moduli {n_i} is not coprime with others (GCD={gcd}).")
            
        result += a_i * inverse * p

    return result % total_product