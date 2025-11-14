'use client'

import { useState } from 'react'
import { useQuery, useMutation } from '@tanstack/react-query'
import { apiClient, QueryResponse, KOL } from '@/lib/api'
import { Search, Loader2, Download, TrendingUp, Users, FileText } from 'lucide-react'

export default function Home() {
  const [query, setQuery] = useState('')
  const [usePerplexity, setUsePerplexity] = useState(false)
  const [activeTab, setActiveTab] = useState<'query' | 'kols' | 'papers'>('query')

  // Query mutation
  const queryMutation = useMutation({
    mutationFn: (q: string) => apiClient.query({
      query: q,
      use_perplexity: usePerplexity,
      max_results: 10,
    }),
  })

  // KOLs query
  const { data: kols, isLoading: kolsLoading } = useQuery({
    queryKey: ['kols'],
    queryFn: () => apiClient.getKOLs(undefined, 5, 50),
  })

  // Stats query
  const { data: stats } = useQuery({
    queryKey: ['stats'],
    queryFn: () => apiClient.getStats(),
  })

  const handleQuery = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!query.trim()) return
    queryMutation.mutate(query)
  }

  const handleExportToSheets = async () => {
    if (!queryMutation.data) return
    try {
      await apiClient.exportToSheets(
        query,
        queryMutation.data.answer,
        queryMutation.data.relevant_papers
      )
      alert('Results exported to Google Sheets!')
    } catch (error) {
      alert('Error exporting to Google Sheets')
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <header className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Medical Research Assistant
          </h1>
          <p className="text-gray-600">
            AI-powered PubMed research analysis with KOL identification and trend tracking
          </p>
          
          {/* Stats */}
          {stats && (
            <div className="mt-4 flex gap-4 text-sm text-gray-600">
              <span>📄 Papers: {stats.papers.toLocaleString()}</span>
              <span>👥 Authors: {stats.authors.toLocaleString()}</span>
              <span>🔍 Indexed: {stats.vector_index?.total_vectors?.toLocaleString() || 0}</span>
            </div>
          )}
        </header>

        {/* Tabs */}
        <div className="mb-6 flex gap-2 border-b border-gray-300">
          <button
            onClick={() => setActiveTab('query')}
            className={`px-4 py-2 font-medium ${
              activeTab === 'query'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            <Search className="inline mr-2" size={16} />
            Query
          </button>
          <button
            onClick={() => setActiveTab('kols')}
            className={`px-4 py-2 font-medium ${
              activeTab === 'kols'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            <Users className="inline mr-2" size={16} />
            Key Opinion Leaders
          </button>
          <button
            onClick={() => setActiveTab('papers')}
            className={`px-4 py-2 font-medium ${
              activeTab === 'papers'
                ? 'border-b-2 border-blue-600 text-blue-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            <FileText className="inline mr-2" size={16} />
            Papers
          </button>
        </div>

        {/* Query Tab */}
        {activeTab === 'query' && (
          <div className="space-y-6">
            {/* Search Form */}
            <form onSubmit={handleQuery} className="bg-white rounded-lg shadow-lg p-6">
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Research Query
                  </label>
                  <textarea
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="e.g., What's new in Multiple Sclerosis research?"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    rows={3}
                  />
                </div>
                
                <div className="flex items-center gap-4">
                  <label className="flex items-center gap-2">
                    <input
                      type="checkbox"
                      checked={usePerplexity}
                      onChange={(e) => setUsePerplexity(e.target.checked)}
                      className="rounded"
                    />
                    <span className="text-sm text-gray-700">Use Perplexity API (real-time search)</span>
                  </label>
                  
                  <button
                    type="submit"
                    disabled={!query.trim() || queryMutation.isPending}
                    className="ml-auto px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
                  >
                    {queryMutation.isPending ? (
                      <>
                        <Loader2 className="animate-spin" size={16} />
                        Searching...
                      </>
                    ) : (
                      <>
                        <Search size={16} />
                        Search
                      </>
                    )}
                  </button>
                </div>
              </div>
            </form>

            {/* Results */}
            {queryMutation.isSuccess && queryMutation.data && (
              <div className="space-y-6">
                {/* Answer */}
                <div className="bg-white rounded-lg shadow-lg p-6">
                  <div className="flex items-center justify-between mb-4">
                    <h2 className="text-2xl font-semibold text-gray-900">Answer</h2>
                    <button
                      onClick={handleExportToSheets}
                      className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 flex items-center gap-2"
                    >
                      <Download size={16} />
                      Export to Sheets
                    </button>
                  </div>
                  <div className="prose max-w-none">
                    <p className="text-gray-700 whitespace-pre-wrap">
                      {queryMutation.data.answer}
                    </p>
                  </div>
                </div>

                {/* Citations */}
                <div className="bg-white rounded-lg shadow-lg p-6">
                  <h3 className="text-xl font-semibold text-gray-900 mb-4">
                    Citations ({queryMutation.data.citations.length})
                  </h3>
                  <div className="space-y-3">
                    {queryMutation.data.citations.map((citation, idx) => (
                      <div key={idx} className="border-l-4 border-blue-500 pl-4 py-2">
                        <a
                          href={`https://pubmed.ncbi.nlm.nih.gov/${citation.pmid}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="font-medium text-blue-600 hover:underline"
                        >
                          {citation.title}
                        </a>
                        <p className="text-sm text-gray-600">PMID: {citation.pmid}</p>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Relevant Papers */}
                <div className="bg-white rounded-lg shadow-lg p-6">
                  <h3 className="text-xl font-semibold text-gray-900 mb-4">
                    Relevant Papers ({queryMutation.data.relevant_papers.length})
                  </h3>
                  <div className="space-y-4">
                    {queryMutation.data.relevant_papers.map((paper, idx) => (
                      <div key={idx} className="border rounded-lg p-4 hover:bg-gray-50">
                        <h4 className="font-semibold text-gray-900 mb-2">
                          <a
                            href={`https://pubmed.ncbi.nlm.nih.gov/${paper.pmid}`}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-blue-600 hover:underline"
                          >
                            {paper.title}
                          </a>
                        </h4>
                        {paper.abstract && (
                          <p className="text-sm text-gray-600 mb-2 line-clamp-3">
                            {paper.abstract}
                          </p>
                        )}
                        <div className="flex items-center gap-4 text-xs text-gray-500">
                          <span>PMID: {paper.pmid}</span>
                          {paper.journal && <span>Journal: {paper.journal}</span>}
                          <span>Score: {paper.score.toFixed(3)}</span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {queryMutation.isError && (
              <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
                Error: {queryMutation.error instanceof Error ? queryMutation.error.message : 'Unknown error'}
              </div>
            )}
          </div>
        )}

        {/* KOLs Tab */}
        {activeTab === 'kols' && (
          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold text-gray-900 mb-6">
              Key Opinion Leaders
            </h2>
            
            {kolsLoading ? (
              <div className="flex justify-center py-8">
                <Loader2 className="animate-spin text-blue-600" size={32} />
              </div>
            ) : kols && kols.length > 0 ? (
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead>
                    <tr className="border-b">
                      <th className="text-left py-3 px-4 font-semibold">Name</th>
                      <th className="text-left py-3 px-4 font-semibold">Affiliation</th>
                      <th className="text-center py-3 px-4 font-semibold">H-Index</th>
                      <th className="text-center py-3 px-4 font-semibold">Publications</th>
                      <th className="text-center py-3 px-4 font-semibold">Citations</th>
                      <th className="text-left py-3 px-4 font-semibold">Email</th>
                    </tr>
                  </thead>
                  <tbody>
                    {kols.map((kol, idx) => (
                      <tr key={idx} className="border-b hover:bg-gray-50">
                        <td className="py-3 px-4 font-medium">{kol.name}</td>
                        <td className="py-3 px-4 text-sm text-gray-600">{kol.affiliation || '-'}</td>
                        <td className="py-3 px-4 text-center">{kol.h_index}</td>
                        <td className="py-3 px-4 text-center">{kol.publication_count}</td>
                        <td className="py-3 px-4 text-center">{kol.total_citations.toLocaleString()}</td>
                        <td className="py-3 px-4 text-sm">
                          {kol.email ? (
                            <a href={`mailto:${kol.email}`} className="text-blue-600 hover:underline">
                              {kol.email}
                            </a>
                          ) : (
                            '-'
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="text-gray-600">No KOLs found. Update data first.</p>
            )}
          </div>
        )}

        {/* Papers Tab */}
        {activeTab === 'papers' && (
          <div className="bg-white rounded-lg shadow-lg p-6">
            <h2 className="text-2xl font-semibold text-gray-900 mb-6">
              Papers
            </h2>
            <p className="text-gray-600">Paper search functionality coming soon...</p>
          </div>
        )}
      </div>
    </div>
  )
}

