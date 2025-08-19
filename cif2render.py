import bpy
from ase.io import read
from ase.data import covalent_radii
from mathutils import Vector

# Path to your PDB file
pdb_file = "mc.pdb"

# Read PDB file using ASE
atoms = read(pdb_file)

# Clear existing scene objects
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.select_by_type(type='MESH')
bpy.ops.object.delete()

# Clear all lights
bpy.ops.object.select_by_type(type='LIGHT')
bpy.ops.object.delete()

# Define a dictionary for colors
element_colors = {
    'O': (1.0, 0.05, 0.05),  # Red
    'H': (1.0, 1.0, 1.0),    # White
    'C': (0.0002, 0.0002, 0.0002), # Dark Gray
    'Mo': (0.33, 0.70, 0.90),# Light Blue
    'W': (0.13, 0.58, 0.84), # Steel Gray
    'Zr': (0.58, 0.87, 0.87),# Slate Gray
    'Nb': (0.45, 0.76, 0.79),# Blue
    'Pt': (0.82, 0.82, 0.88),# Platinum
    'Au': (1.0, 0.82, 0.14), # Gold
    'Co': (0.94, 0.56, 0.63),# Cobalt Blue
    'Fe': (0.87, 0.40, 0.20),# Orange
    'Ni': (0.31, 0.81, 0.31),# Green
    'Cr': (0.54, 0.60, 0.78),# Green
    'Ti': (0.65, 0.65, 0.67),# Light Gray
    'V': (0.65, 0.65, 0.67), # Light Blue
}

# Function to create a material with a specific color, smoothness, and metallic look
def create_material(name, color):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs['Base Color'].default_value = (*color, 1)  # Set base color
    bsdf.inputs['Metallic'].default_value = 0.9  # Make the material metallic
    bsdf.inputs['Roughness'].default_value = 3.0  # Smooth appearance
    return mat

# Function to convert ASE atoms object to Blender objects with different radii and colors
def create_blender_atoms(atoms):
    for atom in atoms:
        element = atom.symbol
        radius = covalent_radii[atom.number] / 1  # Adjust scale if necessary
        color = element_colors.get(element, (0.5, 0.5, 0.5))  # Default gray if element not found

        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=atom.position)
        sphere = bpy.context.object

        # Assign material with color to sphere
        mat = create_material(f"Material_{element}", color)
        if sphere.data.materials:
            sphere.data.materials[0] = mat
        else:
            sphere.data.materials.append(mat)

# Create atoms in Blender
create_blender_atoms(atoms)

# Set camera and render settings for top view
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.render.image_settings.file_format = 'PNG'
scene.cycles.samples = 64  # Set the number of samples to 64

# Set the world background color to white
bpy.data.worlds['World'].node_tree.nodes['Background'].inputs['Color'].default_value = (1, 1, 1, 1)

# Enable transparency
scene.render.film_transparent = True

# Calculate bounding box of all atoms to position camera correctly
min_coords = Vector((float('inf'), float('inf'), float('inf')))
max_coords = Vector((float('-inf'), float('-inf'), float('-inf')))

for atom in atoms:
    position = Vector(atom.position)
    min_coords = Vector((min(min_coords[i], position[i]) for i in range(3)))
    max_coords = Vector((max(max_coords[i], position[i]) for i in range(3)))

center = (min_coords + max_coords) / 2
size = max_coords - min_coords

# Add camera
camera_location = center + Vector((0, 0, size.z * 10))  # Position above the structure
bpy.ops.object.camera_add(location=camera_location)
camera = bpy.context.object
camera.rotation_euler = (0, 0, 0)

# Adjust camera to look at the center
camera.constraints.new(type='TRACK_TO')
camera.constraints["Track To"].target = bpy.data.objects.new("Empty", None)
camera.constraints["Track To"].target.location = center
bpy.context.collection.objects.link(camera.constraints["Track To"].target)
camera.constraints["Track To"].up_axis = 'UP_Y'
camera.constraints["Track To"].track_axis = 'TRACK_NEGATIVE_Z'

# Set camera view and render settings
scene.camera = camera
scene.render.resolution_x = 1920  # Adjust as needed
scene.render.resolution_y = 1080  # Adjust as needed

# Render scene
bpy.ops.render.render(write_still=True)

# Save rendered image
render_output_path = "image.png"
bpy.data.images['Render Result'].save_render(filepath=render_output_path)
