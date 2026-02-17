'use client';

import { useEffect, useState } from 'react';
import { api } from '@/lib/api';

interface Book {
  id: number;
  title: string;
  author: string;
  isbn: string;
  published_year?: number;
  genre?: string;
  total_copies: number;
  available_copies: number;
}

export default function BooksPage() {
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [form, setForm] = useState({
    title: '', author: '', isbn: '', published_year: '', genre: '', total_copies: '1',
  });

  const loadBooks = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await api.listBooks();
      setBooks(data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadBooks();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    try {
      await api.createBook({
        ...form,
        published_year: form.published_year ? parseInt(form.published_year) : null,
        total_copies: parseInt(form.total_copies),
      });
      setForm({ title: '', author: '', isbn: '', published_year: '', genre: '', total_copies: '1' });
      setShowForm(false);
      await loadBooks();
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Books</h1>
        <button onClick={() => setShowForm(!showForm)} className="btn">{showForm ? 'Cancel' : 'Add Book'}</button>
      </div>

      {error && <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">{error}</div>}

      {showForm && (
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Add New Book</h2>
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium mb-1">Title *</label>
                <input type="text" required className="input w-full" value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Author *</label>
                <input type="text" required className="input w-full" value={form.author} onChange={(e) => setForm({ ...form, author: e.target.value })} />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">ISBN *</label>
                <input type="text" required className="input w-full" value={form.isbn} onChange={(e) => setForm({ ...form, isbn: e.target.value })} />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Published Year</label>
                <input type="number" className="input w-full" value={form.published_year} onChange={(e) => setForm({ ...form, published_year: e.target.value })} />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Genre</label>
                <input type="text" className="input w-full" value={form.genre} onChange={(e) => setForm({ ...form, genre: e.target.value })} />
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Total Copies *</label>
                <input type="number" required min="1" className="input w-full" value={form.total_copies} onChange={(e) => setForm({ ...form, total_copies: e.target.value })} />
              </div>
            </div>
            <button type="submit" className="btn">Add Book</button>
          </form>
        </div>
      )}

      {loading ? (
        <div className="text-center py-8">Loading...</div>
      ) : (
        <div className="card">
          <table>
            <thead>
              <tr>
                <th>ID</th><th>Title</th><th>Author</th><th>ISBN</th><th>Genre</th><th>Available/Total</th>
              </tr>
            </thead>
            <tbody>
              {books.map((book) => (
                <tr key={book.id}>
                  <td>{book.id}</td>
                  <td>{book.title}</td>
                  <td>{book.author}</td>
                  <td className="font-mono text-sm">{book.isbn}</td>
                  <td>{book.genre || '-'}</td>
                  <td>
                    <span className={book.available_copies > 0 ? 'text-green-600' : 'text-red-600'}>
                      {book.available_copies}
                    </span>
                    {' / '}{book.total_copies}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {books.length === 0 && <p className="text-center py-4 text-gray-500">No books found</p>}
        </div>
      )}
    </div>
  );
}
