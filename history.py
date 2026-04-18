history = []




def add(expression, result):
    history.append(f"{expression} = {result}")




def show():

    if not history:
        print("No history yet.")
        return
    print("\n--- Calculation History ---")

    for i, entry in enumerate(history, 1):
        print(f"  {i}. {entry}")
        
    print()