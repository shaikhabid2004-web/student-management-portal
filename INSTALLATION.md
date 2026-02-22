# Sanjivani University ERP - Installation & Running Guide

## ✅ System Status: ALL DEPENDENCIES INSTALLED

All required packages are already installed on your system:
- ✅ customtkinter 5.2.1
- ✅ Pillow 12.1.0
- ✅ packaging 26.0
- ✅ darkdetect 0.8.0

## 🚀 How to Run the Application

### Method 1: Double-Click (Easiest)
Simply double-click `run.bat` file in the project folder.

### Method 2: Command Line
```bash
py main.py
```

### Method 3: From Any Location
```bash
cd "C:\Users\shaik\Desktop\student dashboard"
py main.py
```

### Method 4: VS Code
- Press F5 (Start Debugging)
- Or use the Run button in VS Code

## 📋 What Happens When You Run

1. A GUI window opens (1600x900 resolution)
2. You see the Core Dashboard with:
   - Student metrics (Attendance, CGPA, Balance)
   - Department statistics
   - Student directory

3. Navigate using the sidebar:
   - 🏠 Core Dash
   - 💰 Fee Vault
   - 📝 Exam Center
   - 📊 Class Analytics

## 🔧 Troubleshooting

### If the window doesn't appear:
- Check your taskbar for a Python window
- Press Alt+Tab to switch windows
- The window might be behind other applications

### If you get errors:
Run this to reinstall dependencies:
```bash
py -m pip install --upgrade customtkinter pillow packaging
```

### To stop the application:
- Close the GUI window
- Or press Ctrl+C in the terminal

## 📊 Application Features

### Core Dashboard
- Real-time attendance tracking (94%)
- CGPA display (9.1)
- Balance overview (₹25,000)
- Department-wise statistics
- Student directory with search

### Fee Vault
- Total fees: ₹3,90,000
- Paid amount: ₹2,35,000
- Pending balance: ₹1,55,000
- Semester-wise breakdown
- "Pay Now" buttons for pending payments

### Exam Center
- 4 completed exams
- 2 upcoming exams
- Average marks: 88.8%
- Exam schedule with dates, times, rooms
- Grade visualization (A+, A)

### Class Analytics
- Subject-wise performance tracking
- Attendance percentages
- Average marks per subject
- Assignment completion tracking
- Performance ratings (Excellent/Good/Average)

## 🎨 Design Features

- Clean glassmorphism UI
- Sanjivani Orange (#ff9f00) theme
- Electric Cyan (#00f2ff) analytics
- Real-time millisecond-precision clock
- Smooth animations and transitions

## 💡 Quick Tips

1. **First Time Running**: Just double-click `run.bat`
2. **Navigation**: Use the sidebar buttons to switch sections
3. **Interactive Elements**: Click "Pay Now" buttons in Fee Vault
4. **Search**: Use the search bar in Student Directory
5. **Performance**: All data updates in real-time

## 📞 Support

If you encounter any issues:
1. Check that Python 3.8+ is installed
2. Verify all dependencies are installed
3. Make sure you're in the correct directory
4. Try running `run.bat` as administrator

---

**Status**: ✅ Ready to Run
**Last Verified**: All systems operational
**Python Version**: 3.14
**All Dependencies**: Installed and verified
