import asyncio
import json
import socket


async def discover_esp_devices():
    """Асинхронный поиск устройств"""
    loop = asyncio.get_running_loop()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    sock.setblocking(False)

    print("🔍 Поиск устройств ESP32...\n")

    # Отправка broadcast (неблокирующая)
    await loop.sock_sendto(sock, b"WHO_IS_ESP", ('255.255.255.255', 50000))
    print("📡 Broadcast отправлен, ожидание ответов...\n")

    found_devices = []
    start_time = loop.time()

    while (loop.time() - start_time) < 5.0:
        try:
            # Ждем ответ с тайм-аутом через asyncio.wait_for
            data, addr = await asyncio.wait_for(
                loop.sock_recvfrom(sock, 1024),
                timeout=0.5
            )
            response = json.loads(data.decode('utf-8'))
            response['ip'] = addr[0]

            if addr[0] not in [d['ip'] for d in found_devices]:
                found_devices.append(response)
                print(f"✅ Найдено: {response['device_name']} ({response['hostname']}) -- MAC: {response["mac"]}")
                print(f"   IP: {addr[0]}, Статус: {response['status']}\n")

        except asyncio.TimeoutError:
            # Просто тайм-аут на один цикл ожидания, продолжаем
            continue
        except json.JSONDecodeError:
            continue

    sock.close()
    print(f"🏁 Найдено устройств: {len(found_devices)}")
    return found_devices


async def main():
    await discover_esp_devices()


if __name__ == "__main__":
    asyncio.run(main())