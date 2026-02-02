"""
Research Paper Scraper
Searches for academic papers on a given topic and exports results to Excel
"""

import sys
import argparse
from scraper import ResearchPaperScraper



def main():
    parser = argparse.ArgumentParser(
        description='Scrape research papers from Google Scholar'
    )
    parser.add_argument(
        'query',
        nargs='?',
        help='Search query/topic'
    )
    parser.add_argument(
        '-n', '--num-results',
        type=int,
        default=20,
        help='Number of results to retrieve (default: 20)'
    )
    parser.add_argument(
        '-o', '--output',
        default='research_papers.xlsx',
        help='Output Excel filename (default: research_papers.xlsx)'
    )
    
    args = parser.parse_args()
    
    # If no query provided via command line, prompt user
    if not args.query:
        print("=" * 60)
        print("Research Paper Scraper")
        print("=" * 60)
        query = input("Enter your research topic: ").strip()
        if not query:
            print("Error: Query cannot be empty!")
            return
    else:
        query = args.query
    
    # Create scraper and search
    scraper = ResearchPaperScraper()
    papers = scraper.search_papers(query, num_results=args.num_results)
    
    # Save results
    if papers:
        scraper.save_to_excel(papers, args.output)
        print(f"\n✓ Success! Check '{args.output}' for results.")
    else:
        print("\n✗ No papers found or error occurred.")


if __name__ == "__main__":
    main()
