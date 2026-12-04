"""Color palettes for the application widgets and canvas."""

THEMES = ("Dark", "Light")
WHITE = "#ffffff"

DARK = {
    "background": "#101922",
    "panel": "#14202a",
    "field": "#182630",
    "border": "#405460",
    "panel_border": "#2b3d49",
    "text": "#f3f8fc",
    "muted": "#aebfc9",
    "disabled_text": "#82949f",
    "accent": "#54c8a7",
    "accent_text": "#101922",
    "accent_hover": "#6cdbbb",
    "row_action": "#233641",
    "row_action_hover": "#304955",
    "row_action_icon": WHITE,
    "delete_icon": WHITE,
    "hover": "#263a46",
    "table_frame": "#101922",
    "table": "#121e27",
    "table_border": "#344955",
    "header": "#192b36",
    "header_hover": "#263d48",
    "header_pressed": "#31525b",
    "selection": "#24564e",
    "danger": "#983c53",
    "danger_hover": "#b94c67",
    "delete": "#813c51",
    "delete_hover": "#a24f67",
    "disabled_fill": "#263741",
    "disabled_icon": "#8599a5",
    "link": "#8ccbbb",
    "arrow": "#89a0ac",
    "branch_green": "#83eca4",
    "branch_yellow": "#ffe08a",
    "branch_red": "#ff999f",
    "branch_gray": "#c3c6d2",
    "both_bg": "#184632",
    "both_fg": "#b8f5cf",
    "github_bg": "#243944",
    "github_fg": "#deeaf0",
    "local_bg": "#263640",
    "local_fg": "#e3edf1",
}

LIGHT = {
    "background": "#f0f2f8",
    "panel": "#f8f9fd",
    "field": "#ffffff",
    "border": "#b7c1d4",
    "panel_border": "#c6cede",
    "text": "#20263a",
    "muted": "#4f5c73",
    "disabled_text": "#67758a",
    "accent": "#315a9c",
    "accent_text": WHITE,
    "accent_hover": "#264a82",
    "row_action": "#e8effa",
    "row_action_hover": "#d5e3f8",
    "row_action_icon": "#315a9c",
    "delete_icon": "#a12642",
    "hover": "#e6e9f7",
    "table_frame": "#ffffff",
    "table": "#ffffff",
    "table_border": "#cbd3e3",
    "header": "#e8ecf6",
    "header_hover": "#dde2f2",
    "header_pressed": "#cfd6ed",
    "selection": "#315a9c",
    "danger": "#a12642",
    "danger_hover": "#821c34",
    "delete": "#fbe9ed",
    "delete_hover": "#f4d1da",
    "disabled_fill": "#d8deeb",
    "disabled_icon": "#647186",
    "link": "#274e89",
    "arrow": "#5b6478",
    "branch_green": "#1f6b3b",
    "branch_yellow": "#805200",
    "branch_red": "#a32942",
    "branch_gray": "#4e5b70",
    "both_bg": "#e8f5eb",
    "both_fg": "#23543a",
    "github_bg": "#eaeffa",
    "github_fg": "#34486e",
    "local_bg": "#e9ecf2",
    "local_fg": "#414b60",
}

_palette = DARK


def set_theme(theme):
    global _palette
    _palette = LIGHT if theme == "Light" else DARK


def theme_color(name):
    return _palette[name]
