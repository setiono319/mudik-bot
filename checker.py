import requests

def cek_status():
    url = "https://mudikgratis.jakarta.go.id/"  # pastikan url benar

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return "Website aktif"
        else:
            return f"Website error {response.status_code}"

    except requests.exceptions.RequestException as e:
        return f"Website tidak bisa diakses: {e}"