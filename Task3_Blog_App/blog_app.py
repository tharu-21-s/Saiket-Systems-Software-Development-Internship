posts = []

while True:
    print("\n--- Blog App ---")
    print("1. Add Post")
    print("2. View Posts")
    print("3. Delete Post")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        post = input("Write your post: ")
        posts.append(post)
        print("Post added successfully!")

    elif choice == "2":
        if len(posts) == 0:
            print("No posts available.")
        else:
            print("\nBlog Posts:")
            for i, post in enumerate(posts, start=1):
                print(f"{i}. {post}")

    elif choice == "3":
        if len(posts) == 0:
            print("No posts to delete.")
        else:
            print("\nBlog Posts:")
            for i, post in enumerate(posts, start=1):
                print(f"{i}. {post}")

            try:
                delete_index = int(input("Enter post number to delete: ")) - 1

                if 0 <= delete_index < len(posts):
                    deleted_post = posts.pop(delete_index)
                    print(f"Post '{deleted_post}' deleted successfully!")
                else:
                    print("Invalid post number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Exiting Blog App...")
        break

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")