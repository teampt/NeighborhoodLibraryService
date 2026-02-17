'use client';

import { useEffect, useState } from 'react';
import { api } from '@/lib/api';

interface Loan {
  id: number;
  member_id: number;
  book_id: number;
  borrowed_at: string;
  due_at: string;
  returned_at?: string;
  status: string;
  fine_amount: number;
}

interface Member { id: number; name: string; email: string; }
interface Book { id: number; title: string; available_copies: number; }

export default function LoansPage() {
  const [loans, setLoans] = useState<Loan[]>([]);
  const [members, setMembers] = useState<Member[]>([]);
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showBorrowForm, setShowBorrowForm] = useState(false);
  const [borrowForm, setBorrowForm] = useState({ member_id: '', book_id: '' });

  const loadData = async () => {
    setLoading(true);
    setError('');
    try {
      const [loansData, membersData, booksData] = await Promise.all([
        api.listLoans(),
        api.listMembers(),
        api.listBooks(true),
      ]);
      setLoans(loansData);
      setMembers(membersData);
      setBooks(booksData);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const handleBorrow = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    try {
      await api.borrowBook({ member_id: parseInt(borrowForm.member_id), book_id: parseInt(borrowForm.book_id) });
      setBorrowForm({ member_id: '', book_id: '' });
      setShowBorrowForm(false);
      await loadData();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleReturn = async (loanId: number) => {
    if (!confirm('Return this book?')) return;
    setError('');
    try {
      await api.returnBook({ loan_id: loanId });
      await loadData();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const getMemberName = (id: number) => members.find((m) => m.id === id)?.name || `Member #${id}`;
  const getBookTitle = (id: number) => books.find((b) => b.id === id)?.title || `Book #${id}`;

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Loans</h1>
        <button onClick={() => setShowBorrowForm(!showBorrowForm)} className="btn">
          {showBorrowForm ? 'Cancel' : 'Borrow Book'}
        </button>
      </div>

      {error && <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">{error}</div>}

      {showBorrowForm && (
        <div className="card">
          <h2 className="text-xl font-semibold mb-4">Borrow a Book</h2>
          <form onSubmit={handleBorrow} className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1">Member *</label>
              <select required className="input w-full" value={borrowForm.member_id} onChange={(e) => setBorrowForm({ ...borrowForm, member_id: e.target.value })}>
                <option value="">Select a member</option>
                {members.map((member) => (
                  <option key={member.id} value={member.id}>{member.name} ({member.email})</option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium mb-1">Book *</label>
              <select required className="input w-full" value={borrowForm.book_id} onChange={(e) => setBorrowForm({ ...borrowForm, book_id: e.target.value })}>
                <option value="">Select a book</option>
                {books.filter((b) => b.available_copies > 0).map((book) => (
                  <option key={book.id} value={book.id}>{book.title} ({book.available_copies} available)</option>
                ))}
              </select>
            </div>
            <button type="submit" className="btn">Borrow Book</button>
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
                <th>ID</th><th>Member</th><th>Book</th><th>Borrowed</th><th>Due</th><th>Status</th><th>Fine</th><th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {loans.map((loan) => (
                <tr key={loan.id}>
                  <td>{loan.id}</td>
                  <td>{getMemberName(loan.member_id)}</td>
                  <td>{getBookTitle(loan.book_id)}</td>
                  <td>{new Date(loan.borrowed_at).toLocaleDateString()}</td>
                  <td>{new Date(loan.due_at).toLocaleDateString()}</td>
                  <td>
                    <span className={`px-2 py-1 rounded text-sm ${
                      loan.status === 'borrowed' ? 'bg-blue-100 text-blue-800' : loan.status === 'returned' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
                    }`}>
                      {loan.status}
                    </span>
                  </td>
                  <td className={loan.fine_amount > 0 ? 'text-red-600 font-semibold' : ''}>${loan.fine_amount.toFixed(2)}</td>
                  <td>
                    {!loan.returned_at && (
                      <button onClick={() => handleReturn(loan.id)} className="btn-secondary text-sm">Return</button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {loans.length === 0 && <p className="text-center py-4 text-gray-500">No loans found</p>}
        </div>
      )}
    </div>
  );
}
