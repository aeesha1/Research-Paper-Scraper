"""
Example usage of the Research Paper Scraper
This demonstrates how to use the scraper programmatically in your own scripts
"""

from research_paper_scraper import ResearchPaperScraper


def example_basic_search():
    """Example: Basic search for papers"""
    print("Example 1: Basic Search")
    print("-" * 60)
    
    scraper = ResearchPaperScraper()
    papers = scraper.search_papers("deep learning", num_results=10)
    
    if papers:
        scraper.save_to_excel(papers, "deep_learning_papers.xlsx")
        print(f"Saved {len(papers)} papers to deep_learning_papers.xlsx")
    print()


def example_multiple_topics():
    """Example: Search multiple topics and save to separate files"""
    print("Example 2: Multiple Topics")
    print("-" * 60)
    
    topics = [
        ("machine learning", 15),
        ("natural language processing", 15),
        ("computer vision", 15)
    ]
    
    scraper = ResearchPaperScraper()
    
    for topic, num_results in topics:
        print(f"\nSearching for: {topic}")
        papers = scraper.search_papers(topic, num_results=num_results)
        
        if papers:
            filename = f"{topic.replace(' ', '_')}_papers.xlsx"
            scraper.save_to_excel(papers, filename)
    print()


def example_filter_recent_papers():
    """Example: Filter papers by year"""
    print("Example 3: Filter Recent Papers (2020+)")
    print("-" * 60)
    
    scraper = ResearchPaperScraper()
    papers = scraper.search_papers("artificial intelligence", num_results=30)
    
    # Filter for recent papers
    recent_papers = [
        paper for paper in papers 
        if paper['year'] != 'N/A' and int(paper['year']) >= 2020
    ]
    
    if recent_papers:
        scraper.save_to_excel(recent_papers, "recent_ai_papers.xlsx")
        print(f"Found {len(recent_papers)} recent papers out of {len(papers)} total")
    print()


def example_high_citation_papers():
    """Example: Filter papers by citation count"""
    print("Example 4: High Citation Papers (100+ citations)")
    print("-" * 60)
    
    scraper = ResearchPaperScraper()
    papers = scraper.search_papers("neural networks", num_results=25)
    
    # Filter for highly cited papers
    highly_cited = [
        paper for paper in papers 
        if paper['citations'] >= 100
    ]
    
    # Sort by citations (descending)
    highly_cited.sort(key=lambda x: x['citations'], reverse=True)
    
    if highly_cited:
        scraper.save_to_excel(highly_cited, "highly_cited_papers.xlsx")
        print(f"Found {len(highly_cited)} papers with 100+ citations")
        print("\nTop 3 most cited:")
        for i, paper in enumerate(highly_cited[:3], 1):
            print(f"{i}. {paper['title'][:60]}... ({paper['citations']} citations)")
    print()


def example_custom_processing():
    """Example: Custom processing of paper data"""
    print("Example 5: Custom Data Processing")
    print("-" * 60)
    
    scraper = ResearchPaperScraper()
    papers = scraper.search_papers("quantum computing", num_results=20)
    
    if papers:
        # Calculate statistics
        total_citations = sum(paper['citations'] for paper in papers)
        avg_citations = total_citations / len(papers) if papers else 0
        
        years = [int(paper['year']) for paper in papers if paper['year'] != 'N/A']
        oldest = min(years) if years else 'N/A'
        newest = max(years) if years else 'N/A'
        
        print(f"Total papers: {len(papers)}")
        print(f"Total citations: {total_citations}")
        print(f"Average citations: {avg_citations:.2f}")
        print(f"Year range: {oldest} - {newest}")
        
        # Save the data
        scraper.save_to_excel(papers, "quantum_computing_papers.xlsx")
    print()


if __name__ == "__main__":
    print("=" * 60)
    print("Research Paper Scraper - Usage Examples")
    print("=" * 60)
    print()
    
    # Run examples
    # Uncomment the examples you want to run:
    
    example_basic_search()
    
    # example_multiple_topics()  # This will take longer
    # example_filter_recent_papers()
    # example_high_citation_papers()
    # example_custom_processing()
    
    print("=" * 60)
    print("Examples completed!")
    print("=" * 60)
