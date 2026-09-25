import { useState, useRef, useEffect } from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import QueryBox from './components/QueryBox';
import SuggestedQuestions from './components/SuggestedQuestions';
import LoadingState from './components/LoadingState';
import ErrorState from './components/ErrorState';
import AnswerCard from './components/AnswerCard';
import CitationList from './components/CitationList';
import { queryCivicGuide } from './services/api';

function App() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [error, setError] = useState(null);
  const resultsRef = useRef(null);

  const handleSubmit = async (qText = query) => {
    if (!qText.trim()) return;
    
    setQuery(qText);
    setLoading(true);
    setError(null);
    setResponse(null);

    try {
      const data = await queryCivicGuide(qText);
      setResponse(data);
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  };

  // Scroll to results when response arrives
  useEffect(() => {
    if (response && resultsRef.current) {
      resultsRef.current.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }, [response]);

  return (
    <div className="min-h-screen flex flex-col bg-gray-50 font-sans">
      <Header />
      
      <main className="flex-grow pb-12">
        <Hero />
        
        <QueryBox 
          query={query} 
          setQuery={setQuery} 
          onSubmit={() => handleSubmit()} 
          loading={loading} 
        />
        
        {!loading && !response && !error && (
          <SuggestedQuestions onSelect={handleSubmit} />
        )}
        
        {loading && <LoadingState />}
        
        {error && <ErrorState error={error} />}
        
        {response && (
          <div ref={resultsRef} className="pt-4 animate-in fade-in slide-in-from-bottom-4 duration-500">
            {/* If there's an API failure but we still have citations, show the error as answer text gracefully */}
            {response.answer && <AnswerCard answer={response.answer} />}
            <CitationList 
              citations={response.citations} 
              retrievedCount={response.retrieved_count} 
            />
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
