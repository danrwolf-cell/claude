# 🎨 Brand Color Harmonizer

An interactive Streamlit application for generating accessible, perceptually uniform color palettes based on APCA (Accessible Perceptual Contrast Algorithm) contrast tiers.

## Features

- **Color Picker**: Choose any brand color using an intuitive color picker interface
- **Harmony Modes**: Generate harmonious color schemes using:
  - Triadic (3 hues, 120° apart)
  - Complementary (opposite hues, 180° apart)
  - Analogous (adjacent hues, ±30°)
  - Split-Complementary (150° and 210° from base)
- **APCA Contrast Tiers**: Generates colors at standardized contrast levels (Lc 15, 30, 45, 60, 75, 90)
- **Visual Palette**: Beautiful grid visualization with hex codes and contrast values
- **Anchor Highlighting**: Your original brand color is highlighted with a bold border

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd claude
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## How to Use

1. **Select a Brand Color**: Click the color picker and choose your brand color
2. **Choose a Harmony Mode**: Select from the dropdown menu (triadic, complementary, analogous, or split-complementary)
3. **Generate Palette**: Click the "Generate Palette" button
4. **View Results**: See your harmonious color palette with APCA contrast values

## Technical Details

- Uses **LAB color space** for perceptually uniform color calculations
- Implements **APCA** for accurate contrast measurement
- Maintains consistent **chroma** across generated colors
- Binary search algorithm for finding colors at target contrast levels

## Requirements

- Python 3.8+
- Streamlit
- Matplotlib
- NumPy
- scikit-image

## License

MIT License
