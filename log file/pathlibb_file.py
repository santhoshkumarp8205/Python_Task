from pathlib import Path
a = Path('D:\\files for study\\STUDY\\assignment_easy\\log file\\log.logic.txt')
print(a.exists())#True
print(a.parent)#D:\files for study\STUDY\assignment_easy\log file
print(a.suffix)#.txt
print(a.name)#log.logic.txt


print(a.is_dir())#False
print(a.is_file())#True


print(a.read_text())
# print(a.write_text("chumma"))


folder = Path("D:\\files for study\STUDY\\assignment_easy")
for i in folder.iterdir():
    print(i.name)
"""
#output:
Easy
Hard
log file
Medium
OOPS
"""













