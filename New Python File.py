import cadquery as cq
import os

# We use 'os.path.expanduser' to make sure Windows finds your desktop
file_path = r'C:\Users\jeffa\OneDrive\Desktop\New folder\YOUR_ACTUAL_FILE.step'

# Load the file
my_part = cq.importers.importStep(file_path)

# Show it
show_object(my_part)