import socket      # Модуль для работы с сетью
import threading   # Модуль для работы с потоками

HOST = '0.0.0.0'   # Сервер принимает подключения на всех сетевых интерфейсах
PORT = 8080        # Порт, на котором работает сервер

clients = []       # Список подключённых клиентов


# Функция отправляет данные всем клиентам, кроме отправителя
def broadcast(data, exclude_socket=None):
    for client in clients:                # Перебираем всех клиентов
        if client != exclude_socket:      # Не отправляем тому, кто прислал сообщение
            try:
                client.sendall(data)      # Отправляем данные клиенту
            except:
                pass                      # Если ошибка — просто пропускаем


# Обработка подключения одного клиента
def handle_client(client_socket):
    while True:                                  # Бесконечный цикл получения данных
        try:
            data = client_socket.recv(4096)       # Получаем данные от клиента
            if not data:                          # Если данных нет — клиент отключился
                break
            broadcast(data, exclude_socket=client_socket)  # Отправляем другим клиентам
        except:
            break                                 # Ошибка — завершаем работу с клиентом

    if client_socket in clients:
        clients.remove(client_socket)             # Убираем клиента из списка
    client_socket.close()                         # Закрываем его соединение


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Создаём TCP-сокет
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Разрешаем быстро перезапускать сервер
    server_socket.bind((HOST, PORT))              # Привязываем сервер к адресу и порту
    server_socket.listen(5)                       # Начинаем слушать входящие подключения
    print(f"Сервер запущен на {HOST}:{PORT}")     # Печатаем информацию о запуске

    while True:                                   # Основной цикл сервера
        client_socket, addr = server_socket.accept()  # Принимаем клиента
        print(f"Клиент подключился: {addr}")          # Показываем его адрес
        clients.append(client_socket)                 # Добавляем в список клиентов

        t = threading.Thread(target=handle_client, args=(client_socket,))  # Создаём поток
        t.start()                                     # Запускаем поток


main()  # Запускаем сервер
