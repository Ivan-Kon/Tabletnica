import test from "node:test";
import assert from "node:assert/strict";
import { discoveryDevices, discoverPillboxes } from "../src/services/discoveryService.js";
import { cellBinding } from "../src/services/cellBinding.js";
import { createStore } from "../src/mocks/store.js";
import { configureCell } from "../src/services/pillboxesService.js";

test("discovery distinguishes a missing backend return from no devices and strips extra data", () => {
  assert.throws(() => discoveryDevices(null), /не вернул список/);
  assert.deepEqual(discoveryDevices([]), []);
  const result = discoveryDevices([{ ip: "192.168.1.5", device_name: "ESP", token: "secret" }, { ip: "192.168.1.5", device_name: "ESP" }]);
  assert.equal(result.length, 1);
  assert.equal(result[0].device_name, "ESP");
  assert.equal(result[0].token, undefined);
  assert.throws(() => discoveryDevices([{}]), /IP/);
});
test("discovery uses actual backend endpoint and propagates auth failures", async (t) => {
  t.mock.method(globalThis, "fetch", async (url, options) => {
    assert.equal(new URL(url).pathname, "/api");
    assert.equal(options.credentials, "include");
    return Response.json({ detail: "Authentication required" }, { status: 401 });
  });
  await assert.rejects(discoverPillboxes(), (error) => error.status === 401);
});
test("binding validates IDs, cell bounds and time before sending numeric fields", () => {
  const now = new Date().toISOString();
  assert.deepEqual(cellBinding("4", "9", "2", now, " note "), { boxId: 4, cellNumber: 9, prescription_item_id: 2, loaded_at: now, comment: "note" });
  for (const cell of [0, 10, 1.5, "bad"]) assert.throws(() => cellBinding(4, cell, 2, now));
  assert.throws(() => cellBinding(4, 1, "", now));
  assert.throws(() => cellBinding(4, 1, 2, "bad"));
});
test("medication binds only to selected cell and foreign patient is rejected atomically", () => {
  const db = createStore();
  db.prescriptionItems.forEach((item) => { item.end_date = null; });
  const before = structuredClone(db.configurations);
  const result = configureCell(db, 4, 9, 2, new Date().toISOString(), "note", 1);
  assert.equal(result.cell_number, 9);
  assert.equal(result.prescription_item_id, 2);
  assert.deepEqual(db.configurations.filter((c) => c.cell_number !== 9), before.filter((c) => c.cell_number !== 9));
  const other = db.prescriptionItems.find((item) => item.prescription_id !== db.prescriptionItems.find((i) => i.id === 2).prescription_id);
  const snapshot = structuredClone(db);
  assert.throws(() => configureCell(db, 4, 8, other.id, new Date().toISOString(), "", 1));
  assert.deepEqual(db, snapshot);
});
