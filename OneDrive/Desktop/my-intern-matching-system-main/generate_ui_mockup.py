"""
Generate a visual mockup of the Modern Internship Recommendation System UI
This creates a high-resolution preview image showing the design
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create a high-resolution canvas (4K)
width, height = 3840, 2160
img = Image.new('RGB', (width, height), '#0a0a0f')
draw = ImageDraw.Draw(img)

# Modern color palette (matching theme.py)
bg_gradient_start = (10, 10, 15)      # #0a0a0f
bg_gradient_end = (25, 15, 45)         # #190f2d
accent_purple = (138, 101, 255)        # #8A65FF
accent_blue = (59, 130, 246)           # #3B82F6
accent_pink = (236, 72, 153)           # #EC4899
card_bg = (20, 20, 31)                 # #14141f
card_border = (60, 60, 80)             # #3C3C50
text_white = (255, 255, 255)           # #FFFFFF
text_gray = (156, 163, 175)            # #9CA3AF
success_green = (34, 197, 94)          # #22C55E
error_red = (239, 68, 68)              # #EF4444
input_bg = (35, 35, 55)                # #232337
border_light = (80, 80, 100)           # #505064

print("🎨 Creating modern UI mockup...")

# Helper function: Draw vertical gradient
def draw_gradient(draw, x1, y1, x2, y2, color1, color2):
    """Draw a smooth vertical gradient"""
    for y in range(y1, y2):
        ratio = (y - y1) / (y2 - y1)
        r = int(color1[0] + (color2[0] - color1[0]) * ratio)
        g = int(color1[1] + (color2[1] - color1[1]) * ratio)
        b = int(color1[2] + (color2[2] - color1[2]) * ratio)
        draw.line([(x1, y), (x2, y)], fill=(r, g, b))

print("  ✓ Drawing gradient background...")
draw_gradient(draw, 0, 0, width, height, bg_gradient_start, bg_gradient_end)

# Add subtle grid pattern for depth
print("  ✓ Adding grid pattern...")
grid_spacing = 60
grid_color = (30, 30, 45)
for i in range(0, width, grid_spacing):
    draw.line([(i, 0), (i, height)], fill=grid_color, width=1)
for i in range(0, height, grid_spacing):
    draw.line([(0, i), (width, i)], fill=grid_color, width=1)

# Add glowing accent circles (atmospheric decoration)
def draw_glow_circle(x, y, radius, color, blur_levels=5):
    """Draw a glowing circle with blur effect"""
    for i in range(blur_levels, 0, -1):
        alpha = int(80 * (1 - i / blur_levels))
        glow_radius = radius + i * 15
        # Create semi-transparent glow
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        overlay_draw.ellipse(
            [x - glow_radius, y - glow_radius, x + glow_radius, y + glow_radius],
            fill=(*color, alpha)
        )
        img.paste(Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB'))

    # Draw solid center
    draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color)

print("  ✓ Adding atmospheric glow effects...")
draw_glow_circle(200, 150, 120, accent_purple)
draw_glow_circle(width - 300, 200, 100, accent_blue)
draw_glow_circle(width - 500, height - 300, 150, accent_pink)

# Load fonts (fallback to default if not available)
try:
    # Try common font paths
    font_paths = [
        "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Helvetica.ttc"
    ]

    font_path = None
    for path in font_paths:
        if os.path.exists(path):
            font_path = path
            break

    if font_path:
        title_font = ImageFont.truetype(font_path, 64)
        subtitle_font = ImageFont.truetype(font_path, 28)
        heading_font = ImageFont.truetype(font_path, 48)
        label_font = ImageFont.truetype(font_path, 24)
        small_font = ImageFont.truetype(font_path, 20)
        print(f"  ✓ Loaded font: {font_path}")
    else:
        raise Exception("No font found")
except:
    print("  ⚠ Using default font (text may be small)")
    title_font = ImageFont.load_default()
    subtitle_font = ImageFont.load_default()
    heading_font = ImageFont.load_default()
    label_font = ImageFont.load_default()
    small_font = ImageFont.load_default()

# Header section
print("  ✓ Drawing header section...")
header_height = 140

# Draw semi-transparent header background
for y in range(0, header_height):
    alpha_value = int(180 * (1 - y / header_height * 0.3))
    color = (15, 15, 25, alpha_value)
    # Since we can't use alpha directly, we'll blend
    draw.line([(0, y), (width, y)], fill=(15, 15, 25))

# Main title
title_text = "Internship Recommendation System"
title_x = 80
title_y = 40
draw.text((title_x, title_y), title_text, fill=text_white, font=title_font)

# Subtitle with purple accent
subtitle_text = "AI-Powered Career Matching"
draw.text((title_x, title_y + 75), subtitle_text, fill=accent_purple, font=subtitle_font)

# Helper: Draw glassmorphic card
def draw_glass_card(x, y, w, h, border_color=card_border, shadow=True):
    """Draw a modern glassmorphic card with shadow"""
    if shadow:
        # Drop shadow
        shadow_offset = 20
        for i in range(shadow_offset, 0, -1):
            alpha_factor = 1 - (i / shadow_offset)
            shadow_darkness = int(50 * alpha_factor)
            draw.rounded_rectangle(
                [x + i, y + i, x + w + i, y + h + i],
                radius=24,
                fill=(0, 0, 0, shadow_darkness) if False else (5, 5, 10)
            )

    # Main card background
    draw.rounded_rectangle([x, y, x + w, y + h], radius=24, fill=card_bg)

    # Border (2px)
    draw.rounded_rectangle([x, y, x + w, y + h], radius=24, outline=border_color, width=2)

    # Inner subtle glow
    draw.rounded_rectangle(
        [x + 2, y + 2, x + w - 2, y + h - 2],
        radius=22,
        outline=(255, 255, 255, 30) if False else (40, 40, 60),
        width=1
    )

# Layout constants
print("  ✓ Drawing input panel (left side)...")
card_margin = 60
content_start_y = header_height + 60

# LEFT PANEL - Input section (28% width)
left_card_width = int(width * 0.28)
left_card_x = card_margin + 40
left_card_y = content_start_y
left_card_height = 520

# Draw input card with purple accent border
draw_glass_card(left_card_x, left_card_y, left_card_width, left_card_height, accent_purple)

# Card title "Your Skills"
card_title_y = left_card_y + 35
draw.text((left_card_x + 40, card_title_y), "Your Skills", fill=accent_purple, font=heading_font)

# Label text
label_y = card_title_y + 80
draw.text((left_card_x + 40, label_y), "Enter comma-separated skills:", fill=text_white, font=small_font)

# Input field
input_x = left_card_x + 40
input_y = label_y + 40
input_width = left_card_width - 80
input_height = 70

draw.rounded_rectangle(
    [input_x, input_y, input_x + input_width, input_y + input_height],
    radius=12,
    fill=input_bg,
    outline=border_light,
    width=2
)

# Placeholder text in input
placeholder_text = "e.g., Python, React, Machine Learning..."
draw.text((input_x + 20, input_y + 25), placeholder_text, fill=text_gray, font=label_font)

# Buttons
button_y = input_y + input_height + 40
button_height = 60

# Helper: Draw gradient button
def draw_gradient_button(x, y, w, h, text, color1, color2, text_color=text_white):
    """Draw a modern gradient button"""
    # Shadow
    for i in range(8, 0, -1):
        shadow_alpha = int(40 * (1 - i / 8))
        draw.rounded_rectangle(
            [x, y + i, x + w, y + h + i],
            radius=12,
            fill=(0, 0, 0, shadow_alpha) if False else (5, 5, 10)
        )

    # Gradient fill
    for i in range(h):
        ratio = i / h
        r = int(color1[0] + (color2[0] - color1[0]) * ratio)
        g = int(color1[1] + (color2[1] - color1[1]) * ratio)
        b = int(color1[2] + (color2[2] - color1[2]) * ratio)
        draw.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))

    # Border
    draw.rounded_rectangle([x, y, x + w, y + h], radius=12, outline=(255, 255, 255), width=2)

    # Text
    text_bbox = draw.textbbox((0, 0), text, font=label_font)
    text_width = text_bbox[2] - text_bbox[0]
    text_x = x + (w - text_width) // 2
    text_y = y + (h - 30) // 2
    draw.text((text_x, text_y), text, fill=text_color, font=label_font)

# Primary button - "Find Internships" with rocket emoji
draw_gradient_button(
    input_x, button_y, input_width, button_height,
    "🚀 Find Internships",
    accent_purple, (100, 60, 200)
)

# Secondary button - "Train Models"
button2_y = button_y + button_height + 15
draw.rounded_rectangle(
    [input_x, button2_y, input_x + input_width, button2_y + button_height],
    radius=12,
    fill=input_bg,
    outline=accent_blue,
    width=2
)
text_bbox = draw.textbbox((0, 0), "Train Models", font=label_font)
text_width = text_bbox[2] - text_bbox[0]
text_x = input_x + (input_width - text_width) // 2
draw.text((text_x, button2_y + 18), "Train Models", fill=accent_blue, font=label_font)

# Stats cards below input
print("  ✓ Drawing stats cards...")
stats_y = left_card_y + left_card_height + 40
stat_card_height = 180
stat_card_width = (left_card_width - 30) // 2

# Active Filters stat
draw_glass_card(left_card_x, stats_y, stat_card_width, stat_card_height, accent_blue)
draw.text((left_card_x + 30, stats_y + 30), "Active", fill=text_gray, font=small_font)
draw.text((left_card_x + 30, stats_y + 70), "12", fill=accent_blue, font=heading_font)
draw.text((left_card_x + 30, stats_y + 140), "Filters", fill=text_gray, font=small_font)

# Matches Found stat
stat2_x = left_card_x + stat_card_width + 30
draw_glass_card(stat2_x, stats_y, stat_card_width, stat_card_height, success_green)
draw.text((stat2_x + 30, stats_y + 30), "Found", fill=text_gray, font=small_font)
draw.text((stat2_x + 30, stats_y + 70), "47", fill=success_green, font=heading_font)
draw.text((stat2_x + 30, stats_y + 140), "Matches", fill=text_gray, font=small_font)

# MAIN PANEL - Results section (65% width)
print("  ✓ Drawing results panel (right side)...")
main_card_x = left_card_x + left_card_width + 60
main_card_width = width - main_card_x - card_margin - 40
main_card_y = content_start_y
main_card_height = height - content_start_y - 80

# Draw main results card
draw_glass_card(main_card_x, main_card_y, main_card_width, main_card_height)

# Results header
results_header_y = main_card_y + 35
draw.text((main_card_x + 40, results_header_y), "Top Matches", fill=text_white, font=heading_font)

# Sort dropdown indicator
sort_x = main_card_x + main_card_width - 250
draw.rounded_rectangle(
    [sort_x, results_header_y + 10, sort_x + 200, results_header_y + 55],
    radius=8,
    fill=input_bg,
    outline=border_light,
    width=1
)
draw.text((sort_x + 20, results_header_y + 20), "Best Match ▼", fill=text_gray, font=small_font)

# Individual result cards
print("  ✓ Drawing internship result cards...")
result_start_y = results_header_y + 100
result_card_height = 160
result_spacing = 25

def draw_result_card(y, company, title, match_score, skills_matched, skills_total):
    """Draw an individual internship result card"""
    card_x = main_card_x + 40
    card_w = main_card_width - 80

    # Determine accent color based on match score
    if match_score >= 95:
        accent_color = accent_purple
    elif match_score >= 85:
        accent_color = accent_blue
    else:
        accent_color = success_green

    # Card background
    draw.rounded_rectangle(
        [card_x, y, card_x + card_w, y + result_card_height],
        radius=16,
        fill=(30, 30, 50),
        outline=(70, 70, 90),
        width=2
    )

    # Vertical accent bar (match indicator)
    bar_width = 8
    draw.rounded_rectangle(
        [card_x, y, card_x + bar_width, y + result_card_height],
        radius=16,
        fill=accent_color
    )

    # Company logo circle
    logo_x = card_x + 60
    logo_y = y + result_card_height // 2
    logo_radius = 35
    draw.ellipse(
        [logo_x - logo_radius, logo_y - logo_radius,
         logo_x + logo_radius, logo_y + logo_radius],
        fill=(60, 60, 90),
        outline=accent_color,
        width=2
    )

    # Company initial
    initial = company[0].upper()
    init_bbox = draw.textbbox((0, 0), initial, font=label_font)
    init_w = init_bbox[2] - init_bbox[0]
    draw.text((logo_x - init_w // 2, logo_y - 15), initial, fill=accent_color, font=label_font)

    # Text content
    text_x = logo_x + logo_radius + 30

    # Company name (small gray)
    draw.text((text_x, y + 25), company, fill=text_gray, font=small_font)

    # Job title (large white)
    draw.text((text_x, y + 55), title, fill=text_white, font=label_font)

    # Skills matched indicator
    skills_text = f"{skills_matched}/{skills_total} skills matched"
    draw.text((text_x, y + 95), skills_text, fill=accent_blue, font=small_font)

    # Match percentage badge (top right)
    score_text = f"{match_score}%"
    score_bbox = draw.textbbox((0, 0), score_text, font=label_font)
    score_w = score_bbox[2] - score_bbox[0]
    score_x = card_x + card_w - score_w - 80
    score_y = y + 30

    # Score pill background
    draw.rounded_rectangle(
        [score_x - 15, score_y - 8, score_x + score_w + 15, score_y + 40],
        radius=20,
        fill=accent_color
    )
    draw.text((score_x, score_y), score_text, fill=text_white, font=label_font)

    # "View" button (bottom right)
    btn_x = card_x + card_w - 140
    btn_y = y + result_card_height - 50
    draw.rounded_rectangle(
        [btn_x, btn_y, btn_x + 120, btn_y + 35],
        radius=8,
        outline=accent_blue,
        width=2
    )
    draw.text((btn_x + 30, btn_y + 8), "View →", fill=accent_blue, font=small_font)

# Sample internship data
results_data = [
    ("Google", "Software Engineering Intern", 98, 9, 10),
    ("Meta", "Frontend Developer Intern", 95, 8, 10),
    ("Microsoft", "AI/ML Research Intern", 92, 7, 10),
    ("Amazon", "Full Stack Developer Intern", 88, 7, 9),
]

# Draw result cards
for i, (company, title, score, matched, total) in enumerate(results_data):
    y_pos = result_start_y + i * (result_card_height + result_spacing)
    if y_pos + result_card_height < main_card_y + main_card_height - 60:
        draw_result_card(y_pos, company, title, score, matched, total)

# Add pulse indicators (show interactivity)
def draw_pulse_indicator(x, y):
    """Draw a small animated pulse indicator"""
    for i in range(3, 0, -1):
        alpha = int(150 / i)
        radius = i * 4
        # Approximate alpha with lighter color
        pulse_color = tuple(int(c + (255 - c) * (1 - i/3) * 0.3) for c in accent_purple)
        draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=pulse_color)

# Add pulse dots near interactive elements
draw_pulse_indicator(input_x - 20, button_y + button_height // 2)

# Loading indicator at bottom
loading_y = main_card_y + main_card_height - 40
loading_x = main_card_x + main_card_width // 2
draw.text((loading_x - 100, loading_y), "● ● ● Loading more...", fill=(100, 100, 120), font=small_font)

# Save the image
print("  ✓ Saving image...")
output_path = "modern_ui_mockup.png"
img.save(output_path, quality=95, optimize=True)

print(f"\n✅ SUCCESS! Modern UI mockup created!")
print(f"📁 Saved to: {output_path}")
print(f"📐 Resolution: {width}x{height} (4K)")
print(f"\n🎨 Design Features:")
print(f"  • Glassmorphism-inspired cards")
print(f"  • Purple (#8A65FF) & Blue (#3B82F6) accents")
print(f"  • Gradient backgrounds & atmospheric glow")
print(f"  • Modern card-based layout")
print(f"  • Visual depth with shadows & borders")
print(f"  • Professional typography hierarchy")
print(f"\n💡 This is a visual representation of your Tkinter app's theme!")
