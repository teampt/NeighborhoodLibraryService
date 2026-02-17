# Library Management System - Complete Production Solution

## 🎯 Full-Stack Enterprise Application

Built with FastAPI (Backend) + Next.js (Frontend) + PostgreSQL

### Quick Start
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your PostgreSQL password
uvicorn app.main:app --reload
```

Visit: http://localhost:8000/docs

See SETUP_GUIDE.md for detailed instructions.
"# NeighborhoodLibraryService" 

# Library Management System - Frontend

Next.js 14 + React + TypeScript frontend for the Library Management System.

## Setup

```bash
# Install dependencies
npm install

# Configure environment
copy .env.local.example .env.local  # Windows
cp .env.local.example .env.local    # Mac/Linux

# Start development server
npm run dev
```

Access at: http://localhost:3000

## Important: npm install

Just run `npm install` with NO package names!

❌ **WRONG**: `npm install Nodejs 18.17.0`  
✅ **CORRECT**: `npm install`

## Features

- **Dashboard**: Overview and quick links
- **Members Page**: Create, view, and manage members
- **Books Page**: Add books and track inventory
- **Loans Page**: Borrow and return books

## Pages

- `/` - Dashboard home
- `/members` - Member management
- `/books` - Book inventory
- `/loans` - Loan operations

## Tech Stack

- Next.js 14 (App Router)
- React 18
- TypeScript
- Tailwind CSS
- Native Fetch API

## Development

```bash
# Start dev server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

## Environment Variables

Create `.env.local` with:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## API Client

The `lib/api.ts` file provides a typed API client:

```typescript
import { api } from '@/lib/api';

// List members
const members = await api.listMembers();

// Create book
await api.createBook({ title, author, isbn, total_copies });

// Borrow book
await api.borrowBook({ member_id, book_id });
```

## Troubleshooting

### Cannot connect to API
- Ensure backend is running at http://localhost:8000
- Check `.env.local` has correct API URL
- Restart frontend: `Ctrl+C` then `npm run dev`

### Styling not working
```bash
npm install -D tailwindcss postcss autoprefixer
npm run dev
```

### Port 3000 in use
```bash
# Use different port
npm run dev -- -p 3001
```

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx       # Root layout with navigation
│   ├── page.tsx         # Dashboard home
│   ├── globals.css      # Global styles (Tailwind)
│   ├── members/
│   │   └── page.tsx     # Members page
│   ├── books/
│   │   └── page.tsx     # Books page
│   └── loans/
│       └── page.tsx     # Loans page
├── lib/
│   └── api.ts           # API client functions
├── package.json
├── tsconfig.json
├── tailwind.config.ts
└── next.config.mjs
```

