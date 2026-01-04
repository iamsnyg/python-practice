import json;

def load_data():
    try:
        with open("file.txt", "r")  as file:
            test = json.load(file)
            return test
    except FileNotFoundError:
        return []
    

def save_content_in_file(videos):
    with open("file.txt", "w")  as file:
        json.dump(videos, file)


def list_all_the_file(videos):
    print("================ List of all Youtube Videos =================")
    for idx, video in enumerate(videos, start=1):
        # print(video)
        print(f"{idx}. {video['name']}, Duration: {video['time']}")
    # print("\n")
    print("=============================================================")

def add_file(videos):
    name=input("Enter a Video Name: ")
    time=input("Enter Video Time: ")
    videos.append({"name": name, "time": time})
    save_content_in_file(videos)

def update_file(videos):

    list_all_the_file(videos)
    choose=int(input("Enter the video number you want to update: "))
    if 1 <= choose <= len(videos):
        name=input("Enter new Video Name: ")
        time=input("Enter new Video Time: ")
        videos[choose-1] = {"name": name, "time": time}
        save_content_in_file(videos)
    else:
        print("Invalid video number.")


def delete_file(videos):
    list_all_the_file(videos)
    choose=int(input("Enter the video number you want to delete: "))
    if 1 <= choose <= len(videos):
        videos.pop(choose-1)
        save_content_in_file(videos)
    else:
        print("Invalid video number.")

def main():
    videos=load_data()
    while True:
        print("\n YouTube Manager ")
        print("1. Show all the Youtube File.")
        print("2. Add a Youtube File.")
        print("3. Update a Youtube File. ")
        print("4. Delete a Youtube File. ")
        print("Exit the app\n")
        choose=input("Enter any number from 1-5: ")
        # print("videos: ", videos)
        match choose:
            case '1':
                list_all_the_file(videos)
            case '2':
                add_file(videos)
            case '3':
                update_file(videos)
            case '4':
                delete_file(videos)
            case '5':
                break
            case _:
                print("Invalid Choose, Plz Try again later...")

if __name__ == "__main__":
    main()
