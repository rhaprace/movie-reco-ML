import { Star } from 'lucide-react';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import type { Movie, MovieRecommendation } from '@/types';

interface MovieCardProps {
  movie: Movie | MovieRecommendation;
  onRate?: (movieId: number) => void;
  onViewDetails?: (movieId: number) => void;
}

export function MovieCard({ movie, onRate, onViewDetails }: MovieCardProps) {
  const isRecommendation = 'recommendation_score' in movie;
  const genres = movie.genres ? movie.genres.split('|').slice(0, 3) : [];
  const posterUrl = movie.poster_url || `https://ui-avatars.com/api/?name=${encodeURIComponent(movie.title)}&size=500&background=random&color=fff&bold=true&format=svg`;

  return (
    <Card className="hover:shadow-lg transition-all duration-200 hover:scale-105 flex flex-col h-full overflow-hidden group">
      <div className="relative aspect-[2/3] overflow-hidden bg-secondary">
        <img
          src={posterUrl}
          alt={movie.title}
          className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-110"
          onError={(e) => {
            const target = e.target as HTMLImageElement;
            target.src = `https://ui-avatars.com/api/?name=${encodeURIComponent(movie.title)}&size=500&background=3b82f6&color=fff&bold=true&format=svg`;
          }}
        />
        {isRecommendation && (
          <div className="absolute top-2 right-2 bg-primary text-primary-foreground px-2 py-1 rounded-full text-xs font-bold shadow-lg">
            {(movie.recommendation_score * 100).toFixed(0)}% Match
          </div>
        )}
        <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-3">
          <div className="flex items-center gap-1 text-white">
            <Star className="w-4 h-4 fill-yellow-400 text-yellow-400" />
            <span className="font-semibold text-sm">{movie.avg_rating.toFixed(1)}</span>
            <span className="text-xs opacity-80">({movie.rating_count})</span>
          </div>
        </div>
      </div>

      <CardHeader className="pb-2 pt-3">
        <CardTitle className="text-sm line-clamp-2 min-h-[2.5rem] leading-tight">{movie.title}</CardTitle>
        <CardDescription className="text-xs">
          {movie.year && <span className="font-medium">{movie.year}</span>}
        </CardDescription>
      </CardHeader>
      <CardContent className="flex-1 pb-2 pt-2">
        <div className="flex flex-wrap gap-1">
          {genres.map((genre) => (
            <span
              key={genre}
              className="px-2 py-0.5 text-xs bg-secondary text-secondary-foreground rounded-full"
            >
              {genre}
            </span>
          ))}
        </div>
      </CardContent>
      <CardFooter className="gap-2 pt-2 pb-3">
        {onViewDetails && (
          <Button
            variant="outline"
            size="sm"
            onClick={() => onViewDetails(movie.id)}
            className="flex-1 text-xs"
          >
            Details
          </Button>
        )}
        {onRate && (
          <Button
            size="sm"
            onClick={() => onRate(movie.id)}
            className="flex-1 text-xs"
          >
            Rate
          </Button>
        )}
      </CardFooter>
    </Card>
  );
}
