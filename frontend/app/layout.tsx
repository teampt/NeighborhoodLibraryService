import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Library Management System",
  description: "Manage library members, books, and loans",
};

export default function RootLayout({children}: {children: React.ReactNode}) {
  return (
    <html lang="en">
      <body>
        <nav className="bg-blue-600 text-white p-4">
          <div className="container mx-auto flex gap-6">
            <a href="/" className="font-bold text-xl">Library System</a>
            <a href="/members" className="hover:underline">Members</a>
            <a href="/books" className="hover:underline">Books</a>
            <a href="/loans" className="hover:underline">Loans</a>
          </div>
        </nav>
        <main className="container mx-auto p-6">{children}</main>
      </body>
    </html>
  );
}
