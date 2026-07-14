# Quick Start Guide - Hospital Management System

## 🚀 Starting the Application

```bash
cd "d:\Django\Hospital Management System\myproject"
python manage.py runserver
```

Access at: `http://127.0.0.1:8000/`

---

## 🔐 Login Credentials

**Default Admin Account:**
- **Username**: `admin`
- **Password**: `admin123`

---

## 📋 Available Modules

### 1. **Doctors Management**
- **URL**: `/doctors/`
- **Features**: 
  - Add new doctors with specialization
  - View doctor details and qualifications
  - Edit doctor information
  - Remove doctors from system
- **Fields**: Name, Specialization, Registration #, Phone, Experience

### 2. **Patients Management**
- **URL**: `/patients/`
- **Features**:
  - Register new patients
  - Maintain medical history
  - Update patient information
  - Track patient contact details
- **Fields**: Name, Email, Phone, DOB, Gender, Address, Medical History

### 3. **Appointments**
- **URL**: `/appointments/`
- **Features**:
  - Schedule doctor-patient appointments
  - Track appointment status
  - View appointment details
  - Cancel/Reschedule appointments
- **Fields**: Patient, Doctor, Date/Time, Status, Notes

### 4. **Departments**
- **URL**: `/departments/`
- **Features**:
  - Manage hospital departments
  - Assign department heads
  - Track department locations
  - View department details
- **Fields**: Name, Description, Head, Phone, Location

### 5. **Pharmacy (Medicine Inventory)**
- **URL**: `/pharmacy/`
- **Features**:
  - Track medicine stock levels
  - Monitor expiry dates
  - Manage medicine pricing
  - Add new medicines
- **Fields**: Name, Description, Price, Stock, Expiry Date, Manufacturer

### 6. **Billing**
- **URL**: `/billing/`
- **Features**:
  - Create patient bills
  - Track payments
  - Monitor payment status
  - View bill history
- **Fields**: Patient, Total Amount, Paid Amount, Status, Description

---

## 🎯 CRUD Operations Guide

### **CREATE** - Add New Record

1. Navigate to module list (e.g., `/doctors/`)
2. Click "Add [Item]" button (e.g., "Add Doctor")
3. Fill in form fields
4. Click "Save"
5. Success message appears → Redirects to list view

### **READ** - View Records

1. Navigate to module list (e.g., `/doctors/`)
2. View all records in table
3. Click eye icon (👁) to view full details
4. Details page shows all fields and options
5. Click "Back" to return to list

### **UPDATE** - Edit Record

1. Go to list view and click pencil icon (✏)
2. Or open detail page and click "Edit"
3. Modify fields as needed
4. Click "Save"
5. Success message appears → Returns to detail or list

### **DELETE** - Remove Record

1. Go to list view and click trash icon (🗑)
2. Or open detail page and click "Delete"
3. Confirmation page appears with warning
4. Click "Yes, Delete" to confirm
5. Record removed → Returns to list

---

## 📊 Navigation Tips

- **Sidebar Menu**: Quick access to all modules
- **Dashboard**: Home page with stats and quick actions
- **Navbar**: Logo, user menu, logout option
- **Back Buttons**: Return to previous view
- **Breadcrumbs**: Track current location (if implemented)

---

## 🔍 Table Features

- **View**: Click eye icon to see details
- **Edit**: Click pencil icon to modify
- **Delete**: Click trash icon to remove
- **Status Badges**: Color-coded status indicators
  - 🟢 Green: Success/Active/Paid
  - 🟡 Yellow: Warning/Partial
  - 🔴 Red: Danger/Cancelled/Pending

---

## 📝 Form Tips

1. **Required Fields**: Marked with red asterisk (*)
2. **Validation**: Error messages shown in red
3. **Date Fields**: Use date picker for date selection
4. **Select Fields**: Dropdown lists for relationships
5. **Text Areas**: For longer descriptions/notes

---

## ✨ Responsive Design

The system works on:
- 📱 Mobile phones (320px+)
- 📱 Tablets (768px+)
- 💻 Desktop computers (1024px+)

**Navigation on Mobile**: Click hamburger menu (≡) to expand

---

## 🆘 Common Actions

### Logging Out
1. Click username in navbar
2. Click "Logout"
3. Redirected to home page

### Managing Doctors
```
/doctors/               → View all doctors
/doctors/create/        → Add new doctor
/doctors/1/             → View doctor #1 details
/doctors/1/edit/        → Edit doctor #1
/doctors/1/delete/      → Delete doctor #1
```

### Quick Add Buttons
- Doctors: "Add Doctor" button
- Patients: "Add Patient" button
- Appointments: "Book Appointment" button
- Departments: "Add Department" button
- Pharmacy: "Add Medicine" button
- Billing: "New Bill" button

---

## 🔒 Security

- ✅ Login required to access app
- ✅ All forms protected with CSRF tokens
- ✅ Data validation on all inputs
- ✅ Confirmation required before deletion
- ✅ Session timeout for security

---

## ⚡ Performance Tips

1. Use search to find specific records (feature coming soon)
2. Use pagination for large datasets (feature coming soon)
3. Keep browser updated for best performance
4. Clear cache if experiencing issues

---

## 🐛 Troubleshooting

### Can't Login
- Clear browser cookies
- Check username/password (admin/admin123)
- Try browser in incognito mode

### Page Not Found
- Check URL spelling
- Ensure logged in
- Try navigating from menu

### Form Won't Submit
- Check all required fields are filled
- Look for validation errors
- Ensure data format is correct

### Changes Not Saving
- Check success message
- Verify data in list view
- Try refreshing page

---

## 📞 Support

For issues or questions:
1. Check the error message
2. Review form validation
3. Ensure proper login
4. Try clearing cache

---

## 🎓 Data Entry Best Practices

1. **Enter Complete Information**: Fill all fields for accurate records
2. **Use Standard Formats**: 
   - Dates: YYYY-MM-DD
   - Phone: Include country code if applicable
   - Email: Valid email format
3. **Review Before Saving**: Double-check entries before submit
4. **Keep Notes Updated**: Add relevant information in description/notes fields
5. **Regular Updates**: Keep patient/doctor info current

---

*Last Updated: July 14, 2026*
*Hospital Management System v1.0*
