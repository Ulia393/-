from collections import Counter
from http.client import responses

def parse_logs(filename):
    ip_counter = Counter()
    status_counter = Counter()
    path_counter = Counter()

    total_requests = 0
    total_size = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:

            line = line.strip()

            if not line:
                continue

            try:

                parts = line/split('"')

                ip = parts[0].split()[0]

                request = parts[1].split()
                path = request[1]

                response = parts[2].split()
                status = response[0]
                size = int(response[1])


                ip_counter += 1
                status_counter[status] += 1
                path_counter[path] += 1

                total_size += size
                total_requests +=1


            except (IndexError, ValueError):
                continue

        return (
            ip_counter,
            status_counter,
            path_counter,
            total_size,
            total_requests
        )

def print_statistics(ip_counter, status_counter,
                    path_counter, total_size, total_requests):

    if total_requests == 0:
        print("Нет обработанных запросов.")
        return

    # Топ-5 IP-адресов
    print("\nТоп-5 IP-адресов:")

    for ip, count in ip_counter.most_common(5):
        percent = count / total_requests * 100
        print(f"{ip} — {count} запросов ({percent:.1f}%)")

    # Статус-коды
    print("\nСтатус-коды:")

    for status, count in status_counter.most_common():
        percent = count / total_requests * 100
        print(f"{status} — {count} запросов ({percent:.1f}%)")

    # Популярные пути
    print("\nСамые популярные пути:")

    for path, count in path_counter.most_common(3):
        print(f"{path} — {count} запросов")

    # Общий размер ответа
    print(f"\nОбщий размер ответа: {total_size} байт")

def main():
    filename = "logs.txt"

    try:
        results = parse_logs(filename)
        print_statistics(*results)

    except FileNotFoundError:
        print(f"Файл {filename} не найден.")

if __name__ == "__main__":
    main()

