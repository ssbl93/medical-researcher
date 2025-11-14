/**
 * API client for backend communication.
 */
import axios from 'axios'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export interface QueryRequest {
  query: string
  use_perplexity?: boolean
  max_results?: number
}

export interface QueryResponse {
  answer: string
  citations: Array<{
    pmid: string
    title: string
    score: number
  }>
  relevant_papers: Array<{
    pmid: string
    title: string
    abstract?: string
    authors: Array<{ name: string; affiliation?: string; email?: string }>
    publication_date?: string
    journal?: string
    score: number
  }>
  perplexity_citations?: string[]
}

export interface KOL {
  name: string
  affiliation?: string
  email?: string
  h_index: number
  publication_count: number
  total_citations: number
  research_topics: string[]
}

export interface Paper {
  pmid: string
  title: string
  abstract?: string
  authors: Array<{ name: string; affiliation?: string; email?: string }>
  publication_date?: string
  journal?: string
  mesh_terms: string[]
  doi?: string
  citations: number
}

export const apiClient = {
  async query(request: QueryRequest): Promise<QueryResponse> {
    const response = await api.post<QueryResponse>('/api/query', request)
    return response.data
  },

  async getKOLs(topic?: string, minHIndex?: number, limit?: number): Promise<KOL[]> {
    const params = new URLSearchParams()
    if (topic) params.append('topic', topic)
    if (minHIndex) params.append('min_h_index', minHIndex.toString())
    if (limit) params.append('limit', limit.toString())
    
    const response = await api.get<KOL[]>(`/api/kols?${params.toString()}`)
    return response.data
  },

  async searchPapers(query?: string, topic?: string, limit?: number): Promise<Paper[]> {
    const params = new URLSearchParams()
    if (query) params.append('query', query)
    if (topic) params.append('topic', topic)
    if (limit) params.append('limit', limit.toString())
    
    const response = await api.get<Paper[]>(`/api/papers?${params.toString()}`)
    return response.data
  },

  async exportToSheets(query: string, answer: string, papers: any[]): Promise<void> {
    await api.post('/api/export-to-sheets', {
      query,
      answer,
      papers,
    })
  },

  async updateData(topic?: string, maxResults?: number, daysBack?: number): Promise<{ status: string; message: string }> {
    const response = await api.post('/api/update-data', {
      topic,
      max_results: maxResults,
      days_back: daysBack,
    })
    return response.data
  },

  async getStats(): Promise<{ papers: number; authors: number; vector_index: any }> {
    const response = await api.get('/api/stats')
    return response.data
  },

  async explainTerm(term: string, context?: string): Promise<{ term: string; explanation: string; context?: string }> {
    const response = await api.post('/api/explain-term', { term, context })
    return response.data
  },

  async explainAbstract(abstract: string): Promise<{ original_abstract: string; simplified_explanation: string }> {
    const response = await api.post('/api/explain-abstract', { abstract })
    return response.data
  },

  async getConferences(topic?: string, specialty?: string, limit?: number): Promise<{ conferences: any[] }> {
    const params = new URLSearchParams()
    if (topic) params.append('topic', topic)
    if (specialty) params.append('specialty', specialty)
    if (limit) params.append('limit', limit.toString())
    
    const response = await api.get(`/api/conferences?${params.toString()}`)
    return response.data
  },

  async getResources(topic: string, resourceTypes?: string): Promise<any> {
    const params = new URLSearchParams()
    params.append('topic', topic)
    if (resourceTypes) params.append('resource_types', resourceTypes)
    
    const response = await api.get(`/api/resources?${params.toString()}`)
    return response.data
  },

  async searchMultiSource(query: string, sources?: string, maxResults?: number): Promise<any> {
    const response = await api.post('/api/search-multi-source', {
      query,
      sources,
      max_results: maxResults,
    })
    return response.data
  },
}

