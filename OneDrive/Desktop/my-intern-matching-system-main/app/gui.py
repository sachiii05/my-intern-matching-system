"""
Tkinter GUI for the Internship Recommendation System powered by Apriori CF + ranking.
"""

from __future__ import annotations

import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from recommender import InternshipRecommendationSystem
from theme import ModernDarkTheme


PLACEHOLDER_TEXT = "e.g., Python, JavaScript, React, SQL, Flask"


class InternshipRecommendationGUI:
    """Desktop interface to collect skills, train models, and show recommendations."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Internship Recommendation System - AI-Powered Career Matching")
        self.root.geometry("1400x850")
        self.root.minsize(1200, 700)
        self.root.configure(bg=ModernDarkTheme.BG_PRIMARY)

        self.status_var = tk.StringVar(value="Ready")
        self.recommender: InternshipRecommendationSystem | None = None
        self.current_recommendations: list[dict] = []

        try:
            self.recommender = InternshipRecommendationSystem()
        except Exception as exc:  # pragma: no cover - surfaced via UI
            messagebox.showerror("Initialization Error", str(exc))

        self._build_layout()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _build_layout(self) -> None:
        # Apply modern dark theme
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        # Main frame styling
        style.configure("Main.TFrame", background=ModernDarkTheme.BG_PRIMARY)

        # Label styling
        style.configure(
            "TLabel",
            background=ModernDarkTheme.BG_PRIMARY,
            foreground=ModernDarkTheme.TEXT_PRIMARY,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL)
        )

        # Label frame styling - glassmorphic cards
        style.configure(
            "TLabelframe",
            background=ModernDarkTheme.BG_SECONDARY,
            foreground=ModernDarkTheme.TEXT_PRIMARY,
            bordercolor=ModernDarkTheme.BORDER_SUBTLE,
            relief="flat",
            borderwidth=2
        )
        style.configure(
            "TLabelframe.Label",
            background=ModernDarkTheme.BG_SECONDARY,
            foreground=ModernDarkTheme.ACCENT_PURPLE,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_LARGE, "bold")
        )

        # Entry field styling
        style.configure(
            "TEntry",
            fieldbackground=ModernDarkTheme.BG_INPUT,
            foreground=ModernDarkTheme.TEXT_PRIMARY,
            bordercolor=ModernDarkTheme.BORDER_LIGHT,
            insertcolor=ModernDarkTheme.TEXT_PRIMARY
        )

        # Primary button styling (gradient effect simulated)
        style.configure(
            "Primary.TButton",
            background=ModernDarkTheme.BTN_PRIMARY_BG,
            foreground=ModernDarkTheme.TEXT_PRIMARY,
            bordercolor=ModernDarkTheme.BORDER_ACCENT,
            padding=10,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL, "bold"),
            relief="flat"
        )
        style.map(
            "Primary.TButton",
            background=[("active", ModernDarkTheme.BTN_PRIMARY_HOVER)],
            foreground=[("active", ModernDarkTheme.TEXT_PRIMARY)],
        )

        # Secondary button styling
        style.configure(
            "Secondary.TButton",
            background=ModernDarkTheme.BTN_SECONDARY_BG,
            foreground=ModernDarkTheme.ACCENT_BLUE,
            bordercolor=ModernDarkTheme.BTN_SECONDARY_BORDER,
            padding=10,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL),
            relief="flat"
        )
        style.map(
            "Secondary.TButton",
            background=[("active", ModernDarkTheme.BTN_SECONDARY_HOVER)],
            foreground=[("active", ModernDarkTheme.ACCENT_BLUE)],
        )

        # Clear button styling
        style.configure(
            "Clear.TButton",
            background=ModernDarkTheme.BTN_CLEAR_BG,
            foreground=ModernDarkTheme.TEXT_SECONDARY,
            bordercolor=ModernDarkTheme.BORDER_SUBTLE,
            padding=10,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL),
            relief="flat"
        )
        style.map(
            "Clear.TButton",
            background=[("active", ModernDarkTheme.BTN_CLEAR_HOVER)],
            foreground=[("active", ModernDarkTheme.TEXT_PRIMARY)],
        )

        # TreeView styling
        tree_config = ModernDarkTheme.get_treeview_config()
        style.configure(
            "Treeview",
            background=tree_config["background"],
            foreground=tree_config["foreground"],
            fieldbackground=tree_config["fieldbackground"],
            bordercolor=tree_config["border"],
            relief="flat",
            rowheight=30
        )
        style.configure(
            "Treeview.Heading",
            background=tree_config["heading_bg"],
            foreground=tree_config["heading_fg"],
            relief="flat",
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL, "bold")
        )
        style.map(
            "Treeview",
            background=[("selected", tree_config["selectbackground"])],
            foreground=[("selected", tree_config["selectforeground"])],
        )

        main = ttk.Frame(self.root, padding=20, style="Main.TFrame")
        main.pack(fill=tk.BOTH, expand=True)

        # Header section with title
        header_frame = tk.Frame(main, bg=ModernDarkTheme.BG_PRIMARY, height=100)
        header_frame.pack(fill=tk.X, pady=(0, 20))

        title_label = tk.Label(
            header_frame,
            text="Internship Recommendation System",
            font=(ModernDarkTheme.FONT_FAMILY, 28, "bold"),
            bg=ModernDarkTheme.BG_PRIMARY,
            fg=ModernDarkTheme.TEXT_PRIMARY
        )
        title_label.pack(pady=(10, 0))

        subtitle_label = tk.Label(
            header_frame,
            text="AI-Powered Career Matching",
            font=(ModernDarkTheme.FONT_FAMILY, 14),
            bg=ModernDarkTheme.BG_PRIMARY,
            fg=ModernDarkTheme.ACCENT_PURPLE
        )
        subtitle_label.pack()

        # Input area with modern styling
        input_frame = ttk.LabelFrame(main, text="Your Skills", padding=20)
        input_frame.pack(fill=tk.X, padx=4, pady=8)

        ttk.Label(
            input_frame,
            text="Enter comma-separated skills:",
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL)
        ).pack(anchor=tk.W, pady=(0, 8))

        # Custom styled entry
        self.skills_entry = tk.Entry(
            input_frame,
            width=120,
            bg=ModernDarkTheme.BG_INPUT,
            fg=ModernDarkTheme.TEXT_PRIMARY,
            insertbackground=ModernDarkTheme.TEXT_PRIMARY,
            relief="flat",
            borderwidth=2,
            highlightthickness=2,
            highlightbackground=ModernDarkTheme.BORDER_LIGHT,
            highlightcolor=ModernDarkTheme.ACCENT_PURPLE,
            font=(ModernDarkTheme.FONT_FAMILY, 11)
        )
        self.skills_entry.insert(0, PLACEHOLDER_TEXT)
        self.skills_entry.pack(fill=tk.X, pady=8, ipady=8)
        self.skills_entry.bind("<FocusIn>", self._clear_placeholder)
        self.skills_entry.bind("<FocusOut>", self._restore_placeholder)
        self.skills_entry.bind("<Return>", lambda _: self.request_recommendations())

        # Buttons with modern styling
        button_frame = ttk.Frame(input_frame, style="Main.TFrame")
        button_frame.pack(fill=tk.X, pady=(12, 0))

        self.train_button = ttk.Button(
            button_frame,
            text="Train Models",
            command=self.request_training,
            style="Secondary.TButton"
        )
        self.train_button.pack(side=tk.LEFT, padx=(0, 8))

        self.recommend_button = ttk.Button(
            button_frame,
            text="🚀 Find Internships",
            command=self.request_recommendations,
            style="Primary.TButton"
        )
        self.recommend_button.pack(side=tk.LEFT, padx=(0, 8))

        self.clear_button = ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_results,
            style="Clear.TButton"
        )
        self.clear_button.pack(side=tk.LEFT)

        # Results area
        center_frame = ttk.Frame(main, style="Main.TFrame")
        center_frame.pack(fill=tk.BOTH, expand=True, padx=4, pady=8)

        results_frame = ttk.LabelFrame(center_frame, text="Top Matches", padding=8)
        results_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))

        columns = ("title", "company", "cf_score", "ranking_score", "matched", "missing", "detail")
        self.tree = ttk.Treeview(results_frame, columns=columns, show="headings", height=8)
        headings = {
            "title": "Internship Title",
            "company": "Company",
            "cf_score": "CF Score",
            "ranking_score": "Confidence Score",
            "matched": "Matched Skills",
            "missing": "Missing Skills",
            "detail": "Detail",
        }
        widths = {
            "title": 220,
            "company": 180,
            "cf_score": 120,
            "ranking_score": 140,
            "matched": 220,
            "missing": 220,
            "detail": 0,
        }
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor=tk.W, stretch=col not in {"detail"})

        tree_scroll_y = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll_y.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<<TreeviewSelect>>", self._handle_row_select)

        # Detail + chart panel
        side_panel = ttk.Frame(center_frame, style="Main.TFrame")
        side_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=False)

        detail_frame = ttk.LabelFrame(side_panel, text="Recommendation Details", padding=8)
        detail_frame.pack(fill=tk.BOTH, expand=True, padx=(0, 0), pady=(0, 8))

        self.detail_text = scrolledtext.ScrolledText(
            detail_frame,
            height=10,
            wrap=tk.WORD,
            state=tk.DISABLED,
            background=ModernDarkTheme.CHART_BG,
            foreground=ModernDarkTheme.TEXT_PRIMARY,
            borderwidth=0,
            relief="flat",
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_NORMAL)
        )
        self.detail_text.pack(fill=tk.BOTH, expand=True)

        # Skill match chart
        chart_frame = ttk.LabelFrame(side_panel, text="Skill Match Overview", padding=8)
        chart_frame.pack(fill=tk.BOTH, expand=True, padx=(0, 0))

        chart_colors = ModernDarkTheme.get_chart_colors()
        self.figure = Figure(figsize=(3, 2), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor(chart_colors["axis_bg"])
        self.figure.patch.set_facecolor(chart_colors["figure_bg"])

        self.chart_canvas = FigureCanvasTkAgg(self.figure, master=chart_frame)
        self.chart_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self._update_chart(0, 0)

        # Modern status bar
        status_bar = tk.Label(
            main,
            textvariable=self.status_var,
            anchor=tk.W,
            relief="flat",
            bg=ModernDarkTheme.BG_SECONDARY,
            fg=ModernDarkTheme.TEXT_SECONDARY,
            font=(ModernDarkTheme.FONT_FAMILY, ModernDarkTheme.FONT_SIZE_SMALL),
            padx=10,
            pady=5,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground=ModernDarkTheme.BORDER_SUBTLE
        )
        status_bar.pack(fill=tk.X, padx=4, pady=(8, 0))

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------
    def _clear_placeholder(self, _event) -> None:
        if self.skills_entry.get() == PLACEHOLDER_TEXT:
            self.skills_entry.delete(0, tk.END)

    def _restore_placeholder(self, _event) -> None:
        if not self.skills_entry.get().strip():
            self.skills_entry.insert(0, PLACEHOLDER_TEXT)

    def request_training(self) -> None:
        if not self.recommender:
            messagebox.showerror("Unavailable", "Recommendation engine not initialized.")
            return

        self._set_status("Training models...")
        self._toggle_buttons(state=tk.DISABLED)

        def worker():
            try:
                summary = self.recommender.train_models(force_retrain=True)
                self.root.after(0, lambda: self._notify_success("Model training complete.", summary))
            except Exception as exc:
                self.root.after(0, lambda e=exc: self._notify_error("Training failed", e))
            finally:
                self.root.after(0, lambda: self._toggle_buttons(state=tk.NORMAL))

        threading.Thread(target=worker, daemon=True).start()

    def request_recommendations(self) -> None:
        skills = self.skills_entry.get().strip()
        if not skills or skills == PLACEHOLDER_TEXT:
            messagebox.showwarning("Missing Input", "Please enter your skills first.")
            return
        if not self.recommender:
            messagebox.showerror("Unavailable", "Recommendation engine not initialized.")
            return

        self._set_status("Generating recommendations...")
        self._toggle_buttons(state=tk.DISABLED)

        def worker():
            try:
                recommendations = self.recommender.recommend(skills, top_n=5)

                def update_ui():
                    self._render_recommendations(recommendations)
                    if recommendations:
                        self._set_status(f"Showing {len(recommendations)} recommendation(s).")
                    else:
                        self._set_status("No matching internships found.")

                self.root.after(0, update_ui)
            except Exception as exc:
                self.root.after(0, lambda e=exc: self._notify_error("Recommendation failed", e))
            finally:
                self.root.after(0, lambda: self._toggle_buttons(state=tk.NORMAL))

        threading.Thread(target=worker, daemon=True).start()

    def clear_results(self) -> None:
        self.tree.delete(*self.tree.get_children())
        self._set_detail_text("")
        self.skills_entry.delete(0, tk.END)
        self.skills_entry.insert(0, PLACEHOLDER_TEXT)
        self._update_chart(0, 0)
        self._set_status("Cleared.")

    def _handle_row_select(self, _event) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        item_id = selected[0]
        index = self.tree.index(item_id)
        if index < len(self.current_recommendations):
            rec = self.current_recommendations[index]
            self._set_detail_text(self._format_detail_text(rec))
            self._update_chart(len(rec["matched_skills"]), len(rec["missing_skills"]))

    # ------------------------------------------------------------------
    # Rendering helpers
    # ------------------------------------------------------------------
    def _render_recommendations(self, recommendations: list[dict]) -> None:
        self.current_recommendations = recommendations or []
        self.tree.delete(*self.tree.get_children())
        if not recommendations:
            self._set_detail_text("No recommendations to display.")
            self._update_chart(0, 0)
            return

        for rec in recommendations:
            detail_text = self._format_detail_text(rec)
            self.tree.insert(
                "",
                tk.END,
                values=(
                    rec["internship_title"],
                    rec["company"],
                    rec["cf_score"],
                    rec["ranking_score"],
                    ", ".join(rec["matched_skills"]) or "-",
                    ", ".join(rec["missing_skills"]) or "-",
                    detail_text,
                ),
            )
        first = self.tree.get_children()
        if first:
            self.tree.selection_set(first[0])
            self._handle_row_select(None)

    def _format_detail_text(self, rec: dict) -> str:
        lines = [
            f"Internship: {rec['internship_title']} ({rec['company']})",
            f"Location: {rec.get('location', 'N/A')} | Experience: {rec.get('minimum_experience', '0')} year(s)",
            f"Final Score: {rec['final_score']} | Match Score: {rec['match_percentage']}%",
            f"CF Score: {rec['cf_score']} | Confidence Score: {rec['ranking_score']}",
            "",
            "Required Skills:",
            ", ".join(rec["required_skills"]) or "-",
            "",
            "Preferred Skills:",
            ", ".join(rec["preferred_skills"]) or "-",
            "",
            "Matched Skills:",
            ", ".join(rec["matched_skills"]) or "-",
            "",
            "Missing Skills:",
            ", ".join(rec["missing_skills"]) or "-",
        ]
        return "\n".join(lines)

    def _set_detail_text(self, text: str) -> None:
        self.detail_text.configure(state=tk.NORMAL)
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert(tk.END, text)
        self.detail_text.configure(state=tk.DISABLED)

    def _update_chart(self, matched_count: int, missing_count: int) -> None:
        """Render a modern donut chart of matched vs missing skills."""
        chart_colors = ModernDarkTheme.get_chart_colors()
        self.ax.clear()
        self.ax.set_facecolor(chart_colors["axis_bg"])
        labels = ["Matched", "Missing"]
        values = [matched_count, missing_count]
        colors = [chart_colors["matched"], chart_colors["missing"]]

        if matched_count == 0 and missing_count == 0:
            self.ax.text(
                0.5,
                0.5,
                "No skills to display",
                ha="center",
                va="center",
                color=chart_colors["text_secondary"],
                fontsize=10,
                fontfamily=ModernDarkTheme.FONT_FAMILY
            )
        else:
            wedges, texts = self.ax.pie(
                values,
                labels=labels,
                colors=colors,
                startangle=140,
                wedgeprops={"width": 0.5, "edgecolor": ModernDarkTheme.BG_SECONDARY, "linewidth": 2},
                textprops={
                    "color": chart_colors["text"],
                    "fontsize": 9,
                    "fontweight": "bold",
                    "fontfamily": ModernDarkTheme.FONT_FAMILY
                },
            )
            # Modern legend styling
            legend = self.ax.legend(
                wedges,
                labels,
                loc="lower center",
                bbox_to_anchor=(0.5, -0.15),
                fontsize=9,
                frameon=False,
                labelcolor=chart_colors["text"]
            )

        self.ax.set_aspect("equal")
        self.chart_canvas.draw_idle()

    # ------------------------------------------------------------------
    # Utility helpers
    # ------------------------------------------------------------------
    def _toggle_buttons(self, state: str) -> None:
        for button in (self.train_button, self.recommend_button, self.clear_button):
            button.configure(state=state)

    def _set_status(self, message: str) -> None:
        self.status_var.set(message)

    def _notify_success(self, message: str, summary: dict) -> None:
        self._set_status(message)
        detail = "\n".join(f"{key}: {value}" for key, value in summary.items())
        messagebox.showinfo("Success", f"{message}\n\n{detail}")

    def _notify_error(self, title: str, exc: Exception) -> None:
        self._set_status(f"{title}. See details.")
        messagebox.showerror(title, str(exc))


