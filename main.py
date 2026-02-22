"""
Sanjivani University - Enterprise Student Management ERP
Clean-Modern-Tech Aesthetic with Glassmorphism Theme
"""

import customtkinter as ctk
from tkinter import ttk, messagebox
import tkinter as tk
from PIL import Image, ImageTk, ImageFilter
from datetime import datetime, timedelta
import threading
import random

# Color Palette
SANJIVANI_ORANGE = "#ff9f00"
SLATE_GREY = "#1e293b"
ELECTRIC_CYAN = "#00f2ff"
GLASS_BG = "#1a1f2e"
GLASS_BORDER = "#2d3548"
CARD_BG = "#252b3b"
SUCCESS_GREEN = "#10b981"
WARNING_RED = "#ef4444"

class SanjivaniERP(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window Configuration
        self.title("Sanjivani University - Student Management ERP")
        self.geometry("1600x900")
        self.configure(fg_color="#0a0e1a")
        
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Student Data
        self.student_data = {
            "name": "ABID",
            "id": "SU2024001",
            "department": "Computer Science",
            "semester": "6th",
            "cgpa": 9.1,
            "attendance": 94,
            "balance": 25000
        }
        
        # Fee Data
        self.fee_structure = [
            {"semester": "Semester 1", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 65000, "status": "Paid"},
            {"semester": "Semester 2", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 65000, "status": "Paid"},
            {"semester": "Semester 3", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 65000, "status": "Paid"},
            {"semester": "Semester 4", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 40000, "status": "Partial"},
            {"semester": "Semester 5", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 0, "status": "Pending"},
            {"semester": "Semester 6", "tuition": 45000, "hostel": 15000, "misc": 5000, "paid": 0, "status": "Pending"},
        ]
        
        # Exam Data
        self.exam_data = [
            {"subject": "Data Structures", "date": "2026-02-15", "time": "10:00 AM", "room": "A-101", "marks": 85, "grade": "A"},
            {"subject": "Database Systems", "date": "2026-02-18", "time": "02:00 PM", "room": "B-205", "marks": 92, "grade": "A+"},
            {"subject": "Operating Systems", "date": "2026-02-20", "time": "10:00 AM", "room": "A-103", "marks": 88, "grade": "A"},
            {"subject": "Computer Networks", "date": "2026-02-22", "time": "02:00 PM", "room": "C-301", "marks": 90, "grade": "A+"},
            {"subject": "Software Engineering", "date": "2026-02-25", "time": "10:00 AM", "room": "A-101", "marks": None, "grade": "Upcoming"},
            {"subject": "Web Technologies", "date": "2026-02-28", "time": "02:00 PM", "room": "B-202", "marks": None, "grade": "Upcoming"},
        ]
        
        # Class Analytics Data
        self.class_analytics = {
            "subjects": [
                {"name": "Data Structures", "attendance": 96, "avg_marks": 85, "assignments": 8, "completed": 8},
                {"name": "Database Systems", "attendance": 94, "avg_marks": 88, "assignments": 6, "completed": 6},
                {"name": "Operating Systems", "attendance": 92, "avg_marks": 82, "assignments": 7, "completed": 6},
                {"name": "Computer Networks", "attendance": 95, "avg_marks": 86, "assignments": 5, "completed": 5},
                {"name": "Software Engineering", "attendance": 93, "avg_marks": 84, "assignments": 6, "completed": 5},
            ]
        }
        
        # Create main container
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Create UI Components
        self.create_sidebar()
        self.create_content_area()
        
        # Show dashboard by default
        self.show_dashboard()
        
        # Start clock update
        self.update_clock()
        
    def create_content_area(self):
        """Create main content area"""
        self.content_area = ctk.CTkFrame(
            self.main_container,
            fg_color="transparent"
        )
        self.content_area.pack(side="left", fill="both", expand=True)
        
        # Header
        self.create_header()
        
        # Content frame (will be replaced based on navigation)
        self.content_frame = ctk.CTkFrame(
            self.content_area,
            fg_color="transparent"
        )
        self.content_frame.pack(fill="both", expand=True)
        
    def create_sidebar(self):
        """Floating Sidebar with glassmorphism effect"""
        self.sidebar = ctk.CTkFrame(
            self.main_container,
            width=200,
            fg_color=GLASS_BG,
            corner_radius=20,
            border_width=1,
            border_color=GLASS_BORDER
        )
        self.sidebar.pack(side="left", fill="y", padx=(0, 20))
        self.sidebar.pack_propagate(False)
        
        # Logo/Title
        title_label = ctk.CTkLabel(
            self.sidebar,
            text="SANJIVANI\nUNIVERSITY",
            font=("Segoe UI", 16, "bold"),
            text_color=SANJIVANI_ORANGE
        )
        title_label.pack(pady=(30, 50))
        
        # Navigation Buttons
        nav_items = [
            ("🏠 Core Dash", self.show_dashboard),
            ("💰 Fee Vault", self.show_fees),
            ("📝 Exam Center", self.show_exams),
            ("📊 Class Analytics", self.show_analytics)
        ]
        
        for text, command in nav_items:
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                font=("Segoe UI", 14),
                fg_color="transparent",
                hover_color=SANJIVANI_ORANGE,
                text_color="white",
                anchor="w",
                height=50,
                command=command
            )
            btn.pack(pady=10, padx=15, fill="x")
            
    def create_header(self):
        """Minimalist header with welcome message and clock"""
        self.header = ctk.CTkFrame(
            self.content_area,
            height=80,
            fg_color=GLASS_BG,
            corner_radius=15,
            border_width=1,
            border_color=GLASS_BORDER
        )
        self.header.pack(fill="x", pady=(0, 20))
        self.header.pack_propagate(False)
        
        # Welcome message
        self.welcome_label = ctk.CTkLabel(
            self.header,
            text=f"Welcome, {self.student_data['name']}",
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        )
        self.welcome_label.pack(side="left", padx=30)
        
        # Digital Clock
        self.clock_label = ctk.CTkLabel(
            self.header,
            text="",
            font=("Consolas", 18),
            text_color=ELECTRIC_CYAN
        )
        self.clock_label.pack(side="right", padx=30)
        
        # User Avatar
        avatar_frame = ctk.CTkFrame(
            self.header,
            width=50,
            height=50,
            fg_color=SANJIVANI_ORANGE,
            corner_radius=25
        )
        avatar_frame.pack(side="right", padx=20)
        avatar_label = ctk.CTkLabel(
            avatar_frame,
            text=self.student_data['name'][:2],
            font=("Segoe UI", 16, "bold"),
            text_color="white"
        )
        avatar_label.place(relx=0.5, rely=0.5, anchor="center")
    
    def clear_content(self):
        """Clear current content"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        """Show main dashboard"""
        self.clear_content()
        self.welcome_label.configure(text=f"Welcome, {self.student_data['name']} - Core Dashboard")
        
        # Metric Tiles
        self.create_metric_tiles()
        
        # Analytics Section
        self.create_analytics_section()
        
        # Student Directory
        self.create_student_directory()
        
    def create_metric_tiles(self):
        """3D Glass cards with metrics"""
        metrics_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color="transparent"
        )
        metrics_frame.pack(fill="x", pady=(0, 20))
        
        metrics = [
            ("Attendance", f"{self.student_data['attendance']}%", ELECTRIC_CYAN, self.student_data['attendance']/100),
            ("CGPA", str(self.student_data['cgpa']), SANJIVANI_ORANGE, self.student_data['cgpa']/10),
            ("Balance", f"₹{self.student_data['balance']:,}", SUCCESS_GREEN if self.student_data['balance'] == 0 else WARNING_RED, 0.5)
        ]
        
        for i, (title, value, color, progress_val) in enumerate(metrics):
            card = ctk.CTkFrame(
                metrics_frame,
                fg_color=CARD_BG,
                corner_radius=20,
                border_width=1,
                border_color=GLASS_BORDER
            )
            card.pack(side="left", fill="both", expand=True, padx=10)
            
            # Title
            title_label = ctk.CTkLabel(
                card,
                text=title,
                font=("Segoe UI", 14),
                text_color="#94a3b8"
            )
            title_label.pack(pady=(20, 10))
            
            # Value
            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=("Segoe UI", 36, "bold"),
                text_color=color
            )
            value_label.pack(pady=(0, 10))
            
            # Progress indicator
            progress = ctk.CTkProgressBar(
                card,
                width=200,
                height=8,
                progress_color=color,
                fg_color="#1a1f2e"
            )
            progress.pack(pady=(10, 20))
            progress.set(progress_val)
            
    def create_analytics_section(self):
        """Split-screen analytics with charts"""
        analytics_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color="transparent"
        )
        analytics_frame.pack(fill="both", expand=True, pady=(0, 20))
        
        # Department Stats (Left)
        dept_frame = ctk.CTkFrame(
            analytics_frame,
            fg_color=CARD_BG,
            corner_radius=20,
            border_width=1,
            border_color=GLASS_BORDER
        )
        dept_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        dept_title = ctk.CTkLabel(
            dept_frame,
            text="📊 Department-wise Statistics",
            font=("Segoe UI", 18, "bold"),
            text_color="white"
        )
        dept_title.pack(pady=20)
        
        # Simulated bar chart
        self.create_bar_chart(dept_frame)
        
        # Student Status (Right)
        status_frame = ctk.CTkFrame(
            analytics_frame,
            fg_color=CARD_BG,
            corner_radius=20,
            border_width=1,
            border_color=GLASS_BORDER
        )
        status_frame.pack(side="left", fill="both", expand=True, padx=(10, 0))
        
        status_title = ctk.CTkLabel(
            status_frame,
            text="🎯 Student Status Distribution",
            font=("Segoe UI", 18, "bold"),
            text_color="white"
        )
        status_title.pack(pady=20)
        
        # Simulated donut chart
        self.create_donut_chart(status_frame)
        
    def create_bar_chart(self, parent):
        """Create visual bar chart representation"""
        chart_frame = ctk.CTkFrame(parent, fg_color="transparent")
        chart_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        departments = [
            ("Computer Science", 450, ELECTRIC_CYAN),
            ("Mechanical", 380, SANJIVANI_ORANGE),
            ("Civil", 320, "#10b981"),
            ("Electrical", 290, "#8b5cf6")
        ]
        
        for dept, count, color in departments:
            dept_row = ctk.CTkFrame(chart_frame, fg_color="transparent")
            dept_row.pack(fill="x", pady=8)
            
            label = ctk.CTkLabel(
                dept_row,
                text=dept,
                font=("Segoe UI", 12),
                text_color="white",
                width=150,
                anchor="w"
            )
            label.pack(side="left")
            
            bar = ctk.CTkProgressBar(
                dept_row,
                height=25,
                progress_color=color,
                fg_color="#1a1f2e"
            )
            bar.pack(side="left", fill="x", expand=True, padx=10)
            bar.set(count / 500)
            
            count_label = ctk.CTkLabel(
                dept_row,
                text=str(count),
                font=("Segoe UI", 12, "bold"),
                text_color=color,
                width=50
            )
            count_label.pack(side="left")
            
    def create_donut_chart(self, parent):
        """Create visual donut chart representation"""
        chart_frame = ctk.CTkFrame(parent, fg_color="transparent")
        chart_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        statuses = [
            ("Active", 1240, ELECTRIC_CYAN),
            ("On Leave", 45, SANJIVANI_ORANGE),
            ("Graduated", 180, "#10b981"),
            ("Suspended", 15, "#ef4444")
        ]
        
        for status, count, color in statuses:
            status_row = ctk.CTkFrame(chart_frame, fg_color="transparent")
            status_row.pack(fill="x", pady=10)
            
            indicator = ctk.CTkFrame(
                status_row,
                width=20,
                height=20,
                fg_color=color,
                corner_radius=10
            )
            indicator.pack(side="left", padx=10)
            
            label = ctk.CTkLabel(
                status_row,
                text=status,
                font=("Segoe UI", 14),
                text_color="white",
                width=120,
                anchor="w"
            )
            label.pack(side="left")
            
            count_label = ctk.CTkLabel(
                status_row,
                text=f"{count} students",
                font=("Segoe UI", 14, "bold"),
                text_color=color
            )
            count_label.pack(side="left", padx=20)
            
    def create_student_directory(self):
        """High-level data table with search functionality"""
        directory_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color=CARD_BG,
            corner_radius=20,
            border_width=1,
            border_color=GLASS_BORDER
        )
        directory_frame.pack(fill="both", expand=True)
        
        # Header with search
        dir_header = ctk.CTkFrame(directory_frame, fg_color="transparent")
        dir_header.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            dir_header,
            text="👥 Student Directory",
            font=("Segoe UI", 18, "bold"),
            text_color="white"
        )
        title.pack(side="left")
        
        search_entry = ctk.CTkEntry(
            dir_header,
            placeholder_text="🔍 Search students...",
            width=300,
            height=40,
            fg_color="#1a1f2e",
            border_color=GLASS_BORDER
        )
        search_entry.pack(side="right")
        
        # Table
        table_frame = ctk.CTkFrame(directory_frame, fg_color="transparent")
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Table headers
        headers = ["ID", "Name", "Department", "CGPA", "Attendance", "Status"]
        header_row = ctk.CTkFrame(table_frame, fg_color="#1a1f2e", height=40)
        header_row.pack(fill="x", pady=(0, 5))
        
        for header in headers:
            label = ctk.CTkLabel(
                header_row,
                text=header,
                font=("Segoe UI", 12, "bold"),
                text_color=ELECTRIC_CYAN
            )
            label.pack(side="left", expand=True, padx=10)
        
        # Sample data rows
        students = [
            ("SU2024001", "Rahul Sharma", "Computer Science", "9.2", "96%", "Scholar"),
            ("SU2024002", "Priya Patel", "Mechanical", "8.8", "94%", "Active"),
            ("SU2024003", "Amit Kumar", "Civil", "9.0", "92%", "Scholar"),
            ("SU2024004", "Sneha Desai", "Electrical", "8.5", "89%", "Active"),
            ("SU2024005", "Vikram Singh", "Computer Science", "9.5", "98%", "Scholar"),
        ]
        
        for i, student in enumerate(students):
            row_color = "#1e2433" if i % 2 == 0 else "#181d2a"
            row = ctk.CTkFrame(table_frame, fg_color=row_color, height=50)
            row.pack(fill="x", pady=2)
            
            for j, value in enumerate(student):
                if j == 5:  # Status column
                    if value == "Scholar":
                        badge = ctk.CTkFrame(
                            row,
                            fg_color=SANJIVANI_ORANGE,
                            corner_radius=10,
                            border_width=1,
                            border_color="#ffb84d"
                        )
                        badge.pack(side="left", expand=True, padx=10, pady=8)
                        label = ctk.CTkLabel(
                            badge,
                            text=f"⭐ {value}",
                            font=("Segoe UI", 10, "bold"),
                            text_color="white"
                        )
                        label.pack(padx=15, pady=5)
                    else:
                        label = ctk.CTkLabel(
                            row,
                            text=value,
                            font=("Segoe UI", 11),
                            text_color="#94a3b8"
                        )
                        label.pack(side="left", expand=True, padx=10)
                else:
                    label = ctk.CTkLabel(
                        row,
                        text=value,
                        font=("Segoe UI", 11),
                        text_color="white" if j == 1 else "#94a3b8"
                    )
                    label.pack(side="left", expand=True, padx=10)
    
    def show_fees(self):
        """Show Fee Vault section"""
        self.clear_content()
        self.welcome_label.configure(text=f"Fee Vault - {self.student_data['name']}")
        
        # Fee Summary Cards
        summary_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        summary_frame.pack(fill="x", pady=(0, 20))
        
        total_fees = sum(f['tuition'] + f['hostel'] + f['misc'] for f in self.fee_structure)
        total_paid = sum(f['paid'] for f in self.fee_structure)
        total_pending = total_fees - total_paid
        
        summaries = [
            ("Total Fees", f"₹{total_fees:,}", ELECTRIC_CYAN),
            ("Paid Amount", f"₹{total_paid:,}", SUCCESS_GREEN),
            ("Pending", f"₹{total_pending:,}", WARNING_RED if total_pending > 0 else SUCCESS_GREEN)
        ]
        
        for title, value, color in summaries:
            card = ctk.CTkFrame(summary_frame, fg_color=CARD_BG, corner_radius=15, border_width=1, border_color=GLASS_BORDER)
            card.pack(side="left", fill="both", expand=True, padx=10)
            
            ctk.CTkLabel(card, text=title, font=("Segoe UI", 14), text_color="#94a3b8").pack(pady=(15, 5))
            ctk.CTkLabel(card, text=value, font=("Segoe UI", 28, "bold"), text_color=color).pack(pady=(0, 15))
        
        # Fee Structure Table
        table_frame = ctk.CTkFrame(self.content_frame, fg_color=CARD_BG, corner_radius=20, border_width=1, border_color=GLASS_BORDER)
        table_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(table_frame, text="💰 Fee Structure & Payment History", font=("Segoe UI", 18, "bold"), text_color="white").pack(pady=20)
        
        # Scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(table_frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
        # Headers
        headers = ["Semester", "Tuition", "Hostel", "Misc", "Total", "Paid", "Balance", "Status", "Action"]
        header_row = ctk.CTkFrame(scroll_frame, fg_color="#1a1f2e", height=40)
        header_row.pack(fill="x", pady=(0, 5))
        
        for header in headers:
            ctk.CTkLabel(header_row, text=header, font=("Segoe UI", 11, "bold"), text_color=ELECTRIC_CYAN).pack(side="left", expand=True, padx=5)
        
        # Fee rows
        for i, fee in enumerate(self.fee_structure):
            total = fee['tuition'] + fee['hostel'] + fee['misc']
            balance = total - fee['paid']
            
            row = ctk.CTkFrame(scroll_frame, fg_color="#1e2433" if i % 2 == 0 else "#181d2a", height=50)
            row.pack(fill="x", pady=2)
            
            ctk.CTkLabel(row, text=fee['semester'], font=("Segoe UI", 10), text_color="white").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{fee['tuition']:,}", font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{fee['hostel']:,}", font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{fee['misc']:,}", font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{total:,}", font=("Segoe UI", 10, "bold"), text_color="white").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{fee['paid']:,}", font=("Segoe UI", 10), text_color=SUCCESS_GREEN).pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=f"₹{balance:,}", font=("Segoe UI", 10), text_color=WARNING_RED if balance > 0 else SUCCESS_GREEN).pack(side="left", expand=True, padx=5)
            
            # Status badge
            status_color = SUCCESS_GREEN if fee['status'] == "Paid" else (SANJIVANI_ORANGE if fee['status'] == "Partial" else WARNING_RED)
            status_frame = ctk.CTkFrame(row, fg_color=status_color, corner_radius=8)
            status_frame.pack(side="left", expand=True, padx=5, pady=8)
            ctk.CTkLabel(status_frame, text=fee['status'], font=("Segoe UI", 9, "bold"), text_color="white").pack(padx=10, pady=3)
            
            # Pay button
            if balance > 0:
                pay_btn = ctk.CTkButton(row, text="Pay Now", width=80, height=30, fg_color=SANJIVANI_ORANGE, hover_color="#ffb84d",
                                       command=lambda s=fee['semester']: self.process_payment(s))
                pay_btn.pack(side="left", expand=True, padx=5)
            else:
                ctk.CTkLabel(row, text="✓ Paid", font=("Segoe UI", 10), text_color=SUCCESS_GREEN).pack(side="left", expand=True, padx=5)
    
    def process_payment(self, semester):
        """Process fee payment"""
        messagebox.showinfo("Payment", f"Payment gateway opened for {semester}\nRedirecting to payment portal...")
    
    def show_exams(self):
        """Show Exam Center section"""
        self.clear_content()
        self.welcome_label.configure(text=f"Exam Center - {self.student_data['name']}")
        
        # Exam Stats
        stats_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 20))
        
        completed = sum(1 for e in self.exam_data if e['marks'] is not None)
        upcoming = len(self.exam_data) - completed
        avg_marks = sum(e['marks'] for e in self.exam_data if e['marks'] is not None) / completed if completed > 0 else 0
        
        stats = [
            ("Completed Exams", str(completed), SUCCESS_GREEN),
            ("Upcoming Exams", str(upcoming), SANJIVANI_ORANGE),
            ("Average Marks", f"{avg_marks:.1f}%", ELECTRIC_CYAN)
        ]
        
        for title, value, color in stats:
            card = ctk.CTkFrame(stats_frame, fg_color=CARD_BG, corner_radius=15, border_width=1, border_color=GLASS_BORDER)
            card.pack(side="left", fill="both", expand=True, padx=10)
            
            ctk.CTkLabel(card, text=title, font=("Segoe UI", 14), text_color="#94a3b8").pack(pady=(15, 5))
            ctk.CTkLabel(card, text=value, font=("Segoe UI", 28, "bold"), text_color=color).pack(pady=(0, 15))
        
        # Exam Schedule & Results
        exam_frame = ctk.CTkFrame(self.content_frame, fg_color=CARD_BG, corner_radius=20, border_width=1, border_color=GLASS_BORDER)
        exam_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(exam_frame, text="📝 Exam Schedule & Results", font=("Segoe UI", 18, "bold"), text_color="white").pack(pady=20)
        
        # Scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(exam_frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Headers
        headers = ["Subject", "Date", "Time", "Room", "Marks", "Grade", "Status"]
        header_row = ctk.CTkFrame(scroll_frame, fg_color="#1a1f2e", height=40)
        header_row.pack(fill="x", pady=(0, 5))
        
        for header in headers:
            ctk.CTkLabel(header_row, text=header, font=("Segoe UI", 11, "bold"), text_color=ELECTRIC_CYAN).pack(side="left", expand=True, padx=5)
        
        # Exam rows
        for i, exam in enumerate(self.exam_data):
            exam_date = datetime.strptime(exam['date'], "%Y-%m-%d")
            is_upcoming = exam_date > datetime.now()
            
            row = ctk.CTkFrame(scroll_frame, fg_color="#1e2433" if i % 2 == 0 else "#181d2a", height=50)
            row.pack(fill="x", pady=2)
            
            ctk.CTkLabel(row, text=exam['subject'], font=("Segoe UI", 10, "bold"), text_color="white").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=exam_date.strftime("%d %b %Y"), font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=exam['time'], font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
            ctk.CTkLabel(row, text=exam['room'], font=("Segoe UI", 10), text_color=SANJIVANI_ORANGE).pack(side="left", expand=True, padx=5)
            
            if exam['marks'] is not None:
                ctk.CTkLabel(row, text=str(exam['marks']), font=("Segoe UI", 10, "bold"), text_color=SUCCESS_GREEN).pack(side="left", expand=True, padx=5)
                
                grade_color = SUCCESS_GREEN if exam['grade'] in ['A+', 'A'] else SANJIVANI_ORANGE
                grade_frame = ctk.CTkFrame(row, fg_color=grade_color, corner_radius=8)
                grade_frame.pack(side="left", expand=True, padx=5, pady=8)
                ctk.CTkLabel(grade_frame, text=exam['grade'], font=("Segoe UI", 9, "bold"), text_color="white").pack(padx=10, pady=3)
                
                ctk.CTkLabel(row, text="✓ Completed", font=("Segoe UI", 10), text_color=SUCCESS_GREEN).pack(side="left", expand=True, padx=5)
            else:
                ctk.CTkLabel(row, text="-", font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
                ctk.CTkLabel(row, text="Pending", font=("Segoe UI", 10), text_color="#94a3b8").pack(side="left", expand=True, padx=5)
                
                status_frame = ctk.CTkFrame(row, fg_color=SANJIVANI_ORANGE, corner_radius=8)
                status_frame.pack(side="left", expand=True, padx=5, pady=8)
                ctk.CTkLabel(status_frame, text="⏰ Upcoming", font=("Segoe UI", 9, "bold"), text_color="white").pack(padx=10, pady=3)
    
    def show_analytics(self):
        """Show Class Analytics section"""
        self.clear_content()
        self.welcome_label.configure(text=f"Class Analytics - {self.student_data['name']}")
        
        # Overall Performance
        perf_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        perf_frame.pack(fill="x", pady=(0, 20))
        
        avg_attendance = sum(s['attendance'] for s in self.class_analytics['subjects']) / len(self.class_analytics['subjects'])
        avg_marks = sum(s['avg_marks'] for s in self.class_analytics['subjects']) / len(self.class_analytics['subjects'])
        total_assignments = sum(s['assignments'] for s in self.class_analytics['subjects'])
        completed_assignments = sum(s['completed'] for s in self.class_analytics['subjects'])
        
        perfs = [
            ("Avg Attendance", f"{avg_attendance:.1f}%", ELECTRIC_CYAN),
            ("Avg Marks", f"{avg_marks:.1f}%", SUCCESS_GREEN),
            ("Assignments", f"{completed_assignments}/{total_assignments}", SANJIVANI_ORANGE)
        ]
        
        for title, value, color in perfs:
            card = ctk.CTkFrame(perf_frame, fg_color=CARD_BG, corner_radius=15, border_width=1, border_color=GLASS_BORDER)
            card.pack(side="left", fill="both", expand=True, padx=10)
            
            ctk.CTkLabel(card, text=title, font=("Segoe UI", 14), text_color="#94a3b8").pack(pady=(15, 5))
            ctk.CTkLabel(card, text=value, font=("Segoe UI", 28, "bold"), text_color=color).pack(pady=(0, 15))
        
        # Subject-wise Analytics
        analytics_frame = ctk.CTkFrame(self.content_frame, fg_color=CARD_BG, corner_radius=20, border_width=1, border_color=GLASS_BORDER)
        analytics_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(analytics_frame, text="📊 Subject-wise Performance Analytics", font=("Segoe UI", 18, "bold"), text_color="white").pack(pady=20)
        
        # Scrollable frame
        scroll_frame = ctk.CTkScrollableFrame(analytics_frame, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        for i, subject in enumerate(self.class_analytics['subjects']):
            subject_card = ctk.CTkFrame(scroll_frame, fg_color="#1e2433", corner_radius=15, border_width=1, border_color=GLASS_BORDER)
            subject_card.pack(fill="x", pady=10, padx=5)
            
            # Subject header
            header = ctk.CTkFrame(subject_card, fg_color="transparent")
            header.pack(fill="x", padx=20, pady=(15, 10))
            
            ctk.CTkLabel(header, text=subject['name'], font=("Segoe UI", 16, "bold"), text_color="white").pack(side="left")
            
            # Metrics
            metrics_row = ctk.CTkFrame(subject_card, fg_color="transparent")
            metrics_row.pack(fill="x", padx=20, pady=10)
            
            # Attendance
            att_frame = ctk.CTkFrame(metrics_row, fg_color="transparent")
            att_frame.pack(side="left", expand=True)
            ctk.CTkLabel(att_frame, text="Attendance", font=("Segoe UI", 10), text_color="#94a3b8").pack()
            ctk.CTkLabel(att_frame, text=f"{subject['attendance']}%", font=("Segoe UI", 18, "bold"), text_color=ELECTRIC_CYAN).pack()
            att_bar = ctk.CTkProgressBar(att_frame, width=100, height=6, progress_color=ELECTRIC_CYAN, fg_color="#1a1f2e")
            att_bar.pack(pady=5)
            att_bar.set(subject['attendance']/100)
            
            # Marks
            marks_frame = ctk.CTkFrame(metrics_row, fg_color="transparent")
            marks_frame.pack(side="left", expand=True)
            ctk.CTkLabel(marks_frame, text="Avg Marks", font=("Segoe UI", 10), text_color="#94a3b8").pack()
            ctk.CTkLabel(marks_frame, text=f"{subject['avg_marks']}%", font=("Segoe UI", 18, "bold"), text_color=SUCCESS_GREEN).pack()
            marks_bar = ctk.CTkProgressBar(marks_frame, width=100, height=6, progress_color=SUCCESS_GREEN, fg_color="#1a1f2e")
            marks_bar.pack(pady=5)
            marks_bar.set(subject['avg_marks']/100)
            
            # Assignments
            assign_frame = ctk.CTkFrame(metrics_row, fg_color="transparent")
            assign_frame.pack(side="left", expand=True)
            ctk.CTkLabel(assign_frame, text="Assignments", font=("Segoe UI", 10), text_color="#94a3b8").pack()
            ctk.CTkLabel(assign_frame, text=f"{subject['completed']}/{subject['assignments']}", font=("Segoe UI", 18, "bold"), text_color=SANJIVANI_ORANGE).pack()
            assign_bar = ctk.CTkProgressBar(assign_frame, width=100, height=6, progress_color=SANJIVANI_ORANGE, fg_color="#1a1f2e")
            assign_bar.pack(pady=5)
            assign_bar.set(subject['completed']/subject['assignments'])
            
            # Performance indicator
            perf_text = "Excellent" if subject['avg_marks'] >= 85 else "Good" if subject['avg_marks'] >= 75 else "Average"
            perf_color = SUCCESS_GREEN if subject['avg_marks'] >= 85 else SANJIVANI_ORANGE if subject['avg_marks'] >= 75 else WARNING_RED
            
            perf_badge = ctk.CTkFrame(subject_card, fg_color=perf_color, corner_radius=8)
            perf_badge.pack(pady=(0, 15))
            ctk.CTkLabel(perf_badge, text=f"Performance: {perf_text}", font=("Segoe UI", 10, "bold"), text_color="white").pack(padx=15, pady=5)
    
    def update_clock(self):
        """Update digital clock with millisecond precision"""
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S") + f".{now.microsecond // 1000:03d}"
        self.clock_label.configure(text=time_str)
        self.after(10, self.update_clock)

if __name__ == "__main__":
    app = SanjivaniERP()
