import os
import func as fu

### Config file ###

L_arg = ("Source_dev", "Mount_point", "Source_dir", "Dest_dir")
config_path = "/home/doppel/.config/usb_save/"
config_file = os.path.join(config_path, "config")
if not os.path.exists(config_file):
    fu.gen_config(L_arg, config_path)

L_conf = fu.read_config(config_file)

Source_dev = L_conf[0] 
Mount_point = L_conf[1] 
Source_dir = L_conf[2]
Dest_dir = L_conf[3]

### ###

fu.copy(Source_dev,Mount_point,Source_dir,Dest_dir)
