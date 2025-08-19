# 🧪 Blender Molecular Visualization

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Blender](https://img.shields.io/badge/Blender-3.x-orange.svg)
![ASE](https://img.shields.io/badge/ASE-Atomic%20Simulation%20Environment-green.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

This project provides a **Blender + ASE script** to visualize molecular structures from `.pdb` files.  
It loads atoms, assigns radii and colors, positions the camera automatically, and renders a high-quality PNG image.  

---

## 📦 Dependencies

- [Blender](https://www.blender.org/) with Python API (`bpy`, `mathutils`)
- [ASE](https://wiki.fysik.dtu.dk/ase/)
- A `.pdb` file containing the molecular structure

Install ASE:
```bash
pip install ase
