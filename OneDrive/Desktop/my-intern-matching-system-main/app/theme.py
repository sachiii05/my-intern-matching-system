"""
Modern Dark Theme Configuration for Internship Recommendation System
Implements a sophisticated dark theme with glassmorphism-inspired styling
"""

class ModernDarkTheme:
    """
    Color palette and styling constants for the modern dark theme.
    Based on glassmorphism design principles adapted for Tkinter.
    """

    # Background Colors - Deep dark gradient simulation
    BG_PRIMARY = "#0a0a0f"          # Deep dark background (darkest)
    BG_SECONDARY = "#14141f"        # Secondary background (card background)
    BG_TERTIARY = "#1a1a2e"         # Tertiary background (lighter cards)
    BG_INPUT = "#232337"            # Input field background

    # Accent Colors - Vibrant modern palette
    ACCENT_PURPLE = "#8A65FF"       # Primary accent (purple)
    ACCENT_PURPLE_DARK = "#643CC8"  # Darker purple for gradients
    ACCENT_BLUE = "#3B82F6"         # Secondary accent (blue)
    ACCENT_PINK = "#EC4899"         # Tertiary accent (pink)
    ACCENT_CYAN = "#06B6D4"         # Additional accent (cyan)

    # Status Colors
    SUCCESS_GREEN = "#22C55E"       # Success/matched skills
    ERROR_RED = "#EF4444"           # Error/missing skills
    WARNING_ORANGE = "#F59E0B"      # Warnings

    # Border and Outline Colors
    BORDER_SUBTLE = "#3C3C50"       # Subtle borders
    BORDER_LIGHT = "#505064"        # Light borders for inputs
    BORDER_ACCENT = "#8A65FF"       # Accent borders

    # Text Colors
    TEXT_PRIMARY = "#FFFFFF"        # Primary text (white)
    TEXT_SECONDARY = "#9CA3AF"      # Secondary text (gray)
    TEXT_MUTED = "#6B7280"          # Muted text
    TEXT_ACCENT = "#8A65FF"         # Accent text (purple)

    # Chart Colors
    CHART_BG = "#14141f"            # Chart background
    CHART_AXIS = "#1a1a2e"          # Chart axis background

    # Button Colors
    BTN_PRIMARY_BG = "#8A65FF"      # Primary button background
    BTN_PRIMARY_HOVER = "#9D7AFF"   # Primary button hover
    BTN_PRIMARY_ACTIVE = "#643CC8"  # Primary button active

    BTN_SECONDARY_BG = "#232337"    # Secondary button background
    BTN_SECONDARY_HOVER = "#2d2d4a" # Secondary button hover
    BTN_SECONDARY_BORDER = "#3B82F6" # Secondary button border

    BTN_CLEAR_BG = "#2d2d4a"        # Clear button background
    BTN_CLEAR_HOVER = "#3a3a5a"     # Clear button hover

    # TreeView Colors
    TREE_BG = "#14141f"             # TreeView background
    TREE_FG = "#FFFFFF"             # TreeView text
    TREE_SELECT_BG = "#2d2d4a"      # Selected row background
    TREE_SELECT_FG = "#FFFFFF"      # Selected row text
    TREE_HEADING_BG = "#1a1a2e"     # Column heading background
    TREE_HEADING_FG = "#9CA3AF"     # Column heading text

    # Scrollbar Colors
    SCROLLBAR_BG = "#232337"        # Scrollbar background
    SCROLLBAR_THUMB = "#505064"     # Scrollbar thumb
    SCROLLBAR_ACTIVE = "#8A65FF"    # Scrollbar active

    # Shadow and Glow Effects (simulated with borders)
    SHADOW_COLOR = "#000000"        # Shadow color
    GLOW_COLOR = "#8A65FF40"        # Glow color (with transparency)

    # Font Configurations
    FONT_FAMILY = "Segoe UI"        # Modern sans-serif font
    FONT_SIZE_LARGE = 14            # Large text
    FONT_SIZE_NORMAL = 10           # Normal text
    FONT_SIZE_SMALL = 9             # Small text

    # Typography weights (for display)
    FONT_WEIGHT_BOLD = "bold"
    FONT_WEIGHT_NORMAL = "normal"

    @classmethod
    def get_button_gradient_config(cls):
        """
        Returns configuration for button gradient effect (simulated).
        Tkinter doesn't support true gradients, so we use solid colors with strategic styling.
        """
        return {
            "primary": {
                "bg": cls.BTN_PRIMARY_BG,
                "fg": cls.TEXT_PRIMARY,
                "active_bg": cls.BTN_PRIMARY_ACTIVE,
                "active_fg": cls.TEXT_PRIMARY,
            },
            "secondary": {
                "bg": cls.BTN_SECONDARY_BG,
                "fg": cls.ACCENT_BLUE,
                "active_bg": cls.BTN_SECONDARY_HOVER,
                "active_fg": cls.ACCENT_BLUE,
            },
            "clear": {
                "bg": cls.BTN_CLEAR_BG,
                "fg": cls.TEXT_SECONDARY,
                "active_bg": cls.BTN_CLEAR_HOVER,
                "active_fg": cls.TEXT_PRIMARY,
            }
        }

    @classmethod
    def get_chart_colors(cls):
        """Returns color configuration for matplotlib charts."""
        return {
            "figure_bg": cls.BG_SECONDARY,
            "axis_bg": cls.CHART_AXIS,
            "matched": cls.SUCCESS_GREEN,
            "missing": cls.ERROR_RED,
            "text": cls.TEXT_PRIMARY,
            "text_secondary": cls.TEXT_SECONDARY,
        }

    @classmethod
    def get_treeview_config(cls):
        """Returns configuration for TreeView styling."""
        return {
            "background": cls.TREE_BG,
            "foreground": cls.TREE_FG,
            "fieldbackground": cls.TREE_BG,
            "selectbackground": cls.TREE_SELECT_BG,
            "selectforeground": cls.TREE_SELECT_FG,
            "heading_bg": cls.TREE_HEADING_BG,
            "heading_fg": cls.TREE_HEADING_FG,
            "border": cls.BORDER_SUBTLE,
        }
