from .agent import agent

def main():
    print("🧺 Taiwan Laundry Helper (台灣洗衣小幫手) - CLI Mode")
    print("Type 'exit' to quit.")
    
    while True:
        try:
            user_input = input("\nUser (City?): ")
            if user_input.lower() in ["exit", "quit", "q"]:
                break
            
            if not user_input.strip():
                continue
                
            response = agent.run(user_input)
            print(f"\nHelper: {response}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
