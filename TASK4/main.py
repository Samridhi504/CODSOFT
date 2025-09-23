from recommend import ContentBasedRecommender

def main():
    recommender = ContentBasedRecommender("data/books.csv")
    
    while True:
        book = input("Enter a book you like: ")
        print("\nRecommended books:")
        for rec in recommender.recommend(book):
            print(f"- {rec}")
        
        # Ask if the user wants to quit
        quit_choice = input("\nDo you want to quit? (y/n): ").strip().lower()
        while quit_choice not in ('y', 'n'):
            quit_choice = input("Please enter 'y' or 'n': ").strip().lower()
        
        if quit_choice == 'y':
            print("Goodbye!")
            break  

if __name__ == "__main__":
    main()
