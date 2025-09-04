import requests
def get_request(url: str) -> (int, str):
    response = requests.get(url)
    data = response.json()






import requests

def get_countries_info(country_codes: list, info: list) -> (int, str):
    codes = ",".join(country_codes)
    fields = ",".join(info)
    url = f"https://restcountries.com/v3.1/alpha?codes={codes}&fields={fields}"
    response = requests.get(url)
    status_code = response.status_code
    data = response.json()

    return status_code, data

if __name__ == "__main__":
    codes = ["gr", "hk", "bl"]
    infos = ["name", "capital", "languages"]

code, content = get_countries_info(codes, infos)
print("Status code:", code)
print("Content:", content)




import requests

def handle_request_status(url: str) -> int | str:
    try:
        data = requests.post(url)
        data.raise_for_status()
        return data.status_code
    except Exception as e:
        return str(e)
print(handle_request_status("https://httpbin.org/status/200"))







import requests
def send_query_parameters(params: dict) -> dict:
    response = requests.get("https://httpbin.org/response-headers", params=params)
    return response.json()

def send_headers(headers: dict) -> str:
    response = requests.get("https://httpbin.org/headers", headers=headers)
    data = response.json()
    return data["headers"]

print(send_query_parameters({"name": "sadie", "age": "20"}))
print(send_headers({"User-Agent": "datapool_day2"}))
