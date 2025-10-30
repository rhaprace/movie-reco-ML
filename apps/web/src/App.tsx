import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Search, Film } from 'lucide-react';
import { movieApi, recommendationApi } from './lib/api';
import { MovieCard } from './components/MovieCard';
import { MovieCardSkeleton } from './components/MovieCardSkeleton';
import { Input } from './components/ui/input';
import { Button } from './components/ui/button';

function App() {
  const [searchQuery, setSearchQuery] = useState('');
  const [userId] = useState(1);

  const { data: movies, isLoading: moviesLoading } = useQuery({
    queryKey: ['movies', searchQuery],
    queryFn: () => movieApi.getMovies({ search: searchQuery, limit: 30 }),
  });

  const { data: recommendations, isLoading: recsLoading } = useQuery({
    queryKey: ['recommendations', userId],
    queryFn: () => recommendationApi.getUserRecommendations(userId, 18),
  });

  const { data: popularMovies } = useQuery({
    queryKey: ['popular'],
    queryFn: () => recommendationApi.getPopularMovies(18),
  });

  return (
    <div className="min-h-screen bg-background flex flex-col">
      <header className="border-b sticky top-0 bg-background/80 backdrop-blur-md z-10 shadow-sm">
        <div className="px-6 py-4">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-3">
              <Film className="w-8 h-8 text-primary" />
              <h1 className="text-3xl font-bold bg-gradient-to-r from-primary to-primary/60 bg-clip-text text-transparent">
                Movie Recommender
              </h1>
            </div>
            <div className="text-sm text-muted-foreground">
              User ID: {userId}
            </div>
          </div>
          <div className="flex gap-2 max-w-3xl">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground w-4 h-4" />
              <Input
                type="text"
                placeholder="Search movies..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="pl-10"
              />
            </div>
            <Button variant="outline">Filter</Button>
          </div>
        </div>
      </header>

      <main className="flex-1 px-6 py-8">
        {!searchQuery && (
          <section className="mb-12">
            <h2 className="text-2xl font-bold mb-6">Recommended For You</h2>
            {recsLoading ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6 gap-6">
                {Array.from({ length: 18 }).map((_, i) => (
                  <MovieCardSkeleton key={i} />
                ))}
              </div>
            ) : recommendations && recommendations.length > 0 ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6 gap-6">
                {recommendations.map((movie) => (
                  <MovieCard key={movie.id} movie={movie} />
                ))}
              </div>
            ) : (
              <div className="text-center py-8 text-muted-foreground">
                No recommendations available. Rate some movies to get started!
              </div>
            )}
          </section>
        )}

        <section className="mb-12">
          <h2 className="text-2xl font-bold mb-6">
            {searchQuery ? 'Search Results' : 'Popular Movies'}
          </h2>
          {moviesLoading ? (
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6 gap-6">
              {Array.from({ length: 18 }).map((_, i) => (
                <MovieCardSkeleton key={i} />
              ))}
            </div>
          ) : (
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6 gap-6">
              {(searchQuery ? movies : popularMovies)?.map((movie) => (
                <MovieCard key={movie.id} movie={movie} />
              ))}
            </div>
          )}
        </section>
      </main>

      <footer className="border-t mt-auto">
        <div className="px-6 py-4 text-center text-sm text-muted-foreground">
          <p>AI-Powered Movie Recommendations using Collaborative & Content-Based Filtering</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
