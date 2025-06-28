import requests
import threading
import time
from datetime import datetime

BASE_API_URL = "http://127.0.0.1:5000/get_user_profile"
USER_IDS_TO_FETCH = ["1121", "1123", "9999", "1124", "1122"]
NUM_REQUESTS = len(USER_IDS_TO_FETCH)
CLIENT_LOG_FILE = "user_profile_fetch_log.txt"

client_log_lock = threading.Lock()

with open(CLIENT_LOG_FILE, "w", encoding="utf-8") as f:
    f.write(f"--- User Profile Fetch Log Started: {datetime.now()} ---\n")

# ==============================================================================  
# SOAL 1: Implementasi Logging Thread-Safe  
# ==============================================================================  
def log_client_activity_safe(thread_name, message):
# ===== TULIS KODE ANDA UNTUK SOAL 1 DI SINI =====
    """Mencatat log aktivitas dengan aman dari beberapa thread secara bersamaan."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
    log_message = f"[{timestamp}] [{thread_name}] {message}\n"
    with client_log_lock:
        with open(CLIENT_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_message)
        print(log_message.strip())  # Opsional: cetak ke konsol juga
# =================================================

# ==============================================================================  
# SOAL 2: Implementasi Fungsi Permintaan API  
# ==============================================================================  
def request_user_profile_from_api(user_id, current_thread_name):
    """Mengirim permintaan GET ke API untuk mendapatkan profil pengguna."""
    target_url = f"{BASE_API_URL}?user_id={user_id}"
    log_client_activity_safe(current_thread_name, f"Mengirim permintaan ke API: {target_url}")

    try:
        response = requests.get(target_url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            log_client_activity_safe(
                current_thread_name,
                f"Berhasil! Profil untuk @{data.get('username', 'N/A')} ditemukan ({data.get('followers', 0)} followers)."
            )
        elif response.status_code == 404:
            data = response.json()
            log_client_activity_safe(
                current_thread_name,
                f"Error: User ID {user_id} tidak ditemukan. Pesan: {data.get('message', 'Not found')}"
            )
        else:
            log_client_activity_safe(
                current_thread_name,
                f"Menerima status error dari API: {response.status_code} - {response.text[:100]}"
            )

    except requests.exceptions.Timeout:
        log_client_activity_safe(current_thread_name, f"Permintaan timeout untuk User ID {user_id}.")
    except requests.exceptions.RequestException as e:
        log_client_activity_safe(current_thread_name, f"Permintaan gagal: {str(e)}")
    except Exception as e:
        log_client_activity_safe(current_thread_name, f"Kesalahan tak terduga: {str(e)}")
    
    log_client_activity_safe(current_thread_name, f"Permintaan untuk User ID {user_id} selesai.")

# ===== TULIS KODE ANDA UNTUK SOAL 2 DI SINI =====
def worker_thread_task(user_id, task_id):
    """Fungsi yang dijalankan oleh setiap worker thread."""
    thread_name = f"Worker-{task_id}"
    log_client_activity_safe(thread_name, f"Memulai pengambilan data untuk User ID: {user_id}")
    request_user_profile_from_api(user_id, thread_name)
    log_client_activity_safe(thread_name, f"Selesai pengambilan data untuk User ID: {user_id}")

if __name__ == "__main__":
    log_client_activity_safe("MainClient", f"Memulai {NUM_REQUESTS} pengambilan profil pengguna secara concurrent.")
    
    threads = []
    start_time = time.time()

    for i, user_id in enumerate(USER_IDS_TO_FETCH):
        thread = threading.Thread(target=worker_thread_task, args=(user_id, i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()
    total_time = end_time - start_time

    log_client_activity_safe("MainClient", f"Semua pengambilan profil selesai dalam {total_time:.2f} detik.")
    print(f"\nLog aktivitas klien disimpan di: {CLIENT_LOG_FILE}")
    print(f"Total waktu eksekusi: {total_time:.2f} detik.")
    # =================================================
