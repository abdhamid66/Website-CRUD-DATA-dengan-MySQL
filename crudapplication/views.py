# crudapplication/views.py
from .forms import EmployeeForm

# views.py

from django.shortcuts import render, redirect # PASTIKAN 'redirect' di-import
from .forms import EmployeeForm 
from .models import Employee

# PASTIKAN JUGA ANDA SUDAH MENGIMPORT MODEL EMPLOYEE JIKA DIPERLUKAN
# from .models import Employee 

# 1. VIEW 'EMP' (CREATE) - Menangani URL 'emp/'
def emp(request):
    if request.method == "POST":
        # Jika request adalah POST, ambil data dari form
        form = EmployeeForm(request.POST)
        
        # Cek apakah data yang disubmit valid
        if form.is_valid():
            try:
                # Simpan data ke database
                form.save()
                
                # Setelah berhasil disimpan, arahkan ke halaman daftar /show/
                return redirect('/show/') 
            except:
                # Tambahkan penanganan error jika save gagal
                pass 
    else:
        # Jika request adalah GET (pertama kali buka), tampilkan form kosong
        form = EmployeeForm()
    
    # Render template index.html dengan objek form
    return render(request, 'index.html', {'form': form})

# 2. VIEW 'show' (READ) - Menangani URL 'show/'
def show(request):
    # Logika untuk mengambil dan menampilkan semua data karyawan
    return render(request, "show.html")

# 3. VIEW 'edit' - Menangani URL 'edit/<int:id>'
# Parameter 'id' diperlukan untuk mencari data yang akan diedit
def edit(request, id):
    # Logika untuk mengambil data karyawan berdasarkan ID dan menampilkannya di form
    return render(request, "edit.html")

# 4. VIEW 'update' - Menangani URL 'update/<int:id>'
# Fungsi ini biasanya memproses data POST dari form 'edit'
def update(request, id):
    # Logika untuk menyimpan perubahan data karyawan
    # Setelah berhasil, arahkan pengguna kembali ke halaman daftar
    return redirect('/show') 

# 5. VIEW 'delete' - Menangani URL 'delete/<int:id>'
# Parameter 'id' diperlukan untuk mengidentifikasi data yang akan dihapus
def delete(request, id):
    # Logika untuk menghapus data karyawan
    # Setelah berhasil, arahkan pengguna kembali ke halaman daftar
    return redirect('/show')