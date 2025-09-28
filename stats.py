#Counts words in provided path txt file
def num_words(path):
    with open(path) as f:
        file_contents = f.read()
    split_file = file_contents.split()
    count = 0
    for word in split_file:
        count += 1
    return count

#Gets file contents from path txt file
def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()

    return file_contents

def count_char(text):
    #Create blank dict
    master_dict = {}
    #loop through text
    for t in text:
        #convert each character to lower
        new_t = t.lower()
        if new_t in master_dict:
            #If the key/value pair exists take the current value into a variable
            current_value = master_dict[new_t]
            #Add 1 to the current value
            new_value = current_value + 1
            #update value to the key
            master_dict[new_t] = new_value
        else:
            #If key/value pair doesn't exist create it
            master_dict[new_t] = 1

    
    return master_dict

#Sort dictionary
def sort_dict(dict):
    #Create list
    dict_list = []
    #Loop through dictionary and create smaller dictionaires that have a character key/value and num key/value pairs
    for key in dict:
        new_dict = {
            "char": key,
            "num": dict[key]
        }
        #Make sure the key is alphanumeric
        if key.isalpha():
            dict_list.append(new_dict)

    #Sorts master list
    dict_list.sort(reverse=True, key=sort_on)
    #Loops through list and puts char and num key values into variable and prints to screen
    for item in dict_list:
        char = item["char"]
        num = item["num"]
        print(f"{char}: {num}")

#Helper function to return just number of times a character is found
def sort_on(items):
    return items["num"]

    
             

