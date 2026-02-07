import subprocess
import os
import sys
from datetime import datetime

# run a bash command, possibilitie to use sudo
def run_command(command, use_sudo):
    if use_sudo == True :
        command = ["sudo"] + command

    try :
        subprocess.run(command, check=True)
        return True

    except subprocess.CalledProcessError as e :
        print(f"Error executing {' '.join(command)}: {e}")
        return False

# mounts a USB, copies specified dir in USB to specified dir on device
def copy(Source_dev, Mount_point, Source_dir, Dest_dir):
    #checking USB partion
    if not os.path.exists(Source_dev):
        print(f"Partition not found @ {Source_dev}")
        sys.exit(1)
    else :
        print(f"found partion @ {Source_dev}")

    #creating mountpoint if absent
    if not os.path.exists(Mount_point):
        run_command(["mkdir", "-p", Mount_point], use_sudo=True)
        print(f"created mount point {Mount_point}")
    
    #mounting usb drive
    Run = run_command(["mount", Source_dev, Mount_point], use_sudo=True)
    if Run == True :
        print(f"drive mounted successfully @ {Source_dev}{Mount_point}")
    else :
        print ("failed to mount drive")
        return()
    
    Source_dir = os.path.join(Mount_point, Source_dir)
    Date = datetime.now().strftime("%Y-%m-%d")
    Fin_dest_dir = os.path.join(Dest_dir, str(Date))
    Curr_usr = os.getlogin()
    if not os.path.exists(Source_dir):
        print(f"{Source_dir} not found")
        return()
    else :
        rsync_cmd = ["rsync", "-ah", "--info=progress2", f"{Source_dir}/", f"{Fin_dest_dir}/"]
        run_command(rsync_cmd, use_sudo=True)
        print(f"Files copied to : {Dest_dir}")
        Chown_cmd = ["chown", "-R", Curr_usr, Dest_dir]
        run_command(Chown_cmd, use_sudo=True)
        #Unmounting drive
        run_command(["umount", Mount_point], use_sudo=True) 
        print("Drive unmounted")

def gen_config(L_arg, path):
    file_path = os.path.join(path, "config") 
    os.makedirs(path, exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f :
        for i in range(len(L_arg)):
            content = str(L_arg[i]) +" ="+ "\n"
            f.write(str(content))
    print(f"config saved as {file_path}")

def read_config(config_path):
    try :
        with open(config_path, 'r') as f :
           return [line.split('=', 1)[1].strip() for line in f] 
    except FileNotFoundError : 
        return "Config not found"
    except IndexError :
        return "check config format"

L_arg = ("arg1", "arg2")
path = os.getcwd()
config_path = os.path.join(path, "config")
if not os.path.exists(config_path):
    gen_config(L_arg, path)
print(read_config(config_path))
