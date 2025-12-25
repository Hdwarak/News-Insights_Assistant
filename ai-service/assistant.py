from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough
import os


class ArticleAssistant:
    """AI assistant that answers questions about news articles using LangChain"""
    
    def __init__(self):
        self.llm = self._initialize_llm()
        self.chain = self._create_chain()
    
    def _initialize_llm(self):
        """Initialize the LLM based on available API keys"""
        # Try Anthropic first, then OpenAI
        if os.getenv("ANTHROPIC_API_KEY"):
            from langchain_anthropic import ChatAnthropic
            return ChatAnthropic(
                model="claude-sonnet-4-20250514",
                temperature=0.3,
                max_tokens=2000
            )
        elif os.getenv("OPENAI_API_KEY"):
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(
                model="gpt-4-turbo-preview",
                temperature=0.3,
                max_tokens=2000
            )
        else:
            raise ValueError("No AI API key found. Set ANTHROPIC_API_KEY or OPENAI_API_KEY")
    
    def _create_chain(self):
        """Create LangChain chain with context-aware prompt"""
        
        # Create prompt template with article context
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful news assistant that answers questions about articles.
            
Your role is to:
- Provide clear, accurate answers based on the article content
- Give context and background when needed
- Explain complex topics in simple terms
- Be concise but thorough
- Cite specific parts of the article when relevant

If the question cannot be answered from the article alone, you can provide general knowledge context but clearly indicate what comes from the article vs. general knowledge."""),
            ("user", """Article Title: {article_title}

Article Content:
{article_content}

Question: {question}

Please provide a helpful answer based on the article and relevant context.""")
        ])
        
        # Create chain: prompt -> LLM -> output parser
        chain = (
            {"article_title": RunnablePassthrough(), 
             "article_content": RunnablePassthrough(), 
             "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        return chain
    
    async def ask(self, article_title: str, article_content: str, question: str) -> str:
        """
        Ask a question about an article
        
        Args:
            article_title: The title of the article
            article_content: The full content of the article
            question: The user's question
            
        Returns:
            AI-generated answer
        """
        try:
            # For async support, use ainvoke
            answer = await self.chain.ainvoke({
                "article_title": article_title,
                "article_content": article_content,
                "question": question
            })
            return answer
        except Exception as e:
            return f"I apologize, but I encountered an error processing your question: {str(e)}"
