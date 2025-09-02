# 🔍 RAG (Retrieval-Augmented Generation) in CRM Chatbot

## Overview
The RAG system enhances the AI chatbot's responses by retrieving relevant CRM data and injecting it into the AI prompt, providing context-aware and personalized assistance.

## 🔄 RAG Process Flow

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Query    │───▶│  Query Analysis │───▶│ Context Retrieval│
│                 │    │                 │    │                 │
│ "Show me high   │    │ Extract keywords│    │ Query SQLite DB │
│  priority leads"│    │ Route to tables │    │ Fetch relevant  │
└─────────────────┘    └─────────────────┘    │ data            │
                                              └─────────────────┘
                                                       │
                                                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  AI Response    │◀───│  Prompt Injection│◀───│ Context Formatting│
│                 │    │                 │    │                 │
│ "Based on your  │    │ Combine context │    │ Structure data  │
│  CRM data, John │    │ with user query │    │ into readable   │
│  Smith at Tech  │    │ Send to DeepSeek│    │ format          │
│  Corp needs..." │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📊 Data Retrieval Strategy

### 1. **Keyword-Based Routing**
The system analyzes user queries to determine which CRM data to retrieve:

| Query Keywords | Retrieved Data | SQL Query |
|---|---|---|
| `customer`, `client`, `lead`, `prospect` | Customer records | `SELECT * FROM customers ORDER BY priority DESC` |
| `interaction`, `call`, `email`, `meeting` | Interaction history | `SELECT * FROM interactions ORDER BY date DESC` |
| `deal`, `sale`, `opportunity`, `revenue` | Sales pipeline | `SELECT * FROM sales ORDER BY value DESC` |

### 2. **Proactive Insights**
The system also generates proactive insights by analyzing:
- **High-priority leads** needing follow-up
- **Overdue interactions** requiring attention
- **High-value opportunities** with closing probability

## 🗄️ Database Schema

### Customers Table
```sql
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    company TEXT,
    status TEXT DEFAULT 'lead',
    priority INTEGER DEFAULT 1,
    last_contact DATE,
    notes TEXT
);
```

### Interactions Table
```sql
CREATE TABLE interactions (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    interaction_type TEXT,
    date DATE,
    notes TEXT,
    outcome TEXT,
    follow_up_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers (id)
);
```

### Sales Table
```sql
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    deal_name TEXT,
    value REAL,
    stage TEXT,
    probability INTEGER,
    close_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers (id)
);
```

## 🤖 AI Integration

### DeepSeek Model Integration
```python
def chat(self, user_message, crm_context):
    # Format CRM context for the prompt
    context_text = self.format_context(crm_context)
    
    prompt = f"""
    {self.system_prompt}
    
    CRM Context:
    {context_text}
    
    User Query: {user_message}
    
    Please provide a helpful response based on the CRM data and context above.
    """
    
    # Call DeepSeek via Ollama
    response = ollama.chat(
        model=self.model_name,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response['message']['content']
```

## 🎯 Example RAG Workflow

### Input Query
```
"Who are my high priority leads that need follow-up?"
```

### Step 1: Query Analysis
- Keywords detected: `high priority`, `leads`, `follow-up`
- Routes to: customers table + proactive insights

### Step 2: Data Retrieval
```sql
-- High priority customers
SELECT c.name, c.company, c.priority, c.last_contact
FROM customers c
WHERE c.priority >= 3 AND c.status IN ('lead', 'prospect')
AND date(c.last_contact) < date('now', '-3 days')
ORDER BY c.priority DESC

-- Overdue follow-ups
SELECT i.follow_up_date, c.name, c.company, i.notes
FROM interactions i
JOIN customers c ON i.customer_id = c.id
WHERE date(i.follow_up_date) < date('now')
```

### Step 3: Context Formatting
```
Recent Customers:
- John Smith (TechCorp Inc) - prospect - Priority: 3
- Sarah Johnson (Innovate Solutions) - qualified - Priority: 2

Proactive Insights:
- High priority lead John Smith at TechCorp Inc needs follow-up
- Overdue follow-up with Sarah Johnson at Innovate Solutions
```

### Step 4: AI Response
```
Based on your CRM data, you have 2 high priority leads that need immediate attention:

1. **John Smith at TechCorp Inc** (Priority 3)
   - Status: Prospect
   - Last contact: 3 days ago
   - Action needed: Schedule a discovery call

2. **Sarah Johnson at Innovate Solutions** (Priority 2)  
   - Status: Qualified
   - Overdue follow-up from demo on Jan 15th
   - Action needed: Send proposal and schedule next meeting

I recommend reaching out to John Smith first due to his higher priority status.
```

## 🚀 Benefits of This RAG Implementation

### 1. **Context-Aware Responses**
- AI responses are based on actual CRM data
- No hallucination of non-existent customers or deals
- Personalized recommendations for each user

### 2. **Real-Time Data**
- Always uses the latest CRM information
- Reflects current pipeline status
- Shows up-to-date interaction history

### 3. **Proactive Intelligence**
- Identifies opportunities automatically
- Highlights urgent follow-ups
- Suggests actionable next steps

### 4. **Scalable Architecture**
- Easy to add new data sources
- Modular query routing system
- Extensible context formatting

## 🔧 Technical Implementation Details

### Vectorization (Future Enhancement)
Currently uses keyword-based retrieval, but could be enhanced with:
```python
# Future: Semantic similarity using embeddings
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
query_vector = vectorizer.transform([user_query])
similarity_scores = cosine_similarity(query_vector, document_vectors)
```

### Performance Optimizations
- **LIMIT clauses** to prevent large result sets
- **Indexed queries** on priority, date, and status fields
- **Cached context** for repeated queries
- **Async processing** for large datasets

## 📈 RAG Metrics & Monitoring

### Success Indicators
- **Relevance**: How well retrieved data matches user intent
- **Completeness**: Whether all relevant information is included
- **Accuracy**: Correctness of AI responses based on CRM data
- **Response Time**: Speed of context retrieval and AI generation

### Monitoring Points
- Database query performance
- Context retrieval accuracy
- AI response quality
- User satisfaction with responses

---

This RAG implementation provides a robust foundation for AI-powered CRM assistance, combining the power of large language models with real-time business data for contextually relevant and actionable insights.
