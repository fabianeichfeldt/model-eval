export function findBook(data, id) {
  return data.books.find((b) => b.id === id) ?? null;
}

export function listBooks(data) {
  return [...data.books].sort((a, b) => a.title.localeCompare(b.title, "en"));
}

export function addBook(data, book) {
  if (!book.id || !book.title) throw new Error("id and title are required");
  if (findBook(data, book.id)) throw new Error(`duplicate book id: ${book.id}`);
  data.books.push({ id: book.id, title: book.title, author: book.author ?? "", loans: [] });
  return data;
}
