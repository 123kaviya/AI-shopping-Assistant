# AI Shopping Assistant Architecture

## Runtime Components
- Next.js frontend with streaming chat UI
- FastAPI backend with recommendation and chat services
- PostgreSQL for transactional data
- Redis for cache and async workflow support
- OpenAI model integration with fallback behavior

## AI Path
1. User query enters backend endpoint
2. Recommendation service retrieves top product context from SQL store
3. Chat service calls model API with grounded prompt
4. Response is returned directly or streamed via SSE
5. Interaction event is persisted for analytics and feedback loops

## Extensibility
- Add vector DB and embeddings table for RAG
- Add workflow orchestration (LangGraph/Temporal)
- Add tool adapters for retailer price APIs
