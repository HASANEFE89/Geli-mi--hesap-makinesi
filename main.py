import calculator
import history






def main():
    print("=== Mini Calculator ===")
    print("Type a math expression like: (2 + 3) * 5")
    print("Commands: 'history' to view past results | 'quit' to exit")
    print()





    while True:
        user_input = input("Enter expression: ").strip()



        if not user_input:
            continue



        elif user_input.lower() == "quit":
            print("Goodbye!")
            break


        elif user_input.lower() == "history":
            history.show()

        else:
            result = calculator.evaluate(user_input)

            if isinstance(result, tuple):
                print(result[1])
            else:
                
                clean = round(result, 10)
                print(f"Result: {clean}\n")
                history.add(user_input, clean)
                

if __name__ == "__main__":
    main()