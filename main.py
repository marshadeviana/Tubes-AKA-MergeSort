import csv
import os
import time


def read_csv(filename):
  data = []
  with open(filename, mode="r", encoding="utf-8-sig", errors="replace") as file:
    reader = csv.DictReader(file)
    for row in reader:
      try:
        invoice = row["InvoiceNo"].strip()
        quantity = float(row["Quantity"].strip())
        price = float(row["UnitPrice"].strip())
        total = quantity * price
        data.append((invoice, total))
      except (KeyError, ValueError, TypeError):
        continue
  return data


def merge(data, left, mid, right):
  temp = []
  i = left
  j = mid + 1

  while i <= mid and j <= right:
    if data[i][1] <= data[j][1]:
      temp.append(data[i])
      i += 1
    else:
      temp.append(data[j])
      j += 1

  while i <= mid:
    temp.append(data[i])
    i += 1

  while j <= right:
    temp.append(data[j])
    j += 1

  data[left : right + 1] = temp


def merge_sort_iterative(data):
  n = len(data)
  width = 1
  while width < n:
    for left in range(0, n, 2 * width):
      mid = left + width - 1
      right = min(left + 2 * width - 1, n - 1)
      if mid < n:
        merge(data, left, mid, right)
    width *= 2


def merge_sort_recursive(data, left, right):
  if left >= right:
    return
  mid = (left + right) // 2
  merge_sort_recursive(data, left, mid)
  merge_sort_recursive(data, mid + 1, right)
  merge(data, left, mid, right)


def measure_time(data, algorithm):
  copy_data = data.copy()
  start = time.perf_counter()

  if algorithm == "iteratif":
    merge_sort_iterative(copy_data)
  else:
    merge_sort_recursive(copy_data, 0, len(copy_data) - 1)

  elapsed_ms = (time.perf_counter() - start) * 1000
  return elapsed_ms, copy_data


def is_sorted(data):
  for i in range(1, len(data)):
    if data[i - 1][1] > data[i][1]:
      return False
  return True


def display_data(data, limit=10):
  print("\nHASIL PENGURUTAN")
  print("-" * 45)
  print(f"{'InvoiceNo':<20} {'Total Transaksi':<15}")
  print("-" * 45)
  for invoice, total in data[:limit]:
    print(f"{invoice:<20} {total:<15.2f}")
  if len(data) > limit:
    print(f"... dan {len(data) - limit} data lainnya")


def display_graph(iter_ms, rec_ms):
  print("\nGRAFIK PERBANDINGAN RUNNING TIME")
  print("(Semakin panjang batang, semakin lama waktu eksekusi)")
  max_time = max(iter_ms, rec_ms, 0.0001)

  for name, val in [("Iteratif", iter_ms), ("Rekursif", rec_ms)]:
    length = int((val / max_time) * 40)
    if length < 1 and val > 0:
      length = 1
    print(f"{name:<10} | {'=' * length:<40} {val:.4f} ms")


def display_comparison(iter_ms, rec_ms, n):
  print("\nTABEL PERBANDINGAN RUNNING TIME")
  print("-" * 48)
  print(f"{'Algoritma':<22} {'Running Time':<20}")
  print("-" * 48)
  print(f"{'Merge Sort Iteratif':<22} {iter_ms:.4f} ms")
  print(f"{'Merge Sort Rekursif':<22} {rec_ms:.4f} ms")
  print("-" * 48)
  print(f"Jumlah data: {n}")
  display_graph(iter_ms, rec_ms)


def read_number(prompt):
  while True:
    text = input(prompt).strip()
    if text.isdigit() and int(text) > 0:
      return int(text)
    print("Masukkan angka yang lebih besar dari 0.")


def main():
  print("=" * 46)
  print(" ANALISIS EFISIENSI ALGORITMA MERGE SORT")
  print(" DATASET ONLINE RETAIL (PYTHON)")
  print("=" * 46)

  filename = "Online Retail.csv"
  if not os.path.exists(filename):
    print(f"\nGagal: File '{filename}' tidak ditemukan di folder ini.")
    return

  data = read_csv(filename)
  print(f"\nDataset berhasil dibaca: {len(data)} baris transaksi")

  while True:
    print("\n============== MENU UTAMA ==============")
    print("1. Merge Sort Iteratif")
    print("2. Merge Sort Rekursif")
    print("3. Perbandingan Kedua Algoritma")
    print("0. Keluar")
    print("=========================================")

    choice = input("Pilih menu: ").strip()

    if choice == "0":
      print("Program selesai. Terima kasih!")
      break

    if choice not in ("1", "2", "3"):
      print("Pilihan tidak tersedia.")
      continue

    n = read_number("Masukkan ukuran data: ")
    if n > len(data):
      print(f"Dataset hanya memiliki {len(data)} baris. Menggunakan seluruh data.")
      n = len(data)

    selected_data = data[:n]

    if choice == "1":
      elapsed, result = measure_time(selected_data, "iteratif")
      print("\nAlgoritma: Merge Sort Iteratif")
      print(f"Running Time: {elapsed:.4f} ms")
      print(f"Hasil terurut: {is_sorted(result)}")
      display_data(result)

    elif choice == "2":
      elapsed, result = measure_time(selected_data, "rekursif")
      print("\nAlgoritma: Merge Sort Rekursif")
      print(f"Running Time: {elapsed:.4f} ms")
      print(f"Hasil terurut: {is_sorted(result)}")
      display_data(result)

    elif choice == "3":
      iter_ms, iter_res = measure_time(selected_data, "iteratif")
      rec_ms, rec_res = measure_time(selected_data, "rekursif")
      print("\nPENGUJIAN SELESAI")
      print(f"Iteratif berhasil: {is_sorted(iter_res)}")
      print(f"Rekursif berhasil: {is_sorted(rec_res)}")
      display_comparison(iter_ms, rec_ms, n)


if __name__ == "__main__":
  main()