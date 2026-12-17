# UTS Pemrograman Dasar - PI 1A
# Nama: Baiq Dewi Anggraeni
# NIM: 260305008
# Toko: Toko Ceria Informatika

print("==============================================")
print("       TOKO CERIA INFORMATIKA - KASIR")
print("Nama : Baiq Dewi Anggraeni")
print("NIM  : 260305008")
print("==============================================")

nama_pembeli = input("Nama pembeli                 : ")

nama_barang1 = "Buku Tulis"
harga1 = float(input("Harga Buku Tulis (Rp)        : "))
qty1 = int(input("Jumlah Buku Tulis            : "))

nama_barang2 = "Pulpen Gel"
harga2 = float(input("Harga Pulpen Gel (Rp)        : "))
qty2 = int(input("Jumlah Pulpen Gel            : "))

status_member = input("Status member (ya/tidak)     : ").strip().lower()
uang_bayar = float(input("Uang tunai (Rp)              : "))

subtotal = (harga1 * qty1) + (harga2 * qty2)
ppn = subtotal * 0.11
total_bayar = subtotal + ppn

dapat_voucher = (total_bayar >= 100000) and (status_member == "ya")

kembalian = int(uang_bayar - total_bayar)

lembar_50000 = kembalian // 50000
sisa = kembalian % 50000

lembar_20000 = sisa // 20000
sisa = sisa % 20000

lembar_10000 = sisa // 10000
sisa = sisa % 10000

lembar_5000 = sisa // 5000
sisa = sisa % 5000

lembar_2000 = sisa // 2000
sisa = sisa % 2000

lembar_1000 = sisa // 1000
sisa = sisa % 1000

print("\n=============== STRUK PEMBELIAN ===============")
print(f"Nama toko       : Toko Ceria Informatika")
print(f"Nama pembeli    : {nama_pembeli}")
print("-----------------------------------------------")
print(f"{nama_barang1:15} : {qty1} x Rp{harga1:,.0f}")
print(f"{nama_barang2:15} : {qty2} x Rp{harga2:,.0f}")
print("-----------------------------------------------")
print(f"Subtotal        : Rp{subtotal:,.0f}")
print(f"PPN 11%         : Rp{ppn:,.0f}")
print(f"Total bayar     : Rp{total_bayar:,.0f}")
print(f"Uang tunai      : Rp{uang_bayar:,.0f}")
print(f"Kembalian       : Rp{kembalian:,.0f}")
print(f"Dapat voucher   : {dapat_voucher}")
print("-----------------------------------------------")
print("Rincian pecahan kembalian:")
print(f"Rp50.000        : {lembar_50000} lembar")
print(f"Rp20.000        : {lembar_20000} lembar")
print(f"Rp10.000        : {lembar_10000} lembar")
print(f"Rp5.000         : {lembar_5000} lembar")
print(f"Rp2.000         : {lembar_2000} lembar")
print(f"Rp1.000         : {lembar_1000} lembar")
print(f"Sisa di bawah Rp1.000: Rp{sisa:,.0f}")
print("===============================================")
print("Terima kasih sudah berbelanja!")