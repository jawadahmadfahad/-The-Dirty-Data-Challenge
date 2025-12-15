"""
Sterling Cortex Analytics Engine
Phase 2: Dirty Data Challenge

This script cleans and analyzes messy insurance claims data.
"""

import csv


def clean_status(status):
    """
    Clean the status field by converting to uppercase.
    
    Example: "paid" becomes "PAID"
    """
    return status.strip().upper()


def clean_amount(amount):
    """
    Clean the amount field by:
    - Removing dollar signs ($)
    - Removing commas (,)
    - Removing quotes (")
    - Converting to float
    - Handling errors (returns 0.0 for invalid data)
    
    Examples:
        "$150.00" becomes 150.00
        "2,300.50" becomes 2300.50
        "Error" becomes 0.0
    """
    # Remove common symbols and whitespace
    cleaned = amount.strip().replace('$', '').replace(',', '').replace('"', '')
    
    # Try to convert to float, return 0.0 if it fails
    try:
        return float(cleaned)
    except ValueError:
        # If we can't convert (like "Error" or "N/A"), return 0
        return 0.0


def process_claims(csv_filename):
    """
    Main function to process the claims data.
    
    Steps:
    1. Read the CSV file
    2. Clean each row
    3. Filter for DENIED or REJECTED claims
    4. Calculate the total dollar value
    """
    
    # Store filtered claims
    filtered_claims = []
    
    # Open and read the CSV file
    print(f"Reading data from: {csv_filename}\n")
    with open(csv_filename, 'r') as file:
        reader = csv.DictReader(file)
        
        # Process each row
        for row in reader:
            # Clean the status
            clean_status_value = clean_status(row['status'])
            
            # Clean the amount
            clean_amount_value = clean_amount(row['amount'])
            
            # Filter: Keep only DENIED or REJECTED claims
            if clean_status_value in ['DENIED', 'REJECTED']:
                filtered_claims.append({
                    'claim_id': row['claim_id'],
                    'status': clean_status_value,
                    'amount': clean_amount_value,
                    'original_amount': row['amount']
                })
    
    # Display the filtered claims
    print("=" * 70)
    print("FILTERED CLAIMS (DENIED or REJECTED)")
    print("=" * 70)
    print(f"{'Claim ID':<12} {'Status':<12} {'Original':<20} {'Cleaned Amount':<15}")
    print("-" * 70)
    
    total = 0.0
    for claim in filtered_claims:
        print(f"{claim['claim_id']:<12} {claim['status']:<12} {claim['original_amount']:<20} ${claim['amount']:,.2f}")
        total += claim['amount']
    
    print("=" * 70)
    print(f"TOTAL NUMBER OF DENIED/REJECTED CLAIMS: {len(filtered_claims)}")
    print(f"TOTAL DOLLAR VALUE: ${total:,.2f}")
    print("=" * 70)
    
    return filtered_claims, total


# Run the analytics engine
if __name__ == "__main__":
    print("Sterling Cortex Analytics Engine - Phase 2")
    print("=" * 70)
    print()
    
    # Process the claims
    filtered_claims, total_value = process_claims('claims_data.csv')
    
    print("\n✓ Analysis complete!")
