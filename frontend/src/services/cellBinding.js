export function cellBinding(boxId, cellNumber, itemId, loadedAt, comment = "") {
  const positiveId = (value) => Number.isSafeInteger(Number(value)) && Number(value) > 0;
  if (!positiveId(boxId)) throw new Error("Выберите таблетницу.");
  if (!positiveId(cellNumber) || Number(cellNumber) > 9) throw new Error("Выберите ячейку от 1 до 9.");
  if (!positiveId(itemId)) throw new Error("Выберите препарат из назначения пациента.");
  const date = new Date(loadedAt);
  if (!Number.isFinite(date.getTime()) || date.getTime() > Date.now() + 60000)
    throw new Error("Укажите корректное время заполнения, не в будущем.");
  if (typeof comment !== "string" || comment.length > 1000) throw new Error("Комментарий должен содержать не более 1000 символов.");
  return { boxId: Number(boxId), cellNumber: Number(cellNumber), prescription_item_id: Number(itemId), loaded_at: loadedAt, comment: comment.trim() };
}
