import { useEffect, useRef, useState } from "react";
import { PageTitle, Card, Button, ErrorMessage, Empty } from "../components/common/UI.jsx";
import { discoverPillboxes } from "../services/discoveryService.js";

export default function PillboxDiscoveryPage() {
  const [devices, setDevices] = useState(null);
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);
  const request = useRef(null);
  useEffect(() => () => request.current?.abort(), []);
  async function search() {
    if (request.current) return;
    const controller = new AbortController();
    request.current = controller;
    setBusy(true); setError(null); setDevices(null);
    try {
      const result = await discoverPillboxes(controller.signal);
      if (!controller.signal.aborted) setDevices(result);
    } catch (err) {
      if (!controller.signal.aborted) setError(err);
    } finally {
      if (request.current === controller) {
        request.current = null;
        if (!controller.signal.aborted) setBusy(false);
      }
    }
  }
  function cancel() {
    request.current?.abort(); request.current = null; setBusy(false);
  }
  return <>
    <PageTitle back="/pillboxes" title="Поиск таблетниц в локальной сети" description="Включите таблетницу и подключите её к одной сети с компьютером, на котором работает сервер приложения." />
    <Card>
      <p>Поиск выполняется в сети сервера, а не браузера. Обычно он занимает около пяти секунд. Найденное устройство ещё не означает регистрацию или передачу пациенту.</p>
      <div className="form-actions">
        <Button onClick={search} loading={busy}>{devices === null ? "Найти таблетницы" : "Повторить поиск"}</Button>
        {busy && <Button className="secondary" onClick={cancel}>Отменить ожидание</Button>}
      </div>
      {busy && <p role="status">Ищем устройства ESP32…</p>}
      <ErrorMessage error={error} />
    </Card>
    {devices && <p role="status">Найдено устройств: {devices.length}</p>}
    {devices?.length === 0 && <Empty title="Таблетницы не найдены"><p>Проверьте питание и подключение устройств к сети сервера.</p></Empty>}
    <div className="device-list">{devices?.map((device) => <Card key={device.ip}>
      <h2>{device.device_name || device.hostname || "Таблетница ESP32"}</h2>
      <dl className="definition-list">
        <dt>IP-адрес</dt><dd>{device.ip}</dd>
        <dt>Имя в сети</dt><dd>{device.hostname || "Не передано"}</dd>
        <dt>MAC-адрес</dt><dd>{device.mac || "Не передан"}</dd>
        <dt>Статус устройства</dt><dd>{device.status || "Не передан"}</dd>
      </dl>
    </Card>)}</div>
  </>;
}
