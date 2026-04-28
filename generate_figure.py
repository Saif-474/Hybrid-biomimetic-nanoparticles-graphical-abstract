import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig, ax = plt.subplots(figsize=(16, 10))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

def draw_box(x, y, w, h, title, color):
    rect = Rectangle((x, y), w, h, linewidth=2, edgecolor=color, facecolor='none')
    ax.add_patch(rect)
    ax.text(x + w/2, y + h - 3, title, ha='center', va='top',
            fontsize=12, fontweight='bold')

# Title
ax.text(50, 96,
        "Hybrid Biomimetic Nanoparticles for Synergistic\nChemo–Immuno–Gene Therapy in Pancreatic Cancer",
        ha='center', fontsize=18, fontweight='bold')

ax.text(50, 91,
        "Evaluation Across 2D and Advanced 3D-Bioprinted Models",
        ha='center', fontsize=12, style='italic')

# Sections
draw_box(2, 55, 30, 30, "1. Hybrid Biomimetic Nanoparticle (MET-SLN)", 'blue')
draw_box(35, 55, 30, 30, "2. Multi-modal Synergistic Therapy", 'purple')
draw_box(68, 55, 30, 30, "3. Model Hierarchy", 'green')
draw_box(2, 20, 30, 30, "4. Cell Lines", 'darkblue')
draw_box(35, 20, 30, 30, "5. Readouts", 'orange')
draw_box(68, 20, 30, 30, "6. Impact", 'red')

# Text content
ax.text(5, 75, "• Methacrylic acid lipid core", fontsize=10)
ax.text(5, 72, "• Gemcitabine", fontsize=10)
ax.text(5, 69, "• miRNA-375", fontsize=10)
ax.text(5, 66, "• Atezolizumab", fontsize=10)

ax.text(38, 75, "Gemcitabine → apoptosis", fontsize=10)
ax.text(38, 72, "miRNA-375 → gene silencing", fontsize=10)
ax.text(38, 69, "Atezolizumab → PD-L1 blockade", fontsize=10)

ax.text(70, 75, "2D Monolayer", fontsize=10)
ax.text(70, 72, "3D Models:", fontsize=10)
ax.text(70, 69, "• Spheroids", fontsize=10)
ax.text(70, 66, "• Organoids", fontsize=10)

# Save output
plt.tight_layout()
plt.savefig("output/graphical_abstract.png", dpi=300)
plt.show()
