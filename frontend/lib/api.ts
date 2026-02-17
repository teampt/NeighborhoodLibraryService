const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    headers: {'Content-Type': 'application/json', ...(options?.headers || {})},
    cache: 'no-store',
    ...options,
  });
  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(error.detail || error.message || 'API request failed');
  }
  return res.json();
}

export const api = {
  listMembers: (search?: string) => request(`/members${search ? `?search=${search}` : ''}`),
  getMember: (id: number) => request(`/members/${id}`),
  createMember: (data: any) => request('/members', { method: 'POST', body: JSON.stringify(data) }),
  updateMember: (id: number, data: any) => request(`/members/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  deleteMember: (id: number) => request(`/members/${id}`, { method: 'DELETE' }),

  listBooks: (availableOnly?: boolean) => request(`/books${availableOnly ? '?available_only=true' : ''}`),
  getBook: (id: number) => request(`/books/${id}`),
  createBook: (data: any) => request('/books', { method: 'POST', body: JSON.stringify(data) }),
  updateBook: (id: number, data: any) => request(`/books/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  deleteBook: (id: number) => request(`/books/${id}`, { method: 'DELETE' }),

  listLoans: (params?: string) => request(`/loans${params || ''}`),
  getMemberLoans: (memberId: number, activeOnly?: boolean) => request(`/loans/member/${memberId}${activeOnly ? '?active_only=true' : ''}`),
  borrowBook: (data: { member_id: number; book_id: number }) => request('/loans/borrow', { method: 'POST', body: JSON.stringify(data) }),
  returnBook: (data: { loan_id: number }) => request('/loans/return', { method: 'POST', body: JSON.stringify(data) }),
};
