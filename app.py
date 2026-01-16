import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from skimage.color import lab2rgb, rgb2lab
import colorsys

# --- CONFIGURATION & SETUP ---
st.set_page_config(page_title="Brand Harmonizer", layout="centered")

# --- CORE LOGIC (From previous script) ---
def hex_to_rgb(hex_str):
    return tuple(int(hex_str.lstrip('#')[i:i+2], 16)/255 for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(*[int(np.clip(c, 0, 1)*255) for c in rgb])

def srgb_to_y(rgb):
    return 0.2126729 * (rgb[0]**2.4) + 0.7151522 * (rgb[1]**2.4) + 0.0721750 * (rgb[2]**2.4)

def calculate_apca(fg, bg):
    y_txt, y_bg = srgb_to_y(fg), srgb_to_y(bg)
    if y_bg > y_txt: # Dark text on Light BG
        c = (y_bg**0.56 - y_txt**0.57) * 1.14
        return (c - 0.027) * 100 if c > 0.1 else 0
    else: # Light text on Dark BG
        c = (y_bg**0.65 - y_txt**0.62) * 1.14
        return (c + 0.027) * 100 if abs(c) > 0.1 else 0

def find_rgb_for_target(target_apca, hue_deg, chroma, bg_rgb):
    low, high = 0, 100
    h_rad = np.radians(hue_deg)
    best_rgb = (0,0,0)

    for _ in range(15):
        L = (low + high) / 2
        a = chroma * np.cos(h_rad)
        b = chroma * np.sin(h_rad)
        rgb = lab2rgb(np.array([[[L, a, b]]]))[0][0]
        cur_apca = abs(calculate_apca(np.clip(rgb,0,1), bg_rgb))

        if cur_apca < target_apca: high = L
        else: low = L
        best_rgb = rgb

    return np.clip(best_rgb, 0, 1)

class Harmonizer:
    def __init__(self, brand_hex, bg_hex):
        self.rgb = hex_to_rgb(brand_hex)
        self.bg_rgb = hex_to_rgb(bg_hex)
        self.lab = rgb2lab(np.array([[self.rgb]]))[0][0]
        self.H = np.degrees(np.arctan2(self.lab[2], self.lab[1])) % 360
        self.C = np.sqrt(self.lab[1]**2 + self.lab[2]**2)
        self.apca = abs(calculate_apca(self.rgb, self.bg_rgb))
        self.targets = [15, 30, 45, 60, 75, 90]

    def generate(self, mode="triadic"):
        hues = [self.H]
        if mode == "triadic": hues += [(self.H+120)%360, (self.H+240)%360]
        elif mode == "complementary": hues += [(self.H+180)%360]
        elif mode == "analogous": hues += [(self.H-30)%360, (self.H+30)%360]
        elif mode == "split-complementary": hues += [(self.H+150)%360, (self.H+210)%360]

        palette = []
        for h in hues:
            row = []
            for t in self.targets:
                is_anchor = (abs(h - self.H) < 1) and (abs(t - self.apca) < 8)

                if is_anchor:
                    row.append({'hex': rgb_to_hex(self.rgb), 'apca': self.apca, 'anchor': True})
                else:
                    new_rgb = find_rgb_for_target(t, h, self.C, self.bg_rgb)
                    row.append({'hex': rgb_to_hex(new_rgb), 'apca': t, 'anchor': False})
            palette.append({'hue': h, 'colors': row})
        return palette

# --- UI LAYOUT ---
st.title("🎨 Brand Harmonizer Tool")
st.markdown("Generate accessible, perceptually uniform color palettes based on **APCA contrast tiers**.")

col1, col2 = st.columns(2)

with col1:
    brand_color = st.color_picker("Choose your Brand Color", "#3668FE")
with col2:
    harmony_mode = st.selectbox(
        "Harmony Mode",
        ("triadic", "complementary", "analogous", "split-complementary")
    )

bg_color = "#FFFFFF" # Fixed for now, can be made dynamic

# --- GENERATION & PLOTTING ---
if st.button("Generate Palette", type="primary"):
    with st.spinner("Calculating perceptual matches..."):
        tool = Harmonizer(brand_color, bg_color)
        data = tool.generate(mode=harmony_mode)

        # Plotting logic adapted for Streamlit
        rows, cols = len(data), len(data[0]['colors'])
        fig, ax = plt.subplots(figsize=(10, rows*1.8))
        ax.axis('off')
        ax.set_xlim(0, cols); ax.set_ylim(0, rows+0.5)

        # Headers
        for j, t in enumerate([15, 30, 45, 60, 75, 90]):
            ax.text(j+0.5, rows+0.2, f"Lc {t}", ha='center', fontweight='bold', color='#333')

        for i, row in enumerate(data):
            ax.text(-0.1, rows-i-0.5, f"Hue {int(row['hue'])}°", ha='right', va='center', fontweight='bold')
            for j, col in enumerate(row['colors']):
                rect = patches.Rectangle((j, rows-i-1), 1, 1, facecolor=col['hex'])
                if col['anchor']:
                    rect.set_linewidth(4); rect.set_edgecolor('black') # Highlight Anchor
                ax.add_patch(rect)

                # Text label logic
                lbl_color = 'white' if col['apca'] > 50 else 'black'
                display_hex = col['hex'].upper()
                ax.text(j+0.5, rows-i-0.5, f"{display_hex}\nLc {int(col['apca'])}",
                        ha='center', va='center', color=lbl_color, fontsize=10, fontweight='bold')

        st.pyplot(fig)

        st.success(f"Generated {harmony_mode} palette anchored to {brand_color}")
