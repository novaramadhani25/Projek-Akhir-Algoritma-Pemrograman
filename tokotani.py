import csv
import os
from pathlib import Path
import pandas as pd
from datetime import datetime, timedelta, date
import time
from prettytable import PrettyTable

# Tampilan loading
def loading(text):
    try:
        for i in range(3):
            print("\r{0}  {1}".format(text, "." * i), end="")
            time.sleep(0.5)
    except Exception as e:
        print(f"\nError pada loading: {e}")

# Fitur registrasi       
def register_kasir_by_owner(current_user_role):
    """
    Fungsi register khusus untuk owner menambahkan user kasir baru.
    Hanya bisa diakses oleh user dengan role 'owner'.
    """
    try:
        if current_user_role != 'owner':
            print("\n========================================")
            print("AKSES DITOLAK!")
            print("Hanya Owner yang dapat menambahkan kasir")
            print("========================================")
            input("Tekan Enter untuk kembali")
            return
        
        os.system('cls')
        print(" ========================================")
        print("     TAMBAH USER KASIR BARU")
        print(" ========================================")
        
        username = input("Masukkan username kasir baru = ").strip()
        if not username:
            print("Username tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            return
        
        password = input("Masukkan password = ").strip()
        if not password:
            print("Password tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            return
        
        data = []
        try:
            with open('data_user.csv', 'r', encoding='utf-8') as file:
                csv_user = csv.reader(file, delimiter=',')
                next(csv_user, None)  
                for row in csv_user:
                    if row:
                        if len(row) >= 3:
                            data.append({'username': row[0], 'role': row[2]})
                        else:
                            data.append({'username': row[0], 'role': 'kasir'})
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error membaca file: {e}")
            input("Tekan Enter untuk kembali")
            return

        for row in data:
            if row['username'] == username:
                print("========================================")
                print("Username sudah terdaftar!")
                print("Silahkan gunakan username lain")
                print("========================================")
                input("Tekan Enter untuk kembali")
                return

        file_exists = Path('data_user.csv').is_file()
        with open('data_user.csv', 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=',')
            if not file_exists:
                writer.writerow(['username', 'password', 'role'])
            writer.writerow([username, password, 'kasir'])
        
        print("========================================")
        print(f"User kasir '{username}' berhasil ditambahkan!")
        print("========================================")
        input("Tekan Enter untuk kembali")
        
    except KeyboardInterrupt:
        print("\n\nPenambahan kasir dibatalkan!")
        input("Tekan Enter untuk kembali")
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")


# def register():
#     """
#     Fungsi register publik untuk registrasi owner pertama kali.
#     Setelah ada owner, registrasi kasir dilakukan melalui menu owner.
#     """
#     try:
#         os.system('cls')
#         print(" ========================================")
#         print("     REGISTRASI AKUN BARU")
#         print(" ========================================")

#         has_owner = False
#         try:
#             with open('data_user.csv', 'r', encoding='utf-8') as file:
#                 csv_user = csv.reader(file, delimiter=',')
#                 next(csv_user, None)
#                 for row in csv_user:
#                     if row and len(row) >= 3 and row[2] == 'owner':
#                         has_owner = True
#                         break
#         except FileNotFoundError:
#             pass

#         if has_owner:
#             print("========================================")
#             print("Registrasi ditutup!")
#             print("Hubungi Owner untuk membuat akun kasir")
#             print("========================================")
#             input("Tekan Enter untuk kembali")
#             return
        
#         username = input("Masukkan username = ").strip()
#         if not username:
#             print("Username tidak boleh kosong!")
#             input("Tekan Enter untuk kembali")
#             return

#         print("\n[INFO] Registrasi pertama akan menjadi Owner")
#         role = 'owner'
        
#         password = input("Masukkan password = ").strip()
#         if not password:
#             print("Password tidak boleh kosong!")
#             input("Tekan Enter untuk kembali")
#             return

#         data = []
#         try:
#             with open('data_user.csv', 'r', encoding='utf-8') as file:
#                 csv_user = csv.reader(file, delimiter=',')
#                 next(csv_user, None)
#                 for row in csv_user:
#                     if row:
#                         if len(row) >= 3:
#                             data.append({'username': row[0], 'role': row[2]})
#                         else:
#                             data.append({'username': row[0], 'role': 'kasir'})
#         except FileNotFoundError:
#             pass
#         except Exception as e:
#             print(f"Error membaca file: {e}")
#             input("Tekan Enter untuk kembali")
#             return

#         for row in data:
#             if row['username'] == username:
#                 print("========================================")
#                 print("Username sudah terdaftar")
#                 print("Silahkan registrasi dengan username lain")
#                 print("========================================")
#                 input("Tekan Enter untuk kembali")
#                 return

#         file_exists = Path('data_user.csv').is_file()
#         with open('data_user.csv', 'a', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file, delimiter=',')
#             if not file_exists:
#                 writer.writerow(['username', 'password', 'role'])
#             writer.writerow([username, password, role])
        
#         print("========================================")
#         loading("Registrasi Owner Berhasil")
#         input("Tekan Enter untuk lanjut ke login")
#         menu_regislogin()
        
#     except KeyboardInterrupt:
#         print("\n\nRegistrasi dibatalkan!")
#         input("Tekan Enter untuk kembali")
#     except Exception as e:
#         print(f"\nTerjadi kesalahan: {e}")
#         input("Tekan Enter untuk kembali")

def login():
    try:
        os.system('cls')
        print("========================================")
        print("Silahkan Login")
        print("========================================")
        username = input(" Masukkan username = ").strip()
        password = input(" Masukkan password = ").strip()
        
        if not username or not password:
            print("Username dan password tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            return None
        
        kondisi = False
        data = []
        
        try:
            with open('data_user.csv', 'r', encoding='utf-8') as file:
                data_user = csv.reader(file, delimiter=',')
                next(data_user, None)  
                for row in data_user:
                    if len(row) >= 3: 
                        data.append({'username': row[0], 'password': row[1], 'role': row[2]})
                    elif len(row) >= 2:  
                        data.append({'username': row[0], 'password': row[1], 'role': 'kasir'})
        except FileNotFoundError:
            print("File user tidak ditemukan! Silakan register terlebih dahulu.")
            input("Tekan Enter untuk kembali")
            return None
        except Exception as e:
            print(f"Error membaca file: {e}")
            input("Tekan Enter untuk kembali")
            return None
        
        for row in data:
            if row['username'] == username and row['password'] == password:
                kondisi = True
                user_role = row.get('role', 'kasir')
                menu_kasir()
        
        if not kondisi:
            os.system('cls')
            print("========================================")
            print("Username atau password salah")
            print("========================================")
            loading("Kembali ke menu login")
            input("Tekan Enter untuk kembali")
            return None
        else:
            os.system('cls')
            print("========================================")
            print("Login Berhasil")
            print(f"Role: {user_role}")
            print("========================================")
            loading("Masuk ke menu utama")
            input("Tekan Enter...")
            menu_regislogin()
            
    except KeyboardInterrupt:
        print("\n\nLogin dibatalkan!")
        input("Tekan Enter untuk kembali")
        return None
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        return None

def menu_kasir():
    try:
        while True:
            os.system('cls')
            print("========================================")
            print("          MENU KASIR")
            print("========================================")
            print("1. Pencatatan Produk")
            print("2. Transaksi (Pembelian)")
            print("3. Absensi")
            print("4. Logout")

            try:
                info_exp = False
                data_exp = []
            
                with open('dataproduk.csv', 'r') as file:
                    dataproduk = csv.reader(file, delimiter=',')
                    next(dataproduk) 
                
                    for row in dataproduk:
                        if len(row) >= 5: 
                            strTgl = str(datetime.now().date())
                            if row[4] < strTgl:
                                data_exp.append({
                                    'nama': row[0],
                                    'jenisbarang': row[1],
                                    'harga': row[2],
                                    'stok': row[3],
                                    'expireddate': row[4]
                                })
                    
                    if data_exp:
                        dp = pd.DataFrame(data_exp)
                        dp.index = range(1, len(dp) + 1)
                        print("\n⚠️  PRODUK EXPIRED:")
                        print(dp)
                    else:
                        print("\n✓ Tidak ada produk expired")
                        
            except FileNotFoundError:
                print("\n✓ Belum ada data produk")
            except Exception as e:
                print(f"\nError mengecek produk expired: {e}")

            print("========================================")
            pilihan = input("Pilih Menu [1/2/3/4]: ").strip()
            if pilihan == "1":
                menu_pencatatan()
            elif pilihan == "2":
                menu_transaksi()
            elif pilihan == "3":
                menu_absensi()
            elif pilihan == "4":
                menu_regislogin()
            else:
                print("Pilihan tidak valid!")
                input("Tekan Enter untuk kembali")
    except KeyboardInterrupt:
        return
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")

def menu_owner(username):
    while True:
        os.system('cls')
        print(" ========================================")
        print(f"     MENU OWNER - {username}")
        print(" ========================================")
        print(" 1. Tambah Kasir Baru")
        print(" 2. Lihat Rekapitulasi Laporan")
        print(" 3. Logout")
        print(" ========================================")
        
        pilih = input("Pilih menu: ").strip()
        
        if pilih == '1':
            register_kasir_by_owner('owner')  
        elif pilih == '2':
            menu_laporan(username)  
        elif pilih == '3':
            menu_regislogin()

# Fitur menampilkan data
def tampilkan_data():
    try:
        dataproduk = pd.read_csv('dataproduk.csv')
        
        if dataproduk.empty:
            print("Belum ada data produk!")
            return False
        
        dataproduk.index = range(1, len(dataproduk) + 1)
        tabel = PrettyTable()
        tabel.field_names = dataproduk.columns.tolist()
        for i in dataproduk.values:
            tabel.add_row(i)
        print(tabel)
        return True
        
    except FileNotFoundError:
        print("File dataproduk.csv tidak ditemukan!")
        return False
    except pd.errors.EmptyDataError:
        print("File dataproduk.csv kosong!")
        return False
    except Exception as e:
        print(f"Error menampilkan data: {e}")
        return False

# Fitur pencatatan produk   
def tambahdata():
    try:
        os.system('cls')
        print("========================================")
        print("         TAMBAH DATA PRODUK")
        print("========================================")
        
        nama = input("Masukkan Nama Produk: ").strip()
        if not nama:
            print("Nama produk tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        jenisProduk = input("Masukkan Jenis Produk: ").strip()
        if not jenisProduk:
            print("Jenis produk tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        harga = input("Masukkan Harga Produk: ").strip()
        if not harga.isdigit() or int(harga) <= 0:
            print("Harga harus berupa angka positif!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        stok = input("Masukkan Stok Produk: ").strip()
        if not stok.isdigit() or int(stok) < 0:
            print("Stok harus berupa angka positif atau 0!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        inputan = int(input("Masukan Berapa Hari Expired: "))
        if inputan <= 0:
            print("Hari expired harus lebih dari 0!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        hari = datetime.now().date()
        expireddate = hari + timedelta(days=inputan)
        
        with open('dataproduk.csv', 'a', newline='') as file:
            tambah = csv.writer(file, delimiter=',')
            tambah.writerow([nama, jenisProduk, harga, stok, expireddate])
        
        loading("Menambahkan Data")
        os.system('cls')
        print("========================================")
        print("Data berhasil ditambahkan!")
        print("========================================")
        input("Tekan Enter untuk kembali ke menu")
        menu_pencatatan()
        
    except ValueError:
        print("Input tidak valid! Masukkan angka yang benar.")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()

def lihatdata():
    try:
        os.system('cls')
        loading("Menampilkan Data")
        os.system('cls')
        print("========================================")
        print("           LIHAT DATA PRODUK")
        print("========================================")
        
        if not tampilkan_data():
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        print("========================================")
        inputan = input('Ada yang ingin dicari? (1=Ya, 0=Kembali): ').strip()
        
        if inputan == "1":
            nama = input("Masukkan Nama Produk yang ingin dicari: ").strip()
            if not nama:
                print("Nama tidak boleh kosong!")
                input("Tekan Enter untuk kembali")
                lihatdata()
                return
            
            cari = pd.read_csv('dataproduk.csv')
            hasil = cari[cari['nama'].str.contains(nama, case=False, na=False)]
            
            if hasil.empty:
                print(f"Produk dengan nama '{nama}' tidak ditemukan!")
            else:
                hasil.index = range(1, len(hasil) + 1)
                print("\n========================================")
                print("         HASIL PENCARIAN")
                print("========================================")
                print(hasil)
        elif inputan == "0":
            menu_pencatatan()
            return
        else:
            print('Inputan tidak valid!')
            input("Tekan Enter untuk kembali")
            lihatdata()
            return
        
        input("\nTekan Enter untuk kembali")
        menu_pencatatan()
        
    except FileNotFoundError:
        print("File dataproduk.csv tidak ditemukan!")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()

def hapusdata():
    try:
        os.system('cls')
        loading("Menampilkan Data")
        os.system('cls')
        print(" ========================================")
        print("           HAPUS DATA PRODUK")
        print(" ========================================")


        if not tampilkan_data():
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return

        if not Path('dataproduk.csv').exists() or pd.read_csv('dataproduk.csv').empty:
            print("Database produk kosong. Tidak ada data untuk dihapus.")
            input("Tekan Enter untuk kembali")
            hapusdata()
            return

        nama = input("Masukkan nama produk yang ingin dicari : ").strip()
       
        if not nama:
            print("Pencarian tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            hapusdata()
            return

        cari = pd.read_csv('dataproduk.csv')
    
        hasil = cari[cari['nama'].str.contains(nama, case=False, na=False)]

        if hasil.empty:
            print(f"Data produk dengan nama '{nama}' tidak ditemukan.")
            input("Tekan Enter untuk kembali")
            hapusdata()
            return

        original_indices = hasil.index.tolist()
        hasil.index = range(1, len(hasil) + 1)
       
        print("\nData yang ditemukan:")
        print(hasil)

        while True:
            try:
                hapus = input("Pilih nomor urut data yang ingin dihapus (atau 'batal' untuk kembali): ").lower().strip()
               
                if hapus == 'batal':
                    print("Penghapusan dibatalkan.")
                    loading("Kembali ke menu owner")
                    menu_pencatatan()
                    return

                hapus = int(hapus)
                if 1 <= hapus <= len(hasil):
                    print("\nAnda memilih data:")
                    print(hasil.loc[[hapus]])

                    konfirmasi = input("Yakin ingin menghapus data ini? (y/n): ").lower().strip()
                    if konfirmasi == 'y':
                       
                        index_asli_yang_akan_dihapus = original_indices[hapus - 1]
                        cari = cari.drop(index_asli_yang_akan_dihapus)  
                        cari.to_csv('dataproduk.csv', index=False)
                       
                        loading("Menghapus Data")
                        print("\n========================================")
                        print("Data berhasil dihapus!")
                        print("========================================")
                        input("Tekan Enter untuk kembali")
                        menu_pencatatan()
                        return

                    elif konfirmasi == 'n':
                        print("Penghapusan dibatalkan.")
                        input("Tekan Enter untuk melanjutkan")
                        continue
                    else:
                        print("Input tidak valid. Silakan masukkan 'y' atau 'n'.")
                        input("Tekan Enter untuk melanjutkan")
                        continue
                else:
                    print(f"Nomor urut harus antara 1 sampai {len(hasil)}.")
                    input("Tekan Enter untuk melanjutkan")
                    continue
            except ValueError:
                print("Input tidak valid. Silakan masukkan nomor urut atau 'batal'.")
                input("Tekan Enter untuk melanjutkan")
            except Exception as e:
                print(f"Terjadi kesalahan saat penghapusan: {e}")
                input("Tekan Enter untuk melanjutkan")

    except KeyboardInterrupt:
        print("\nPenghapusan dibatalkan!")
        input("Tekan Enter untuk kembali")
    except Exception as e:
        print(f"\nTerjadi kesalahan umum: {e}")
        input("Tekan Enter untuk kembali")

def editdata():
    try:
        os.system('cls')
        loading("Menampilkan Data")
        os.system('cls')
        print("========================================")
        print("          EDIT DATA PRODUK")
        print("========================================")
        
        if not tampilkan_data():
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            return
        
        df = pd.read_csv('dataproduk.csv')
        print("========================================")
        pilihan = input('Ada yang ingin dicari? (1=Ya, 0=Kembali): ').strip()
        
        if pilihan == "1":
            nama = input("Masukkan Nama Produk yang ingin dicari: ").strip()
            if not nama:
                print("Nama tidak boleh kosong!")
                input("Tekan Enter untuk kembali")
                editdata()
                return
            
            cari = pd.read_csv('dataproduk.csv')
            hasil = cari[cari['nama'].str.contains(nama, case=False, na=False)]
            
            if hasil.empty:
                print(f"Produk dengan nama '{nama}' tidak ditemukan!")
                input("Tekan Enter untuk kembali")
                editdata()
                return

            index_asli_list = hasil.index.tolist()

            hasil_tampil = hasil.reset_index(drop=True)
            hasil_tampil.index = range(1, len(hasil_tampil) + 1)
            
            print("\n========================================")
            print("         HASIL PENCARIAN")
            print("========================================")
            print(hasil_tampil)
            print("========================================")
            
            edit = int(input("Pilih nomor yang ingin diedit: "))
            
            if edit < 1 or edit > len(hasil_tampil):
                print("Nomor tidak valid!")
                input("Tekan Enter untuk kembali")
                editdata()
                return

            index_asli = index_asli_list[edit - 1]
            
            print("\n========================================")
            print("1. Nama Produk")
            print("2. Jenis Produk")
            print("3. Harga Produk")
            print("4. Stok Produk")
            print("5. Expired Date")
            print("6. Kembali")
            print("========================================")
            pilihan_edit = input("Pilih yang ingin diedit [1/2/3/4/5/6]: ").strip()
            
            if pilihan_edit == "1":
                nama_baru = input("Masukkan Nama Produk baru: ").strip()
                if not nama_baru:
                    print("Nama tidak boleh kosong!")
                    input("Tekan Enter untuk kembali")
                    editdata()
                    return
                df.at[index_asli, 'nama'] = nama_baru
                df.to_csv('dataproduk.csv', index=False)    
                loading("Mengedit Data")
                os.system('cls')
                print("Data berhasil diubah!")
                
            elif pilihan_edit == "2":
                jenis_baru = input("Masukkan Jenis Produk baru: ").strip()
                if not jenis_baru:
                    print("Jenis tidak boleh kosong!")
                    input("Tekan Enter untuk kembali")
                    editdata()
                    return
                df.at[index_asli, 'jenisbarang'] = jenis_baru
                df.to_csv('dataproduk.csv', index=False)
                loading("Mengedit Data")
                os.system('cls')
                print("Data berhasil diubah!")
                
            elif pilihan_edit == "3":
                harga_baru = input("Masukkan Harga Produk baru: ").strip()
                if not harga_baru.isdigit() or int(harga_baru) <= 0:
                    print("Harga harus berupa angka positif!")
                    input("Tekan Enter untuk kembali")
                    editdata()
                    return
                df.at[index_asli, 'harga'] = int(harga_baru)
                df.to_csv('dataproduk.csv', index=False)
                loading("Mengedit Data")
                os.system('cls')
                print("Data berhasil diubah!")
                
            elif pilihan_edit == "4":
                stok_baru = input("Masukkan Stok Produk baru: ").strip()
                if not stok_baru.isdigit() or int(stok_baru) < 0:
                    print("Stok harus berupa angka positif atau 0!")
                    input("Tekan Enter untuk kembali")
                    editdata()
                    return
                df.at[index_asli, 'stok'] = int(stok_baru)
                df.to_csv('dataproduk.csv', index=False)
                loading("Mengedit Data")
                os.system('cls')
                print("Data berhasil diubah!")
                
            elif pilihan_edit == "5":
                hari_input = int(input("Masukkan jumlah hari: "))
                if hari_input <= 0:
                    print("Hari harus lebih dari 0!")
                    input("Tekan Enter untuk kembali")
                    editdata()
                    return
                hari = datetime.now().date()
                expired = hari + timedelta(days=hari_input)
                df.at[index_asli, 'expireddate'] = expired
                df.to_csv('dataproduk.csv', index=False)
                loading("Mengedit Data")
                os.system('cls')
                print("Data berhasil diubah!")
                
            elif pilihan_edit == "6":
                menu_pencatatan()
                return
            else:
                print("Pilihan tidak valid!")
            
            input("Tekan Enter untuk kembali")
            editdata()
            
        elif pilihan == "0":
            menu_pencatatan()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            editdata()
            
    except ValueError:
        print("Input tidak valid! Masukkan angka yang benar.")
        input("Tekan Enter untuk kembali")
        editdata()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()

def tambah_pembelian():
    try:
        os.system('cls')
        print("========================================")
        print("         TRANSAKSI PEMBELIAN")
        print("========================================")
        
        if not tampilkan_data():
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return
        
        print("========================================")
        nama = input("Masukkan Nama Produk yang ingin dibeli: ").strip()
        
        if not nama:
            print("Nama produk tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return
        
        df = pd.read_csv('dataproduk.csv')
        produk = df[df['nama'] == nama]
        
        if produk.empty:
            print("========================================")
            print("Produk tidak ditemukan!")
            print("========================================")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return

        jenisbarang = produk['jenisbarang'].values[0]
        harga = int(produk['harga'].values[0])
        stok_tersedia = int(produk['stok'].values[0])
        
        print("========================================")
        print(f"Nama Produk   : {nama}")
        print(f"Jenis Produk  : {jenisbarang}")
        print(f"Harga         : Rp {harga:,}")
        print(f"Stok Tersedia : {stok_tersedia}")
        print("========================================")

        jumlah = int(input("Masukkan Jumlah Produk: "))

        if jumlah <= 0:
            print("========================================")
            print("Jumlah pembelian harus lebih dari 0!")
            print("========================================")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return
        
        if jumlah > stok_tersedia:
            print("========================================")
            print(f"Stok tidak mencukupi! Stok tersedia: {stok_tersedia}")
            print("========================================")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return

        total = harga * jumlah

        print("========================================")
        print("        RINGKASAN PEMBELIAN")
        print("========================================")
        print(f"Nama Produk   : {nama}")
        print(f"Jenis Produk  : {jenisbarang}")
        print(f"Harga Satuan  : Rp {harga:,}")
        print(f"Jumlah        : {jumlah}")
        print(f"Total         : Rp {total:,}")
        print("========================================")
        
        konfirmasi = input("Lanjutkan pembelian? (y/n): ").lower()
        
        if konfirmasi == 'y':
            stok_baru = stok_tersedia - jumlah
            df.loc[df['nama'] == nama, 'stok'] = stok_baru
            df.to_csv('dataproduk.csv', index=False)
            
            with open('datapembelian.csv', 'a', newline='') as file:
                writer = csv.writer(file, delimiter=',')
                writer.writerow([nama, jenisbarang, harga, jumlah, total])
            
            loading("Memproses Pembelian")
            os.system('cls')
            print("========================================")
            print("Pembelian berhasil!")
            print(f"Stok tersisa: {stok_baru}")
            print("========================================")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
        else:
            print("Pembelian dibatalkan!")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            
    except ValueError:
        print("========================================")
        print("Input tidak valid! Masukkan angka yang benar.")
        print("========================================")
        input("Tekan Enter untuk kembali")
        menu_pembelian()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pembelian()
    except Exception as e:
        print("========================================")
        print(f"Terjadi kesalahan: {e}")
        print("========================================")
        input("Tekan Enter untuk kembali")
        menu_pembelian()

def edit_pembelian():
    try:
        os.system('cls')
        print("========================================")
        print("         EDIT DATA PEMBELIAN")
        print("========================================")
        
        try:
            datapembelian = pd.read_csv('datapembelian.csv')
            
            if datapembelian.empty:
                print("Belum ada data pembelian!")
                input("Tekan Enter untuk kembali")
                menu_pembelian()
                return
            
            datapembelian.index = range(1, len(datapembelian) + 1)
            tabel = PrettyTable()
            tabel.field_names = ['No'] + datapembelian.columns.tolist()
            for idx, row in datapembelian.iterrows():
                tabel.add_row([idx] + row.tolist())
            print(tabel)
        except FileNotFoundError:
            print("Data pembelian tidak ditemukan!")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return
        
        print("========================================")
        nomor = int(input("Pilih nomor yang ingin diedit (0=kembali): "))
        
        if nomor == 0:
            menu_pembelian()
            return
        
        if nomor < 1 or nomor > len(datapembelian):
            print("Nomor tidak valid!")
            input("Tekan Enter untuk kembali")
            edit_pembelian()
            return

        nama_produk = datapembelian.at[nomor, 'nama']
        jenisbarang = datapembelian.at[nomor, 'jenisbarang']
        harga_lama = int(datapembelian.at[nomor, 'harga'])
        jumlah_lama = int(datapembelian.at[nomor, 'jumlah'])
        
        print("========================================")
        print("        DATA PEMBELIAN SAAT INI")
        print("========================================")
        print(f"Nama Produk   : {nama_produk}")
        print(f"Jenis Produk  : {jenisbarang}")
        print(f"Harga         : Rp {harga_lama:,}")
        print(f"Jumlah        : {jumlah_lama}")
        print(f"Total         : Rp {(harga_lama * jumlah_lama):,}")
        print("========================================")
        print("\nApa yang ingin diedit?")
        print("1. Jumlah Produk")
        print("2. Harga Produk")
        print("3. Kembali")
        print("========================================")
        
        pilihan = input("Pilih menu [1/2/3]: ").strip()
        
        if pilihan == "1":
            jumlah_baru = int(input("Masukkan jumlah baru: "))
            
            if jumlah_baru <= 0:
                print("Jumlah harus lebih dari 0!")
                input("Tekan Enter untuk kembali")
                edit_pembelian()
                return

            selisih = jumlah_baru - jumlah_lama

            df_produk = pd.read_csv('dataproduk.csv')
            produk_idx = df_produk[df_produk['nama'] == nama_produk].index
            
            if not produk_idx.empty:
                stok_sekarang = int(df_produk.at[produk_idx[0], 'stok'])
                stok_baru = stok_sekarang - selisih
                
                if stok_baru < 0:
                    print(f"Stok tidak mencukupi! Stok tersedia: {stok_sekarang}")
                    input("Tekan Enter untuk kembali")
                    edit_pembelian()
                    return
                
                df_produk.at[produk_idx[0], 'stok'] = stok_baru
                df_produk.to_csv('dataproduk.csv', index=False)

            total_baru = harga_lama * jumlah_baru
            datapembelian.at[nomor, 'jumlah'] = jumlah_baru
            datapembelian.at[nomor, 'total'] = total_baru
            datapembelian.to_csv('datapembelian.csv', index=False)
            
            loading("Mengupdate Data")
            os.system('cls')
            print("========================================")
            print("Data berhasil diubah!")
            print(f"Jumlah baru: {jumlah_baru}")
            print(f"Total baru: Rp {total_baru:,}")
            print("========================================")
            input("Tekan Enter untuk kembali")
            edit_pembelian()
            
        elif pilihan == "2":
            harga_baru = int(input("Masukkan harga baru: "))
            
            if harga_baru <= 0:
                print("Harga harus lebih dari 0!")
                input("Tekan Enter untuk kembali")
                edit_pembelian()
                return
            
            total_baru = harga_baru * jumlah_lama
            datapembelian.at[nomor, 'harga'] = harga_baru
            datapembelian.at[nomor, 'total'] = total_baru
            datapembelian.to_csv('datapembelian.csv', index=False)
            
            loading("Mengupdate Data")
            os.system('cls')
            print("========================================")
            print("Data berhasil diubah!")
            print(f"Harga baru: Rp {harga_baru:,}")
            print(f"Total baru: Rp {total_baru:,}")
            print("========================================")
            input("Tekan Enter untuk kembali")
            edit_pembelian()
            
        elif pilihan == "3":
            menu_pembelian()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            edit_pembelian()
            
    except ValueError:
        print("Input tidak valid! Masukkan angka yang benar.")
        input("Tekan Enter untuk kembali")
        edit_pembelian()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pembelian()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        edit_pembelian()

def hapus_pembelian():
    try:
        os.system('cls')
        print("========================================")
        print("         HAPUS DATA PEMBELIAN")
        print("========================================")
        
        try:
            datapembelian = pd.read_csv('datapembelian.csv')
            
            if datapembelian.empty:
                print("Belum ada data pembelian!")
                input("Tekan Enter untuk kembali")
                menu_pembelian()
                return
            
            datapembelian.index = range(1, len(datapembelian) + 1)
            tabel = PrettyTable()
            tabel.field_names = ['No'] + datapembelian.columns.tolist()
            for idx, row in datapembelian.iterrows():
                tabel.add_row([idx] + row.tolist())
            print(tabel)
        except FileNotFoundError:
            print("Data pembelian tidak ditemukan!")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            return
        
        print("========================================")
        nomor = int(input("Pilih nomor yang ingin dihapus (0=kembali): "))
        
        if nomor == 0:
            menu_pembelian()
            return
        
        if nomor < 1 or nomor > len(datapembelian):
            print("Nomor tidak valid!")
            input("Tekan Enter untuk kembali")
            hapus_pembelian()
            return

        nama_produk = datapembelian.at[nomor, 'nama']
        jenisbarang = datapembelian.at[nomor, 'jenisbarang']
        harga = int(datapembelian.at[nomor, 'harga'])
        jumlah = int(datapembelian.at[nomor, 'jumlah'])
        total = int(datapembelian.at[nomor, 'total'])
        
        print("========================================")
        print("     DATA YANG AKAN DIHAPUS")
        print("========================================")
        print(f"Nama Produk   : {nama_produk}")
        print(f"Jenis Produk  : {jenisbarang}")
        print(f"Harga         : Rp {harga:,}")
        print(f"Jumlah        : {jumlah}")
        print(f"Total         : Rp {total:,}")
        print("========================================")
        
        konfirmasi = input("Yakin ingin menghapus? (y/n): ").lower()
        
        if konfirmasi == 'y':

            df_produk = pd.read_csv('dataproduk.csv')
            produk_idx = df_produk[df_produk['nama'] == nama_produk].index
            
            if not produk_idx.empty:
                stok_sekarang = int(df_produk.at[produk_idx[0], 'stok'])
                stok_baru = stok_sekarang + jumlah
                df_produk.at[produk_idx[0], 'stok'] = stok_baru
                df_produk.to_csv('dataproduk.csv', index=False)
                print(f"Stok {nama_produk} dikembalikan: +{jumlah}")

            datapembelian = datapembelian.drop(nomor)
            datapembelian.reset_index(drop=True, inplace=True)
            datapembelian.to_csv('datapembelian.csv', index=False)
            
            loading("Menghapus Data")
            os.system('cls')
            print("========================================")
            print("Data berhasil dihapus!")
            print("========================================")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
        else:
            print("Penghapusan dibatalkan!")
            input("Tekan Enter untuk kembali")
            hapus_pembelian()
            
    except ValueError:
        print("Input tidak valid! Masukkan angka yang benar.")
        input("Tekan Enter untuk kembali")
        hapus_pembelian()
    except KeyboardInterrupt:
        print("\n\nProses dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_pembelian()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        hapus_pembelian()

def menu_pencatatan():
    try:
        os.system('cls')
        print("========================================")
        print("       MENU PENCATATAN PRODUK")
        print("========================================")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Hapus Data")
        print("4. Edit Data")
        print("5. Kembali")
        print("========================================")
        pilihan = input("Pilih Menu [1/2/3/4/5]: ").strip()
        
        if pilihan == "1":
            if not (Path('dataproduk.csv').is_file()):
                with open('dataproduk.csv', 'w', newline='') as filecsv:
                    header = csv.DictWriter(filecsv, fieldnames=[
                        'nama', 'jenisbarang', 'harga', 'stok', 'expireddate'
                    ], delimiter=',')
                    header.writeheader()
            tambahdata()
        elif pilihan == "2":
            lihatdata()
        elif pilihan == "3":
            hapusdata()
        elif pilihan == "4":
            editdata()
        elif pilihan == "5":
            menu_kasir()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            menu_pencatatan()
            
    except KeyboardInterrupt:
        print("\n\nKembali ke menu utama...")
        menu_kasir()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_pencatatan()

def menu_pembelian():
    try:
        os.system('cls')
        print("========================================")
        print("       MENU TRANSAKSI PEMBELIAN")
        print("========================================")
        print("1. Tambah Data Pembelian")
        print("2. Edit Data Pembelian")
        print("3. Hapus Data Pembelian")
        print("4. Kembali")
        print("========================================")
        pilihan = input("Pilih Menu [1/2/3/4]: ").strip()
        
        if pilihan == "1":
            tambah_pembelian()
        elif pilihan == "2":
            edit_pembelian()
        elif pilihan == "3":
            hapus_pembelian()
        elif pilihan == "4":
            menu_kasir()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            menu_pembelian()
            
    except KeyboardInterrupt:
        print("\n\nKembali ke menu utama...")
        menu_kasir()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_pembelian()

def menu_absensi():
    try:
        os.system('cls')
        print("========================================")
        print("            MENU ABSENSI")
        print("========================================")
        
        namakaryawan = input("Nama Karyawan: ").strip()
        if not namakaryawan:
            print("Nama karyawan tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            menu_kasir()
            return
        
        shift = input("Shift [pagi/siang/malam]: ").strip().lower()
        
        if shift not in ['pagi', 'siang','malam']:
            print("Shift tidak valid! Pilih 'pagi' atau 'siang'")
            input("Tekan Enter untuk kembali")
            menu_absensi()
            return
        
        tanggal = datetime.now().strftime("%Y-%m-%d")
        waktu = datetime.now().strftime("%H:%M:%S")

        if shift == "pagi":
            if waktu > "07:00:00":
                absen = "Terlambat"
            else:
                absen = "Hadir"
        elif shift == "siang":
            if waktu > "13:30:00":
                absen = "Terlambat"
            else:
                absen = "Hadir"
        elif shift == "malam":
            if waktu > "19:00:00":
                absen = "Terlambat"
            else:
                absen = "Hadir"
        
        with open('data_absensi.csv', 'a', newline='') as file:
            data_absensi = csv.writer(file, delimiter=',')
            data_absensi.writerow([namakaryawan, shift, tanggal, waktu, absen])
        
        print("========================================")
        print("         HASIL ABSENSI")
        print("========================================")
        print(f"Nama Karyawan : {namakaryawan}")
        print(f"Shift         : {shift.capitalize()}")
        print(f"Tanggal       : {tanggal}")
        print(f"Waktu         : {waktu}")
        print(f"Status        : {absen}")
        print("========================================")
        loading("Menyimpan Data Absensi")
        os.system('cls')
        print("========================================")
        print("Absensi berhasil!")
        print("========================================")
        input("Tekan Enter untuk kembali ke menu")
        menu_kasir()
        
    except KeyboardInterrupt:
        print("\n\nAbsensi dibatalkan!")
        input("Tekan Enter untuk kembali")
        menu_kasir()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_kasir()

def menu_transaksi():
    try:
        os.system('cls')
        print("========================================")
        print("           MENU TRANSAKSI")
        print("========================================")
        print("1. Pembelian")
        print("2. Kembali")
        print("========================================")
        pilihan = input("Pilih Menu [1/2]: ").strip()
        
        if pilihan == "1":
            if not (Path('datapembelian.csv').is_file()):
                with open('datapembelian.csv', 'w', newline='') as filecsv:
                    header = csv.DictWriter(filecsv, fieldnames=[
                        'nama', 'jenisbarang', 'harga', 'jumlah', 'total'
                    ], delimiter=',')
                    header.writeheader()
            menu_pembelian()
        elif pilihan == "2":
            menu_kasir()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            menu_transaksi()
            
    except KeyboardInterrupt:
        print("\n\nKembali ke menu utama...")
        menu_kasir()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_transaksi()

def cetak_garis(karakter="=", panjang=80):
    """Fungsi untuk mencetak garis pemisah"""
    print(karakter * panjang)

def cetak_header(judul):
    """Fungsi untuk mencetak header laporan"""
    cetak_garis("=", 80)
    print(judul.center(80))
    print(f"Tanggal: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}".center(80))
    cetak_garis("=", 80)

def laporan_pembelian(username):
    """Fungsi untuk menampilkan laporan rekapitulasi pembelian"""
    try:
        os.system('cls')
        print("\n")
        cetak_header("LAPORAN REKAPITULASI PEMBELIAN")
        
        try:
            datapembelian = pd.read_csv('datapembelian.csv')
            if datapembelian.empty:
                print("\n")
                print("┌" + "─" * 78 + "┐")
                print("│" + "BELUM ADA DATA PEMBELIAN".center(78) + "│")
                print("└" + "─" * 78 + "┘")
                input("\nTekan Enter untuk kembali")
                menu_laporan(username)
                return
            
            # Buat tabel dengan PrettyTable
            tabel = PrettyTable()
            tabel.field_names = ["No", "Nama Produk", "Jenis", "Harga (Rp)", "Jumlah", "Total (Rp)"]
            
            # Set alignment
            tabel.align["No"] = "c"
            tabel.align["Nama Produk"] = "l"
            tabel.align["Jenis"] = "l"
            tabel.align["Harga (Rp)"] = "r"
            tabel.align["Jumlah"] = "c"
            tabel.align["Total (Rp)"] = "r"
            
            # Tambahkan data ke tabel
            total_pembelian = 0
            total_item = 0
            for idx, row in datapembelian.iterrows():
                harga = int(row['harga'])
                jumlah = int(row['jumlah'])
                total = int(row['total'])
                
                tabel.add_row([
                    idx + 1,
                    row['nama'],
                    row['jenisbarang'],
                    f"{harga:,}",
                    jumlah,
                    f"{total:,}"
                ])
                
                total_pembelian += total
                total_item += jumlah
            


            print("\n")
            print(tabel)
            
            # Tampilkan ringkasan
            print("\n")
            cetak_garis("-", 80)
            ringkasan = PrettyTable()
            ringkasan.field_names = ["Keterangan", "Nilai"]
            ringkasan.align["Keterangan"] = "l"
            ringkasan.align["Nilai"] = "r"
            ringkasan.add_row(["Total Transaksi", f"{len(datapembelian)} transaksi"])
            ringkasan.add_row(["Total Item Terjual", f"{total_item} item"])
            ringkasan.add_row(["Total Pendapatan", f"Rp {total_pembelian:,}"])
            print(ringkasan)
            cetak_garis("-", 80)
            
        except FileNotFoundError:
            print("\n")
            print("┌" + "─" * 78 + "┐")
            print("│" + "FILE DATA PEMBELIAN TIDAK DITEMUKAN!".center(78) + "│")
            print("└" + "─" * 78 + "┘")
        except Exception as e:
            print(f"\n⚠️  Error: {e}")
        
        cetak_garis("=", 80)
        input("\nTekan Enter untuk kembali")
        menu_laporan(username)
        
    except KeyboardInterrupt:
        print("\n\nKembali ke menu...")
        menu_laporan(username)
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_laporan(username)


def laporan_absensi(username):
    """Fungsi untuk menampilkan laporan rekapitulasi absensi"""
    try:
        os.system('cls')
        print("\n")
        cetak_header("LAPORAN REKAPITULASI ABSENSI")
        
        try:
            dataabsensi = pd.read_csv('data_absensi.csv')
            
            if dataabsensi.empty:
                print("\n")
                print("┌" + "─" * 78 + "┐")
                print("│" + "BELUM ADA DATA ABSENSI".center(78) + "│")
                print("└" + "─" * 78 + "┘")
                input("\nTekan Enter untuk kembali")
                menu_laporan(username)
                return
            
            # Buat tabel dengan PrettyTable
            tabel = PrettyTable()
            tabel.field_names = ["No", "Nama Karyawan", "Shift", "Tanggal", "Waktu", "Status"]
            
            # Set alignment
            tabel.align["No"] = "c"
            tabel.align["Nama Karyawan"] = "l"
            tabel.align["Shift"] = "c"
            tabel.align["Tanggal"] = "c"
            tabel.align["Waktu"] = "c"
            tabel.align["Status"] = "c"
            
            # Tambahkan data ke tabel dengan warna status
            hadir = 0
            terlambat = 0
            
            for idx, row in dataabsensi.iterrows():
                status = row['absen']
                if status == 'Hadir':
                    hadir += 1
                    status_display = "✓ Hadir"
                else:
                    terlambat += 1
                    status_display = "⚠ Terlambat"
                
                tabel.add_row([
                    idx + 1,
                    row['namakaryawan'],
                    row['shift'].capitalize(),
                    row['tanggal'],
                    row['waktu'],
                    status_display
                ])
            
            print("\n")
            print(tabel)
            
            # Statistik Absensi
            print("\n")
            cetak_garis("-", 80)
            statistik = PrettyTable()
            statistik.field_names = ["Statistik Absensi", "Jumlah", "Persentase"]
            statistik.align["Statistik Absensi"] = "l"
            statistik.align["Jumlah"] = "c"
            statistik.align["Persentase"] = "c"
            
            total = len(dataabsensi)
            persen_hadir = (hadir / total * 100) if total > 0 else 0
            persen_terlambat = (terlambat / total * 100) if total > 0 else 0
            
            statistik.add_row(["✓ Hadir", f"{hadir} orang", f"{persen_hadir:.1f}%"])
            statistik.add_row(["⚠ Terlambat", f"{terlambat} orang", f"{persen_terlambat:.1f}%"])
            statistik.add_row(["Total Kehadiran", f"{total} orang", "100.0%"])
            
            print(statistik)
            cetak_garis("-", 80)
            
        except FileNotFoundError:
            print("\n")
            print("┌" + "─" * 78 + "┐")
            print("│" + "FILE DATA ABSENSI TIDAK DITEMUKAN!".center(78) + "│")
            print("└" + "─" * 78 + "┘")
        except Exception as e:
            print(f"\n⚠️  Error: {e}")
        
        cetak_garis("=", 80)
        input("\nTekan Enter untuk kembali")
        menu_laporan(username)
        
    except KeyboardInterrupt:
        print("\n\nKembali ke menu...")
        menu_laporan(username)
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_laporan(username)


def laporan_produk(username):
    """Fungsi untuk menampilkan laporan rekapitulasi produk"""
    try:
        os.system('cls')
        print("\n")
        cetak_header("LAPORAN REKAPITULASI PRODUK")
        
        try:
            dataproduk = pd.read_csv('dataproduk.csv')
            
            if dataproduk.empty:
                print("\n")
                print("┌" + "─" * 78 + "┐")
                print("│" + "BELUM ADA DATA PRODUK".center(78) + "│")
                print("└" + "─" * 78 + "┘")
                input("\nTekan Enter untuk kembali")
                menu_laporan(username)
                return
            
            # Buat tabel dengan PrettyTable
            tabel = PrettyTable()
            tabel.field_names = ["No", "Nama Produk", "Jenis", "Harga (Rp)", "Stok", "Expired Date", "Status"]
            
            # Set alignment
            tabel.align["No"] = "c"
            tabel.align["Nama Produk"] = "l"
            tabel.align["Jenis"] = "l"
            tabel.align["Harga (Rp)"] = "r"
            tabel.align["Stok"] = "c"
            tabel.align["Expired Date"] = "c"
            tabel.align["Status"] = "c"
            
            # Tambahkan data ke tabel
            total_stok = 0
            total_nilai = 0
            produk_expired = 0
            stok_habis = 0
            strTgl = str(datetime.now().date())
            
            for idx, row in dataproduk.iterrows():
                harga = int(row['harga'])
                stok = int(row['stok'])
                expired_date = row['expireddate']
                
                # Tentukan status
                if expired_date < strTgl:
                    status = "⚠ Expired"
                    produk_expired += 1
                elif stok == 0:
                    status = "✗ Habis"
                    stok_habis += 1
                elif stok < 10:
                    status = "⚡ Menipis"
                else:
                    status = "✓ Normal"
                
                tabel.add_row([
                    idx + 1,
                    row['nama'],
                    row['jenisbarang'],
                    f"{harga:,}",
                    stok,
                    expired_date,
                    status
                ])
                
                total_stok += stok
                total_nilai += (harga * stok)
            
            print("\n")
            print(tabel)
            
            # Statistik Produk
            print("\n")
            cetak_garis("-", 80)
            statistik = PrettyTable()
            statistik.field_names = ["Statistik Produk", "Nilai"]
            statistik.align["Statistik Produk"] = "l"
            statistik.align["Nilai"] = "r"
            
            statistik.add_row(["Total Jenis Produk", f"{len(dataproduk)} jenis"])
            statistik.add_row(["Total Stok Tersedia", f"{total_stok} unit"])
            statistik.add_row(["Nilai Total Inventori", f"Rp {total_nilai:,}"])
            statistik.add_row(["─" * 35, "─" * 35])
            statistik.add_row(["⚠ Produk Expired", f"{produk_expired} produk"])
            statistik.add_row(["✗ Stok Habis", f"{stok_habis} produk"])
            statistik.add_row(["⚡ Stok Menipis (< 10)", f"{len(dataproduk[(dataproduk['stok'] < 10) & (dataproduk['stok'] > 0)])} produk"])
            
            print(statistik)
            cetak_garis("-", 80)

            if produk_expired > 0 or stok_habis > 0:
                print("\n⚠️  PERHATIAN:")
                if produk_expired > 0:
                    print(f"   • Ada {produk_expired} produk yang sudah expired!")
                if stok_habis > 0:
                    print(f"   • Ada {stok_habis} produk yang stoknya habis!")
            
        except FileNotFoundError:
            print("\n")
            print("┌" + "─" * 78 + "┐")
            print("│" + "FILE DATA PRODUK TIDAK DITEMUKAN!".center(78) + "│")
            print("└" + "─" * 78 + "┘")
        except Exception as e:
            print(f"\n⚠️  Error: {e}")
        
        cetak_garis("=", 80)
        input("\nTekan Enter untuk kembali")
        menu_laporan(username)
        
    except KeyboardInterrupt:
        print("\n\nKembali ke menu...")
        menu_laporan(username)
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_laporan(username)


def laporan_lengkap(username):
    """Fungsi untuk menampilkan laporan lengkap (semua laporan)"""
    try:
        os.system('cls')
        print("\n")
        cetak_garis("█", 80)
        print("LAPORAN REKAPITULASI LENGKAP TOKOTANI".center(80))
        print(f"Tanggal: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}".center(80))
        print(f"Owner: {username}".center(80))
        cetak_garis("█", 80)
        
        # ========== LAPORAN PRODUK ==========
        print("\n")
        cetak_garis("═", 80)
        print("│ 1. LAPORAN INVENTORI PRODUK │".center(80))
        cetak_garis("═", 80)
        
        try:
            dataproduk = pd.read_csv('dataproduk.csv')
            if not dataproduk.empty:
                tabel_produk = PrettyTable()
                tabel_produk.field_names = ["No", "Produk", "Jenis", "Harga", "Stok", "Expired", "Status"]
                tabel_produk.align["No"] = "c"
                tabel_produk.align["Produk"] = "l"
                tabel_produk.align["Jenis"] = "l"
                tabel_produk.align["Harga"] = "r"
                tabel_produk.align["Stok"] = "c"
                tabel_produk.align["Expired"] = "c"
                tabel_produk.align["Status"] = "c"
                
                total_stok_produk = 0
                total_nilai_produk = 0
                strTgl = str(datetime.now().date())
                
                for idx, row in dataproduk.iterrows():
                    harga = int(row['harga'])
                    stok = int(row['stok'])
                    
                    if row['expireddate'] < strTgl:
                        status = "Expired"
                    elif stok == 0:
                        status = "Habis"
                    else:
                        status = "Normal"
                    
                    tabel_produk.add_row([
                        idx + 1,
                        row['nama'][:20],
                        row['jenisbarang'][:15],
                        f"{harga:,}",
                        stok,
                        row['expireddate'],
                        status
                    ])
                    
                    total_stok_produk += stok
                    total_nilai_produk += (harga * stok)
                
                print(tabel_produk)
                print(f"\n📊 Ringkasan: {len(dataproduk)} jenis produk | Total Stok: {total_stok_produk} | Nilai: Rp {total_nilai_produk:,}")
            else:
                print("   [Belum ada data produk]")
        except FileNotFoundError:
            print("   [File produk tidak ditemukan]")
        except Exception as e:
            print(f"   [Error: {e}]")
        
        # ========== LAPORAN PEMBELIAN ==========
        print("\n")
        cetak_garis("═", 80)
        print("│ 2. LAPORAN TRANSAKSI PEMBELIAN │".center(80))
        cetak_garis("═", 80)
        
        try:
            datapembelian = pd.read_csv('datapembelian.csv')
            if not datapembelian.empty:
                tabel_pembelian = PrettyTable()
                tabel_pembelian.field_names = ["No", "Produk", "Jenis", "Harga", "Qty", "Total"]
                tabel_pembelian.align["No"] = "c"
                tabel_pembelian.align["Produk"] = "l"
                tabel_pembelian.align["Jenis"] = "l"
                tabel_pembelian.align["Harga"] = "r"
                tabel_pembelian.align["Qty"] = "c"
                tabel_pembelian.align["Total"] = "r"
                
                total_pembelian_lengkap = 0
                total_qty = 0
                
                for idx, row in datapembelian.iterrows():
                    harga = int(row['harga'])
                    jumlah = int(row['jumlah'])
                    total = int(row['total'])
                    
                    tabel_pembelian.add_row([
                        idx + 1,
                        row['nama'][:20],
                        row['jenisbarang'][:15],
                        f"{harga:,}",
                        jumlah,
                        f"{total:,}"
                    ])
                    
                    total_pembelian_lengkap += total
                    total_qty += jumlah
                
                print(tabel_pembelian)
                print(f"\n💰 Total Pendapatan: Rp {total_pembelian_lengkap:,} | {len(datapembelian)} transaksi | {total_qty} item terjual")
            else:
                print("   [Belum ada data pembelian]")
        except FileNotFoundError:
            print("   [File pembelian tidak ditemukan]")
        except Exception as e:
            print(f"   [Error: {e}]")
        
        # ========== LAPORAN ABSENSI ==========
        print("\n")
        cetak_garis("═", 80)
        print("│ 3. LAPORAN KEHADIRAN KARYAWAN │".center(80))
        cetak_garis("═", 80)
        
        try:
            dataabsensi = pd.read_csv('data_absensi.csv')
            if not dataabsensi.empty:
                tabel_absensi = PrettyTable()
                tabel_absensi.field_names = ["No", "Karyawan", "Shift", "Tanggal", "Waktu", "Status"]
                tabel_absensi.align["No"] = "c"
                tabel_absensi.align["Karyawan"] = "l"
                tabel_absensi.align["Shift"] = "c"
                tabel_absensi.align["Tanggal"] = "c"
                tabel_absensi.align["Waktu"] = "c"
                tabel_absensi.align["Status"] = "c"
                
                hadir_total = 0
                terlambat_total = 0
                
                for idx, row in dataabsensi.iterrows():
                    status = row['absen']
                    if status == 'Hadir':
                        hadir_total += 1
                        status_display = "✓"
                    else:
                        terlambat_total += 1
                        status_display = "⚠"
                    
                    tabel_absensi.add_row([
                        idx + 1,
                        row['namakaryawan'][:20],
                        row['shift'].upper(),
                        row['tanggal'],
                        row['waktu'],
                        status_display
                    ])
                
                print(tabel_absensi)
                total_kehadiran = len(dataabsensi)
                persen_hadir = (hadir_total / total_kehadiran * 100) if total_kehadiran > 0 else 0
                print(f"\n👥 Total Kehadiran: {total_kehadiran} | Hadir: {hadir_total} ({persen_hadir:.1f}%) | Terlambat: {terlambat_total}")
            else:
                print("   [Belum ada data absensi]")
        except FileNotFoundError:
            print("   [File absensi tidak ditemukan]")
        except Exception as e:
            print(f"   [Error: {e}]")

        print("\n")
        cetak_garis("█", 80)
        print("AKHIR LAPORAN - TOKOTANI".center(80))
        print(f"Dicetak oleh: {username} | {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}".center(80))
        cetak_garis("█", 80)
        
        input("\n\nTekan Enter untuk kembali")
        menu_laporan(username)
        
    except KeyboardInterrupt:
        print("\n\nKembali ke menu...")
        menu_laporan(username)
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_laporan(username)


def menu_laporan(username):
    """Menu utama untuk laporan rekapitulasi"""
    try:
        os.system('cls')
        print("\n")
        cetak_garis("═", 80)
        print("╔" + "═" * 78 + "╗")
        print("║" + "MENU LAPORAN REKAPITULASI".center(78) + "║")
        print("║" + f"Owner: {username}".center(78) + "║")
        print("╚" + "═" * 78 + "╝")
        cetak_garis("═", 80)
        print("  1. 📊 Laporan Pembelian (Transaksi)")
        print("  2. 👥 Laporan Absensi (Kehadiran)")
        print("  3. 📦 Laporan Produk (Inventori)")
        print("  4. 📋 Laporan Lengkap (Semua Data)")
        print("  5. ← Kembali ke Menu Utama")
        cetak_garis("═", 80)
        
        pilihan = input("\n  Pilih Menu [1/2/3/4/5]: ").strip()
        
        if pilihan == "1":
            laporan_pembelian(username)
        elif pilihan == "2":
            laporan_absensi(username)
        elif pilihan == "3":
            laporan_produk(username)
        elif pilihan == "4":
            laporan_lengkap(username)
        elif pilihan == "5":
            menu_owner(username)
        else:
            print("\n  ⚠️  Pilihan tidak valid!")
            input("  Tekan Enter untuk kembali")
            menu_laporan(username)
            
    except KeyboardInterrupt:
        print("\n\nKembali ke menu utama...")
        menu_owner(username)
    except Exception as e:
        print(f"\n  ⚠️  Terjadi kesalahan: {e}")
        input("  Tekan Enter untuk kembali")
        menu_laporan(username)

# Menu registrasi dan login
def login():
    try:
        os.system('cls')
        print("========================================")
        print("Silahkan Login")
        print("========================================")
        username = input(" Masukkan username = ").strip()
        password = input(" Masukkan password = ").strip()
        
        if not username or not password:
            print("Username dan password tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            return None, None
        
        kondisi = False
        data = []
        
        try:
            with open('data_user.csv', 'r', encoding='utf-8') as file:
                data_user = csv.reader(file, delimiter=',')
                next(data_user, None)  
                for row in data_user:
                    if len(row) >= 3:  
                        data.append({'username': row[0], 'password': row[1], 'role': row[2]})
                    elif len(row) >= 2:  
                        data.append({'username': row[0], 'password': row[1], 'role': 'kasir'})
        except FileNotFoundError:
            print("File user tidak ditemukan! Silakan register terlebih dahulu.")
            input("Tekan Enter untuk kembali")
            return None, None
        except Exception as e:
            print(f"Error membaca file: {e}")
            input("Tekan Enter untuk kembali")
            return None, None
        
        user_role = None
        for row in data:
            if row['username'] == username and row['password'] == password:
                kondisi = True
                user_role = row.get('role', 'kasir')
                break
        
        if not kondisi:
            os.system('cls')
            print("========================================")
            print("Username atau password salah")
            print("========================================")
            loading("Kembali ke menu login")
            input("Tekan Enter untuk kembali")
            return None, None
        else:
            os.system('cls')
            print("========================================")
            print("Login Berhasil")
            print(f"Role: {user_role.upper()}")
            print(f"Username: {username}")
            print("========================================")
            loading("Masuk ke menu utama")
            input("Tekan Enter...")
            return username, user_role
            
    except KeyboardInterrupt:
        print("\n\nLogin dibatalkan!")
        input("Tekan Enter untuk kembali")
        return None, None
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        return None, None

def menu_regislogin():
    try:
        os.system('cls')
        print("\n")
        print("╔══════════════════════════════════════════════════════════════════════╗")
        print("║                                                                      ║")
        print("║ ████████╗ ██████╗ ██╗  ██╗ ██████╗ ████████╗ █████╗ ███╗   ██╗██╗    ║")
        print("║ ╚══██╔══╝██╔═══██╗██║ ██╔╝██╔═══██╗╚══██╔══╝██╔══██╗████╗  ██║██║    ║")
        print("║    ██║   ██║   ██║█████╔╝ ██║   ██║   ██║   ███████║██╔██╗ ██║██║    ║")
        print("║    ██║   ██║   ██║██╔═██╗ ██║   ██║   ██║   ██╔══██║██║╚██╗██║██║    ║")
        print("║    ██║   ╚██████╔╝██║  ██╗╚██████╔╝   ██║   ██║  ██║██║ ╚████║██║    ║")
        print("║    ╚═╝    ╚═════╝ ╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝    ║")
        print("║                                                                      ║")
        print("╚══════════════════════════════════════════════════════════════════════╝")
        print("========================================")
        print("1. Login")
        print("2. Keluar")
        print("========================================")
        pilihan = input("Pilih menu [1/2]: ").strip()
        
        if pilihan == "1":
        
            if not (Path('dataproduk.csv').is_file()):
                with open('dataproduk.csv', 'w', newline='') as filecsv:
                    header = csv.DictWriter(filecsv, fieldnames=[
                        'nama', 'jenisbarang', 'harga', 'stok', 'expireddate'
                    ], delimiter=',')
                    header.writeheader()

            if not (Path('data_absensi.csv').is_file()):
                with open('data_absensi.csv', 'w', newline='') as filecsv:
                    header = csv.DictWriter(filecsv, fieldnames=[
                        'namakaryawan', 'shift', 'tanggal', 'waktu', 'absen'
                    ], delimiter=',')
                    header.writeheader()

            username, role = login()
            
            if username and role:
                if role == "kasir":
                    menu_kasir()
                elif role == "owner":
                    menu_owner(username)
                else:
                    print("Role tidak dikenal!")
                    input("Tekan Enter untuk kembali")
                    menu_regislogin()
            else:
                menu_regislogin()
                
            
        elif pilihan == "2":
            print("\nTerima kasih telah menggunakan TOKOTANI!")
            exit()
        else:
            print("Pilihan tidak valid!")
            input("Tekan Enter untuk kembali")
            menu_regislogin()
            
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan!")
        exit()
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        menu_regislogin()

def login():
    try:
        os.system('cls')
        print("========================================")
        print("Silahkan Login")
        print("========================================")
        username = input(" Masukkan username = ").strip()
        password = input(" Masukkan password = ").strip()
        
        if not username or not password:
            print("Username dan password tidak boleh kosong!")
            input("Tekan Enter untuk kembali")
            return None, None
        
        kondisi = False
        data = []
        
        try:
            with open('data_user.csv', 'r', encoding='utf-8') as file:
                data_user = csv.reader(file, delimiter=',')
                next(data_user, None)  
                for row in data_user:
                    if len(row) >= 3:  
                        data.append({'username': row[0], 'password': row[1], 'role': row[2]})
                    elif len(row) >= 2:
                        data.append({'username': row[0], 'password': row[1], 'role': 'kasir'})
        except FileNotFoundError:
            print("File user tidak ditemukan! Silakan register terlebih dahulu.")
            input("Tekan Enter untuk kembali")
            return None, None
        except Exception as e:
            print(f"Error membaca file: {e}")
            input("Tekan Enter untuk kembali")
            return None, None
        
        user_role = None
        for row in data:
            if row['username'] == username and row['password'] == password:
                kondisi = True
                user_role = row.get('role', 'kasir')
                break
        
        if not kondisi:
            os.system('cls')
            print("========================================")
            print("Username atau password salah")
            print("========================================")
            loading("Kembali ke menu login")
            input("Tekan Enter untuk kembali")
            return None, None
        else:
            os.system('cls')
            print("========================================")
            print("Login Berhasil")
            print(f"Role: {user_role.upper()}")
            print(f"Username: {username}")
            print("========================================")
            loading("Masuk ke menu utama")
            input("Tekan Enter...")
            return username, user_role
            
    except KeyboardInterrupt:
        print("\n\nLogin dibatalkan!")
        input("Tekan Enter untuk kembali")
        return None, None
    except Exception as e:
        print(f"\nTerjadi kesalahan: {e}")
        input("Tekan Enter untuk kembali")
        return None, None


if __name__ == "__main__":
    menu_regislogin()