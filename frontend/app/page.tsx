export default function Home() {
  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Library Management System</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <a href="/members" className="card hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-2">Members</h2>
          <p className="text-gray-600">Manage library members</p>
        </a>
        <a href="/books" className="card hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-2">Books</h2>
          <p className="text-gray-600">Manage book inventory</p>
        </a>
        <a href="/loans" className="card hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-2">Loans</h2>
          <p className="text-gray-600">Borrow and return books</p>
        </a>
      </div>
      <div className="card">
        <h2 className="text-2xl font-semibold mb-4">Quick Start</h2>
        <ol className="list-decimal list-inside space-y-2">
          <li>Add members in the Members section</li>
          <li>Add books in the Books section</li>
          <li>Borrow books for members in the Loans section</li>
          <li>Return books when done</li>
        </ol>
      </div>
    </div>
  );
}
