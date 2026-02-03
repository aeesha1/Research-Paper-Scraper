"""
Research Paper Scraper Classes
Contains the scraping logic and data extraction methods
"""

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
from urllib.parse import quote_plus


class ResearchPaperScraper:
    def __init__(self):
        self.base_url = "https://scholar.google.com/scholar"
        self.driver = None
        
    def _setup_driver(self):
        """Initialize undetected Chrome WebDriver"""
        options = uc.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        self.driver = uc.Chrome(options=options, use_subprocess=True)
        self.driver.implicitly_wait(10)
        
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
        
        print(f"Searching for: {query}")
        print(f"Target results: {num_results}")
        print("-" * 60)
        
        self._setup_driver()
        
        try:
            while len(papers) < num_results:
                url = f"{self.base_url}?q={quote_plus(query)}&start={start}"
                
                try:
                    self.driver.get(url)
                    
                    # Wait for results to load
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.CLASS_NAME, "gs_ri"))
                    )
                    
                    # Parse with BeautifulSoup
                    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                    results = soup.find_all('div', class_='gs_ri')
                    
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
                    time.sleep(random.uniform(3, 5))
                    
                except Exception as e:
                    print(f"Error fetching results: {e}")
                    break
        
        finally:
            if self.driver:
                self.driver.quit()
        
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
            
            title = title_elem.get_text().replace('[PDF]', '').replace('[HTML]', '').strip()
            
            link_elem = title_elem.find('a')
            link = link_elem['href'] if link_elem and link_elem.has_attr('href') else 'N/A'
            
            # Authors
            authors_elem = result.find('div', class_='gs_a')
            authors = authors_elem.get_text().split('-')[0].strip() if authors_elem else 'N/A'
            
            # Snippet
            snippet_elem = result.find('div', class_='gs_rs')
            snippet = snippet_elem.get_text() if snippet_elem else 'N/A'
            
            return {
                'title': title,
                'link': link,
                'authors': authors,
                'snippet': snippet
            }
            
        except Exception as e:
            print(f"Error extracting paper info: {e}")
            return None
    
    def save_to_excel(self, papers, filename):
        """Save papers to Excel file"""
        if not papers:
            print("No papers to save!")
            return
        
        df = pd.DataFrame(papers)
        df = df[['title', 'link', 'authors', 'snippet']]
        
        df.to_excel(filename, index=False, engine='openpyxl')
        print(f"\nResults saved to: {filename}")
        print(f"Total papers saved: {len(papers)}")