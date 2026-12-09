export function findBook(data, id) {
  return data.books.find((b) => b.id === id) ?? null;
}

export function listBooks(data) {
  return [...data.books].sort((a, b) => a.title.localeCompare(b.title, "en"));
}

export function addBook(data, { id, title, authors = [], copies = 1 }) {
  if (!id || !title) throw new Error("id and title are required");
  if (!Number.isInteger(copies) || copies < 1) throw new Error("copies must be an integer >= 1");
  if (findBook(data, id)) throw new Error(`duplicate book id: ${id}`);
  data.books.push({ id, title, authors: [...authors], copies });
  return data;
}
