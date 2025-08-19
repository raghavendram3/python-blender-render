# Blender Molecular Visualization Script

This script uses **Blender**, **ASE (Atomic Simulation Environment)**, and **mathutils** to visualize molecular structures from a PDB file.  
It automatically loads atoms, assigns colors and radii, sets up rendering, and saves a PNG image.

---

## 📦 Dependencies
- [Blender](https://www.blender.org/) with Python API (`bpy`, `mathutils`)
- [ASE](https://wiki.fysik.dtu.dk/ase/)
- A `.pdb` file containing the molecular structure

Install ASE with:
```bash
pip install ase
