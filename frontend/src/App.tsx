import { NavLink, Route, Routes } from 'react-router';
import BackendStatus from './components/BackendStatus';
import GraphPage from './pages/GraphPage';
import { BuildLessonPage, BuildLessonsPage } from './pages/BuildLessonsPage';
import CareersPage from './pages/CareersPage';
import NewsPage from './pages/NewsPage';
import NotFoundPage from './pages/NotFoundPage';
import PlacementCheckPage from './pages/PlacementCheckPage';
import ReviewsPage from './pages/ReviewsPage';
import SettingsPage from './pages/SettingsPage';
import ProgressPage from './pages/ProgressPage';
import RecommendationsPage from './pages/RecommendationsPage';
import TodayPage from './pages/TodayPage';
import TopicPage from './pages/TopicPage';

const navClass = ({ isActive }: { isActive: boolean }) =>
  `rounded px-3 py-1 text-sm ${isActive ? 'bg-neutral-900 text-white dark:bg-white dark:text-neutral-900' : 'hover:bg-neutral-200 dark:hover:bg-neutral-800'}`;

export default function App() {
  return (
    <div className="flex min-h-screen flex-col bg-neutral-50 text-neutral-900 dark:bg-neutral-950 dark:text-neutral-100">
      <header className="flex items-center gap-4 border-b border-neutral-200 px-4 py-2 dark:border-neutral-800">
        <span className="font-semibold">🔥 Kindling</span>
        <nav className="flex flex-wrap gap-1">
          <NavLink to="/" end className={navClass}>
            Today
          </NavLink>
          <NavLink to="/next" className={navClass}>
            Next
          </NavLink>
          <NavLink to="/reviews" className={navClass}>
            Reviews
          </NavLink>
          <NavLink to="/news" className={navClass}>
            News
          </NavLink>
          <NavLink to="/careers" className={navClass}>
            Careers
          </NavLink>
          <NavLink to="/graph" className={navClass}>
            Graph
          </NavLink>
          <NavLink to="/progress" className={navClass}>
            Progress
          </NavLink>
          <NavLink to="/build" className={navClass}>
            Build lessons
          </NavLink>
          <NavLink to="/settings" className={navClass}>
            Settings
          </NavLink>
        </nav>
      </header>
      <main className="flex-1">
        <Routes>
          <Route path="/" element={<TodayPage />} />
          <Route path="/next" element={<RecommendationsPage />} />
          <Route path="/graph" element={<GraphPage />} />
          <Route path="/topics/:id" element={<TopicPage />} />
          <Route path="/progress" element={<ProgressPage />} />
          <Route path="/reviews" element={<ReviewsPage />} />
          <Route path="/news" element={<NewsPage />} />
          <Route path="/careers" element={<CareersPage />} />
          <Route path="/settings" element={<SettingsPage />} />
          <Route path="/build" element={<BuildLessonsPage />} />
          <Route path="/build/:id" element={<BuildLessonPage />} />
          <Route path="/placement" element={<PlacementCheckPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </main>
      <footer className="border-t border-neutral-200 px-4 py-1 dark:border-neutral-800">
        <BackendStatus />
      </footer>
    </div>
  );
}
