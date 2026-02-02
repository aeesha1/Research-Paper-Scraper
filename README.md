# Research Paper Scraper

A Python web scraping tool that searches Google Scholar for research papers on any topic and exports results to an Excel file.

## Features

- 🔍 Search Google Scholar for research papers
- 📊 Export results to Excel (.xlsx)
- 📝 Captures: Title, Authors, Year, Citations, Links, Abstracts
- ⚡ Configurable number of results
- 🤝 Respectful scraping with delays between requests

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Install required packages:**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install requests beautifulsoup4 pandas openpyxl lxml
```

## Usage

### Method 1: Interactive Mode

Simply run the script and it will prompt you:

```bash
python research_paper_scraper.py
```

You'll be asked to enter your research topic.

### Method 2: Command Line Arguments

```bash
python research_paper_scraper.py "machine learning in healthcare"
```

### Advanced Options

**Specify number of results:**
```bash
python research_paper_scraper.py "quantum computing" -n 50
```

**Specify output filename:**
```bash
python research_paper_scraper.py "climate change" -o climate_papers.xlsx
```

**Combine options:**
```bash
python research_paper_scraper.py "neural networks" -n 30 -o neural_networks.xlsx
```

### Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `query` | - | Search topic (positional) | Interactive prompt |
| `--num-results` | `-n` | Number of results to retrieve | 20 |
| `--output` | `-o` | Output Excel filename | research_papers.xlsx |
| `--help` | `-h` | Show help message | - |

## Output Format

The Excel file contains the following columns:

- **title**: Paper title
- **authors**: Author names
- **year**: Publication year
- **citations**: Number of citations
- **link**: Direct link to paper
- **snippet**: Abstract/description snippet
- **full_publication_info**: Complete publication information

## Examples

### Example 1: Basic Search
```bash
python research_paper_scraper.py "artificial intelligence ethics"
```

### Example 2: Large Dataset
```bash
python research_paper_scraper.py "covid-19 vaccines" -n 100 -o covid_vaccine_research.xlsx
```

### Example 3: Focused Research
```bash
python research_paper_scraper.py "transformer models NLP" -n 25
```

## Important Notes

### Ethical Considerations
- ⚠️ This tool is for **research and educational purposes only**
- 🕒 Built-in delays (2-4 seconds) between requests to respect server resources
- 📚 Always cite papers properly in your research
- ⚖️ Comply with Google Scholar's Terms of Service
- 🚫 Do not use for commercial purposes without permission

### Rate Limiting
- Google Scholar may block requests if too many are made in a short time
- The script includes random delays between requests
- If you get blocked, wait several hours before trying again
- Consider using a VPN if you need to make frequent requests

### Troubleshooting

**Issue: No results found**
- Check your internet connection
- Verify the search query is valid
- Google Scholar might be temporarily blocking requests
- Try again after waiting a few hours

**Issue: ModuleNotFoundError**
- Make sure all dependencies are installed: `pip install -r requirements.txt`

**Issue: Permission denied when saving file**
- Close the Excel file if it's open
- Check you have write permissions in the directory

## Technical Details

### How It Works
1. Constructs Google Scholar search URL with your query
2. Sends HTTP requests with appropriate headers
3. Parses HTML response using BeautifulSoup
4. Extracts paper metadata (title, authors, year, citations, etc.)
5. Exports data to Excel using pandas

### Dependencies
- **requests**: HTTP library for making web requests
- **beautifulsoup4**: HTML parsing library
- **pandas**: Data manipulation and Excel export
- **openpyxl**: Excel file format support
- **lxml**: XML/HTML parser (faster parsing)

## Limitations

- Google Scholar does not provide an official API
- Results may vary based on your location
- Some papers may not have complete metadata
- Citation counts may not be real-time
- Rate limiting may affect large requests

## Future Enhancements

Potential improvements:
- Support for other academic databases (PubMed, arXiv, IEEE)
- PDF download functionality
- Citation export formats (BibTeX, RIS)
- Advanced filtering (date range, author, journal)
- GUI interface

## License

This tool is provided as-is for educational and research purposes. Users are responsible for complying with Google Scholar's terms of service and applicable laws.

## Contributing

Suggestions and improvements are welcome! Some areas for contribution:
- Error handling improvements
- Support for additional databases
- Export format options
- Better citation parsing

## Disclaimer

This scraper is designed to be respectful and ethical. However:
- Web scraping may violate terms of service
- Academic databases change their HTML structure frequently
- Use responsibly and at your own risk
- Always verify data accuracy
- Respect intellectual property rights

---

**Happy Researching! 📚🔬**
