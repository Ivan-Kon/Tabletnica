import { api } from "./api.js";

export function discoveryDevices(value) {
  if (!Array.isArray(value)) throw new Error("Сервер завершил поиск, но не вернул список устройств. Результат поиска недоступен.");
  const unique = new Map();
  for (const device of value) {
    if (!device || typeof device.ip !== "string" || !device.ip.trim())
      throw new Error("Сервер вернул устройство без IP-адреса. Повторите поиск.");
    const text = (key) => typeof device[key] === "string" ? device[key] : "";
    unique.set(device.ip, { ip: device.ip, device_name: text("device_name"), hostname: text("hostname"), mac: text("mac"), status: text("status") });
  }
  return [...unique.values()];
}

export async function discoverPillboxes(signal) {
  const controller = new AbortController();
  const cancel = () => controller.abort();
  signal?.addEventListener("abort", cancel, { once: true });
  if (signal?.aborted) controller.abort();
  const timer = setTimeout(cancel, 15000);
  try {
    return discoveryDevices(await api("/api", { signal: controller.signal }));
  } catch (error) {
    if (error.name === "AbortError" && !signal?.aborted)
      throw new Error("Сервер не завершил поиск за 15 секунд. Проверьте соединение и повторите поиск.");
    throw error;
  } finally {
    clearTimeout(timer);
    signal?.removeEventListener("abort", cancel);
  }
}
