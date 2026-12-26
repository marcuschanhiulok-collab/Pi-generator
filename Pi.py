import sys
import time
from decimal import Decimal, getcontext
from pathlib import Path

# Prevents Python 3.11+ from throwing an error on huge integer conversions
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

def compute_pi_fast(digits):
    getcontext().prec = digits + 10

    def binary_split(a, b):
        if b - a == 1:
            if a == 0:
                Pab = Qab = 1
            else:
                Pab = (6 * a - 5) * (2 * a - 1) * (6 * a - 1)
                Qab = a**3 * 640320**3 // 24
            Tab = Pab * (13591409 + 545140134 * a)
            if a & 1:
                Tab = -Tab
            return Pab, Qab, Tab
        else:
            m = (a + b) // 2
            Pam, Qam, Tam = binary_split(a, m)
            Pmb, Qmb, Tmb = binary_split(m, b)
            Pab = Pam * Pmb
            Qab = Qam * Qmb
            Tab = Qmb * Tam + Pam * Tmb
            return Pab, Qab, Tab

    terms = int(digits / 14.181647462725477) + 1
    P, Q, T = binary_split(0, terms)
    
    C = 426880 * Decimal(10005).sqrt()
    pi = (C * Q) / T
    return str(pi)[:digits + 2]

def main():
    while True:
        user_input = input("How many decimal digits of pi do you want? ").strip()
        if user_input.isdigit() and int(user_input) > 0:
            digits = int(user_input)
            break
        print("Please enter a valid positive whole number.")

    print(f"Calculating {digits:,} digits...")
    start_time = time.time()
    
    pi_str = compute_pi_fast(digits)
    elapsed = time.time() - start_time
    
    print(f"Done in {elapsed:.3f} seconds!")

    # Set up the path to your Downloads folder
    downloads_folder = Path.home() / "Downloads"
    downloads_folder.mkdir(parents=True, exist_ok=True)
    file_path = downloads_folder / f"pi_{digits}_digits.txt"

    if digits <= 2000:
        print(f"\n{pi_str}")
        save = input(f"\nAlso save to {file_path}? (y/n): ").strip().lower()
    else:
        print(f"\nPreview: {pi_str[:52]} ... {pi_str[-20:]}")
        save = input(f"Save full output to {file_path}? (y/n): ").strip().lower()

    if save == 'y':
        file_path.write_text(pi_str, encoding="utf-8")
        print(f"Saved to: {file_path}")

if __name__ == "__main__":
    main()
