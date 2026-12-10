import { Link } from 'react-router';

export default function NotFoundPage() {
  return (
    <div className="p-6">
      <h1 className="text-xl font-semibold">Page not found</h1>
      <Link className="text-indigo-600 underline" to="/">
        Back to the graph
      </Link>
    </div>
  );
}
