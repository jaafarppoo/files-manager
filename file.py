import os,shutil,subprocess
from colorama import *

def screen():
    print(f"{Fore.BLUE}====================================={Style.RESET_ALL}")
    print(f"{Fore.BLUE}============{Fore.YELLOW}file manager{Fore.BLUE}============={Style.RESET_ALL}")
    print(f"{Fore.BLUE}====================================={Style.RESET_ALL}")

def opitions():
    print(f"{Fore.BLUE}[1]{Fore.WHITE}list fils{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[2]{Fore.WHITE}change folder{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[3]{Fore.WHITE}create folder{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[4]{Fore.WHITE}create file by nano{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[5]{Fore.WHITE}delete folder/file{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[6]{Fore.WHITE}move folder/file{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[7]{Fore.WHITE}copy folder/file{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[8]{Fore.WHITE}open file{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[9]{Fore.WHITE}open file by nano{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[10]{Fore.WHITE}rename file/folder{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[11]{Fore.WHITE}make zip{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[12]{Fore.WHITE}open zip{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[13]{Fore.WHITE}help{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[14]{Fore.WHITE}print by printer{Style.RESET_ALL}")
    print(f"{Fore.BLUE}[15]{Fore.WHITE}exit{Style.RESET_ALL}")

def ch():
    try:
        print(f"{Fore.LIGHTBLUE_EX}were did you go?{Style.RESET_ALL}")
        pro = input(">>")
        os.chdir(pro)
    except FileNotFoundError:
        print(f"{Fore.RED}the file is not found{Style.RESET_ALL}")
    

def li():
    items = sorted(os.listdir())
    if not items:
        print(f"{Fore.RED}**{Style.RESET_ALL}")
    for name in items:
        if os.path.isdir(name):
            print(f"{Fore.GREEN}[dir]{name}{Style.RESET_ALL}")
        else:
            print(f"{Fore.LIGHTGREEN_EX}[file]{name}{Style.RESET_ALL}")

def cr():
    print(f"{Fore.LIGHTBLUE_EX}name folder?{Style.RESET_ALL}")
    pro = input(">>")
    try:
        os.mkdir(pro)
    except FileExistsError:
        print(f"{Fore.RED}the file is exists{Style.RESET_ALL}")


def rem():
    print(f"{Fore.LIGHTBLUE_EX}name folder/file to remove folder?{Style.RESET_ALL}")
    pro = input(">>")
    try:
        shutil.rmtree(pro)
    except FileNotFoundError:
        print(f"{Fore.RED}the file is not found{Style.RESET_ALL}")


def ren():
    print(f"{Fore.LIGHTBLUE_EX}name folder/file to rename folder?{Style.RESET_ALL}")
    pro = input(">>")
    print(f"{Fore.LIGHTBLUE_EX}new name?{Style.RESET_ALL}")
    new = input(">>")
    try:
        os.rename(pro, new)
    except FileNotFoundError:
        print(f"{Fore.RED}the file is not found{Style.RESET_ALL}")



def crf():
    os.system('nano')

def mo():
    print(f"{Fore.LIGHTBLUE_EX}name folder?{Style.RESET_ALL}")
    pro = input(">>")
    print(f"{Fore.LIGHTBLUE_EX}path?{Style.RESET_ALL}")
    pa = input(">>")
    try:
        shutil.move(pro, pa)
    except FileNotFoundError:
        print(f"{Fore.RED}the file is not found{Style.RESET_ALL}")



def co():
    print(f"{Fore.LIGHTBLUE_EX}name folder?{Style.RESET_ALL}")
    pro = input(">>")
    print(f"{Fore.LIGHTBLUE_EX}new name?{Style.RESET_ALL}")
    pa = input(">>")
    try:
        shutil.copytree(pro, pa)
    except FileExistsError:
        print(f"{Fore.RED}the file is exists{Style.RESET_ALL}")


def op():
    print(f"{Fore.LIGHTBLUE_EX}name file to open?{Style.RESET_ALL}")
    pro = input(">>")
    os.system(f'xdg-open {pro}')

def opn():
    print(f"{Fore.LIGHTBLUE_EX}name file to open?{Style.RESET_ALL}")
    pro = input(">>")
    os.system(f'nano {pro}')

def mz():
    print(f"{Fore.LIGHTBLUE_EX}name folder to make zip?{Style.RESET_ALL}")
    pro = input(">>")
    try:
        shutil.make_archive(pro, format='zip', root_dir=pro)
    except FileNotFoundError:
        print(f"{Fore.RED}the folder is not found{Style.RESET_ALL}")

def opz():
    print(f"{Fore.LIGHTBLUE_EX}name zip to opren?{Style.RESET_ALL}")
    pro = input(">>")
    try:
        shutil.unpack_archive(filename=pro)
    except FileNotFoundError:
        print(f"{Fore.RED}the zip is not found{Style.RESET_ALL}")

def pr():
    print(f"{Fore.LIGHTBLUE_EX}name file to print?{Style.RESET_ALL}")
    pro = input(">>")
    print(f"{Fore.LIGHTBLUE_EX}name printer to print?{Style.RESET_ALL}")
    os.system('lpstat -p')
    pt = input(">>")
    print(f"{Fore.LIGHTBLUE_EX}paper model?{Style.RESET_ALL}")
    m = input(">>")
    subprocess.run(["lp","-d",pt,"-o",f"model={m}","-o","fit-to-page",pro])



screen()
opitions()
while True:
    print(f"{Fore.MAGENTA}path: {os.getcwd()}{Style.RESET_ALL}")
    try:
        pro = int(input(">>"))
    except ValueError:
        print(f"{Fore.RED}Erorr, enter number not string{Style.RESET_ALL}")
    else:
        if pro == 1:
            li()
        elif pro == 2:
            ch()
        elif pro == 3:
            cr()
        elif pro == 4:
            crf()
        elif pro == 5:
            rem()
        elif pro == 6:
            mo()
        elif pro == 7:
            co()
        elif pro == 8:
            op()
        elif pro == 9:
            opn()
        elif pro == 10:
            ren()
        elif pro == 11:
            mz()
        elif pro == 12:
            opz()
        elif pro == 13:
            opitions()
        elif pro == 14:
            pr()
        elif pro == 15:
            break
        else:
            print(f"{Fore.RED}erorr{Style.RESET_ALL}")
