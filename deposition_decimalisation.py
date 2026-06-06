import json
from decimal import Decimal, getcontext

# Set precision to strictly handle the decimalization chain
getcontext().prec = 22

def calculate_base_differential(high_val=1.00026, low_val=0.99974):
    """
    Ingests the base boundaries from Tab S5.
    """
    differential = Decimal(str(high_val)) - Decimal(str(low_val))
    return differential

def calculate_reaction_complex(row_1_array, row_5_array):
    """
    Literal cell implementation of the Reaction Complex tab.
    row_1_array represents cells B1:M1
    row_5_array represents cells B5:M5
    """
    # Ensure our arrays represent the 12-column chain (B through M)
    if len(row_1_array) != 12 or len(row_5_array) != 12:
        print("Warning: Input arrays do not span the exact 12-cell decimalization chain (B:M).")

    # Cell B2: =SUM(B1:M1)
    b2 = sum(Decimal(str(x)) for x in row_1_array)
    
    # Cell B4: =SUM(B5:M5)
    b4 = sum(Decimal(str(x)) for x in row_5_array)
    
    # Cell B3: =(B2*B4)+(B4/B2)
    if b2 == 0:
        raise ValueError("B2 sum is zero; cannot compute B3 division.")
        
    b3 = (b2 * b4) + (b4 / b2)
    
    return {
        "B2_sum": str(b2),
        "B4_sum": str(b4),
        "B3_enumerator": str(b3)
    }

if __name__ == "__main__":
    diff = calculate_base_differential()
    print(f"Base Differential Initialized: {diff}")
    
    # Simulating the B1:M1 and B5:M5 data feeds arriving from the Decimalization tab.
    # In the fully chained model, these arrays will be populated by the step-wise outputs.
    demo_row_1 = [diff / (10**i) for i in range(1, 13)]
    demo_row_5 = [(diff / 2) / (10**i) for i in range(1, 13)]
    
    output = calculate_reaction_complex(demo_row_1, demo_row_5)
    
    print("\n--- Literal Cell Output (Reaction Complex) ---")
    print(json.dumps(output, indent=2))