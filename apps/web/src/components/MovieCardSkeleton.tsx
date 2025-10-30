import { Card, CardContent, CardFooter, CardHeader } from './ui/card';

export function MovieCardSkeleton() {
  return (
    <Card className="flex flex-col h-full overflow-hidden animate-pulse">
      <div className="aspect-[2/3] bg-secondary"></div>

      <CardHeader className="pb-2 pt-3">
        <div className="h-10 bg-secondary rounded mb-2"></div>
        <div className="h-3 bg-secondary rounded w-12"></div>
      </CardHeader>

      <CardContent className="flex-1 pb-2 pt-2">
        <div className="flex gap-1">
          <div className="h-5 bg-secondary rounded-full w-16"></div>
          <div className="h-5 bg-secondary rounded-full w-20"></div>
        </div>
      </CardContent>

      <CardFooter className="gap-2 pt-2 pb-3">
        <div className="h-8 bg-secondary rounded flex-1"></div>
        <div className="h-8 bg-secondary rounded flex-1"></div>
      </CardFooter>
    </Card>
  );
}

