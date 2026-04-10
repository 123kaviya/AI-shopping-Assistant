export function Hero() {
  return (
    <header className="card overflow-hidden p-6 md:p-8">
      <div className="grid gap-6 md:grid-cols-[1.2fr_1fr] md:items-center">
        <div>
          <p className="text-xs uppercase tracking-[0.2em] text-slate-500">GenAI Capstone</p>
          <h1 className="mt-2 text-3xl font-bold leading-tight md:text-5xl">
            AI Shopping Assistant
            <span className="block text-[var(--accent)]">that compares, explains, and optimizes your cart</span>
          </h1>
          <p className="mt-4 max-w-xl text-sm text-slate-600 md:text-base">
            Built for production-style workloads with real-time conversational recommendations,
            product retrieval, and extensible workflows for deals and personalization.
          </p>
        </div>

        <div className="rounded-2xl border border-black/10 bg-white/80 p-4">
          <h3 className="text-sm font-semibold text-slate-900">Live Capabilities</h3>
          <ul className="mt-2 space-y-2 text-sm text-slate-700">
            <li>Real-time streaming chat responses</li>
            <li>Product-aware contextual recommendations</li>
            <li>Extensible architecture for RAG and agents</li>
            <li>Ready for price APIs and personalized profiles</li>
          </ul>
        </div>
      </div>
    </header>
  );
}
