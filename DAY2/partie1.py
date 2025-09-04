def read_one_line(filename: str) -> str:
    with open(filename, "r") as f:
        first_line = f.readline()
    return first_line
 
line = read_one_line("partie1.py")
print(line)
 
 
 
 
def write_text():
    file = open("hello1.txt", "w")
    file.write("hello its sadie")
    file.close()
 
    write_text()

 
 



def copy_characters(input_file: str, output_file: str, nb: int):
    with open(input_file, "r") as file_in:
     content = file_in.read(nb)
 
    with open(output_file, "a") as file_out:
        file_out.write("\n" + content)
 
input_filename = "test.txt"
output_filename = "hello.txt"
nb = 2
 
copy_characters(input_filename, output_filename, nb)
print(f"Copied {nb} the first characters {input_filename}' into'{output_filename}'.")
 
 
 
 



from copy import copy
 
def read_all_lines(filename: str) -> (list[str], list[str]):
    with open(filename, "r") as file:
        all_lines = file.readlines()
 
    every_other_line = copy(all_lines)[::2]
 
    return all_lines, every_other_line
 
filename = "partie2.py"
all_lines, every_other_line = read_all_lines(filename)
 
print("All :")
print(all_lines)
 
print("\nEvery other line :")
print(every_other_line)
 
 
 
 



def write_text_better(filename: str, text: str):
    with open(filename, "a") as f:
        f.write(text + "\n")
 
write_text_better("texte1.txt", "added")
print("Text added to 'texte1.txt'.")
 




def copy_characters_better(input_file: str, output_file: str, nb: int):
    with open(input_file, "r") as file_in:
        content = file_in.read(nb)
 
    with open(output_file, "a") as file_out:
        file_out.write("\n" + content)
 
input_filename = "texte1.txt"
output_filename = "texte2.txt"
nb = 2
 
 
copy_characters_better(input_filename, output_filename, nb)
print(f"Copied {nb} the first characters '{input_filename}' into'{output_filename}'.")
 


