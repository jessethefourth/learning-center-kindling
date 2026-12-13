import { Route, Routes, useLocation } from 'react-router';
import Sidebar from './components/Sidebar';
import GraphPage from './pages/GraphPage';
import { BuildLessonPage, BuildLessonsPage } from './pages/BuildLessonsPage';
import CareersPage from './pages/CareersPage';
import CertObjectivesPage from './pages/CertObjectivesPage';
import CoursePage from './pages/CoursePage';
import NewsPage from './pages/NewsPage';
import NotFoundPage from './pages/NotFoundPage';
import PhrasesPage from './pages/PhrasesPage';
import PlacementCheckPage from './pages/PlacementCheckPage';
import ReviewsPage from './pages/ReviewsPage';
import SettingsPage from './pages/SettingsPage';
import ProgressPage from './pages/ProgressPage';
import RecommendationsPage from './pages/RecommendationsPage';
import TodayPage from './pages/TodayPage';
import TopicPage from './pages/TopicPage';

export default function App() {
  const { pathname } = useLocation();
  return (
    <div className="bg-bg text-text min-h-screen md:grid md:grid-cols-[minmax(200px,220px)_minmax(0,1fr)]">
      <Sidebar />
      <main className="min-w-0">
        {/* key: a new page remounts this wrapper, which replays the 200ms fade-in. */}
        <div key={pathname} className="route-enter">
          <Routes>
            <Route path="/" element={<TodayPage />} />
            <Route path="/next" element={<RecommendationsPage />} />
            <Route path="/graph" element={<GraphPage />} />
            <Route path="/topics/:id" element={<TopicPage />} />
            <Route path="/progress" element={<ProgressPage />} />
            <Route path="/reviews" element={<ReviewsPage />} />
            <Route path="/news" element={<NewsPage />} />
            <Route path="/careers" element={<CareersPage />} />
            <Route path="/certs/:id" element={<CertObjectivesPage />} />
            <Route path="/courses/:id" element={<CoursePage />} />
            <Route path="/phrases" element={<PhrasesPage />} />
            <Route path="/settings" element={<SettingsPage />} />
            <Route path="/build" element={<BuildLessonsPage />} />
            <Route path="/build/:id" element={<BuildLessonPage />} />
            <Route path="/placement" element={<PlacementCheckPage />} />
            <Route path="*" element={<NotFoundPage />} />
          </Routes>
        </div>
      </main>
    </div>
  );
}
