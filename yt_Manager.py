
import json
import os

File_name = "videos.json"

def load_data():
    if os.path.exists(File_name):
        with open(File_name, "r") as file:
            return json.load(file)   #convert json to python list
    return []

def save_data(videos):
    with open(File_name, 'w') as file:
        json.dump(videos, file)   # python list to json

def add_video():
    name = input("Enter video name: ")
    duration = input("Enter video duration: ")
    videos = load_data()
    videos.append({"name" : name, "duration" : duration})
    save_data(videos)
    print("Video added successfully")

def list_all():
    videos = load_data()
    if not videos:
        print("No videos Found")
        return
    
    print("\n Your Videos")
    for i, video in enumerate(videos, start=1):
        print(f"{i}. {video['name']} ({video['duration']})")

def update_video():
    videos = load_data()
    list_all()
    if not videos:
        return
    
    try:
        index = int(input("Enter video number to update")) - 1
        if 0 <= index < len(videos):
            new_name = input("Enter new name: ")
            new_duaration = input("Enter new duration : ")

            videos[index] = {"name": new_name , "duration": new_duaration}
            save_data(videos)
            print("Video updated succesfully")
        else:
            print("Invalid video number")
    except ValueError:
        print("Please enter a valid number")

def delete_video():
    videos = load_data()
    list_all()
    if not videos:
        return
    
    try:
        index = int(input("Enter video number to delete: ")) - 1
        if 0 <= index < len(videos):

            deleted = videos.pop(index)
            save_data(videos)
            print(f"Deleted Video: {deleted['name']}")
        else:
            print("Invalid Video number")
    except ValueError:
        print("please enter a valid number")


def main():
    
    videos = load_data()
    while True:
        print("\n Youtube Manager | Choose your option")
        print("\n 1. List all videos")
        print("\n 2. Add a Yt video")
        print("\n 3. Update a video details")
        print("\n 4. Delete a video")
        print("\n 5. Exit App")
        choice = input("Enter you choice")

        
        match choice:
            case '1':
                list_all()
            case '2':
                add_video()
            case '3':
                update_video()
            case '4':
                delete_video()
            case '5':
                break
            case _:
                print("Invalid choice")




if __name__ == "__main__":
    main()