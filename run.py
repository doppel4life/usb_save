import func as fu

Source_dev = "/dev/sdb1"
Mount_point = "/mnt/usb"
Source_dir = "DCIM"
Dest_dir = "/home/doppel/Pictures/photo"

fu.copy(Source_dev,Mount_point,Source_dir,Dest_dir)
