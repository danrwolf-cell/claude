# 🎨 Brand Color Harmonizer

An interactive web-based color palette generator that creates accessible, perceptually uniform color schemes based on APCA (Accessible Perceptual Contrast Algorithm) contrast tiers.

## Features

- **Interactive Color Picker**: Choose any brand color with a visual color picker
- **Harmony Modes**: Generate harmonious color schemes using:
  - **Triadic** (3 hues, 120° apart)
  - **Complementary** (opposite hues, 180° apart)
  - **Analogous** (adjacent hues, ±30°)
  - **Split-Complementary** (150° and 210° from base)
- **APCA Contrast Tiers**: Generates colors at standardized contrast levels (Lc 15, 30, 45, 60, 75, 90)
- **Visual Palette Grid**: Beautiful color swatches with hex codes and contrast values
- **Anchor Highlighting**: Your original brand color is highlighted with a bold border
- **Copy to Clipboard**: Click any color swatch to copy its hex code
- **No Installation Required**: Just open in your browser!

## Quick Start

### Option 1: Local File (Easiest)

1. **Download or clone this repository**:
   ```bash
   git clone https://github.com/danrwolf-cell/claude.git
   cd claude
   git checkout claude/brand-color-harmonizer-HYyn9
   ```

2. **Open the file**:
   - Simply double-click `index.html`
   - Or right-click → Open With → Your Browser

That's it! No installation, no dependencies, no server needed.

### Option 2: From GitHub

1. Go to the repository on GitHub
2. Click on `index.html`
3. Click the "Raw" button
4. Save the page (Ctrl+S / Cmd+S)
5. Open the saved file in your browser

## How to Use

1. **Select a Brand Color**: Click the color picker and choose your brand color
2. **Choose a Harmony Mode**: Select from the dropdown menu
3. **Generate Palette**: Click "Generate Palette" (or it auto-generates on load)
4. **Copy Colors**: Click any color swatch to copy its hex code to clipboard
5. **Experiment**: Try different colors and harmony modes!

## Technical Details

- **Pure HTML/CSS/JavaScript**: No frameworks, no build process, no dependencies
- **LAB Color Space**: Uses perceptually uniform LAB color space for calculations
- **APCA Algorithm**: Implements modern accessible contrast algorithm
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern Browser Required**: Uses ES6+ JavaScript features

### Color Science

- Converts colors between RGB, LAB, and hex formats
- Maintains consistent chroma across generated colors
- Uses binary search to find colors at precise contrast levels
- Implements full APCA algorithm for accurate contrast measurement

## Browser Compatibility

Works in all modern browsers:
- Chrome/Edge (recommended)
- Firefox
- Safari
- Opera

Requires support for:
- ES6 JavaScript
- CSS Grid
- HTML5 Color Input

## Project Structure

```
claude/
├── index.html       # Complete standalone application
├── README.md        # This file
└── .gitignore       # Git ignore patterns
```

## Customization

You can easily customize the app by editing `index.html`:

- **Background Color**: Change the `bgColor` variable (line ~340)
- **Default Brand Color**: Change the `value` in the color input (line ~123)
- **APCA Targets**: Modify the `targets` array (line ~325)
- **Styling**: Edit the CSS in the `<style>` section

## Screenshots

The interface includes:
- Clean, modern design with gradient background
- Interactive color picker
- Dropdown for harmony mode selection
- Grid of color swatches with labels
- Hover effects and animations
- Toast notifications for clipboard actions

## License

MIT License

## Contributing

Feel free to open issues or submit pull requests!

## Credits

- APCA algorithm based on research by Myndex
- Color science implementations adapted from standard formulas
- Built with vanilla JavaScript for maximum compatibility
