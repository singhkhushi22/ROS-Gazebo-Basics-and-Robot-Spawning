import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/khushi/Week-3-4-Gazebo-basics/install/mogi_trajectory_server'
