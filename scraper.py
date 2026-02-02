import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random



class ResearchPaperScraper:
    def __init__(self):
        self.base_url = "https://scholar.google.com/scholar"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
    def search_papers(self, query, num_results=20):
        """
        Search for research papers on Google Scholar
        
        Args:
            query (str): Search topic/query
            num_results (int): Number of results to retrieve (default: 20)
            
        Returns:
            list: List of dictionaries containing paper information
        """
        papers = []
        start = 0
        
        print(f"Searching for: {query}; Target results: {num_results}\n")
        print("-" * 60)
        
        while len(papers) < num_results:
            params = {
                'q': query,
                'start': start
            }
            
            try:
                response = requests.get(
                    self.base_url, 
                    params=params, 
                    headers=self.headers,
                    timeout=10
                )
                response.raise_for_status()
                
                # Parse HTML response
                soup = BeautifulSoup(response.text, 'html.parser')
                results = soup.find_all('div', class_='gs_ri') #type list of divs with class gs_ri
                
                if not results:
                    print("No more results found.")
                    break
                
                for result in results:
                    if len(papers) >= num_results:
                        break
                    
                    paper_data = self._extract_paper_info(result)
                    if paper_data:
                        papers.append(paper_data)
                        print(f"Found: {paper_data['title'][:60]}...")
                
                start += 10
                
                # delay between requests
                time.sleep(random.uniform(2, 4))
                
            except requests.exceptions.RequestException as e:
                print(f"Error fetching results: {e}")
                break
        
        print("-" * 60)
        print(f"Total papers found: {len(papers)}")
        return papers
    
    def _extract_paper_info(self, result):
        """Extract information from a single search result"""
        try:
            # Title and link
            title_elem = result.find('h3', class_='gs_rt') 
            if not title_elem:
                return None
            
            title = title_elem.get_text()
            # Remove [PDF], [HTML] tags
            title = title.replace('[PDF]', '').replace('[HTML]', '').strip()
            
            link_elem = title_elem.find('a')
            link = link_elem['href'] if link_elem and link_elem.has_attr('href') else 'N/A'
            
            # Authors and publication info
            authors_elem = result.find('div', class_='gs_a')
            authors_text = authors_elem.get_text() if authors_elem else 'N/A'
            
            # Try to parse authors and year
            authors, year = self._parse_authors_year(authors_text)
            
            # Abstract/snippet
            snippet_elem = result.find('div', class_='gs_rs')
            snippet = snippet_elem.get_text() if snippet_elem else 'N/A'
            

            return {
                'title': title,
                'authors': authors,
                'year': year,
                'link': link,
                'snippet': snippet,
            }
            
        except Exception as e:
            print(f"Error extracting paper info: {e}")
            return None
    
    def _parse_authors_year(self, text):
        """Parse authors and year from publication info"""
        try:
            parts = text.split('-')
            authors = parts[0].strip() if parts else 'N/A'
            
            # Extract year (look for 4-digit number)
            import re
            year_match = re.search(r'\b(19|20)\d{2}\b', text)
            year = year_match.group(0) if year_match else 'N/A'
            
            return authors, year
        except:
            return 'N/A', 'N/A'
    
    
    def save_to_excel(self, papers, filename):
        """
        Save papers to Excel file
        
        Args:
            papers (list): List of paper dictionaries
            filename (str): Output filename
        """
        if not papers:
            print("No papers to save!")
            return
        
        df = pd.DataFrame(papers)
        
        # Save to Excel
        df.to_excel(filename, index=False, engine='openpyxl')
        print(f"\nResults saved to: {filename}")
        print(f"Total papers saved: {len(papers)}")