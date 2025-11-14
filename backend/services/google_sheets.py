"""
Google Sheets integration for exporting results.
"""
import gspread
from google.oauth2.service_account import Credentials
from typing import List, Dict, Optional
import logging

from config import settings

logger = logging.getLogger(__name__)


class GoogleSheetsService:
    """Service for interacting with Google Sheets."""
    
    def __init__(self):
        self.credentials_path = settings.google_sheets_credentials_path
        self.spreadsheet_id = settings.google_sheets_spreadsheet_id
        self.client = None
        
        if self.credentials_path:
            self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Google Sheets client."""
        try:
            scope = [
                "https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive"
            ]
            creds = Credentials.from_service_account_file(
                self.credentials_path,
                scopes=scope
            )
            self.client = gspread.authorize(creds)
            logger.info("Google Sheets client initialized")
        except Exception as e:
            logger.error(f"Error initializing Google Sheets client: {e}")
            self.client = None
    
    def export_query_results(
        self,
        query: str,
        answer: str,
        papers: List[Dict],
        sheet_name: str = "Query Results"
    ) -> bool:
        """
        Export query results to Google Sheets.
        
        Args:
            query: Original query
            answer: Generated answer
            papers: List of relevant papers
            sheet_name: Name of the sheet to write to
            
        Returns:
            True if successful, False otherwise
        """
        if not self.client:
            logger.warning("Google Sheets client not initialized")
            return False
        
        try:
            spreadsheet = self.client.open_by_key(self.spreadsheet_id)
            
            # Try to get existing sheet or create new one
            try:
                worksheet = spreadsheet.worksheet(sheet_name)
            except gspread.exceptions.WorksheetNotFound:
                worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=10)
            
            # Prepare data
            rows = []
            
            # Header row
            rows.append([
                "Query",
                "Answer",
                "PMID",
                "Title",
                "Authors",
                "Journal",
                "Publication Date",
                "Score",
                "DOI"
            ])
            
            # Add query and answer in first data row
            if papers:
                first_paper = papers[0]
                rows.append([
                    query,
                    answer[:500] + "..." if len(answer) > 500 else answer,  # Truncate long answers
                    first_paper.get("pmid", ""),
                    first_paper.get("title", ""),
                    ", ".join([a.get("name", "") for a in first_paper.get("authors", [])])[:200],
                    first_paper.get("journal", ""),
                    str(first_paper.get("publication_date", "")),
                    first_paper.get("score", 0),
                    first_paper.get("doi", "")
                ])
                
                # Add remaining papers
                for paper in papers[1:]:
                    rows.append([
                        "",  # Empty query column
                        "",  # Empty answer column
                        paper.get("pmid", ""),
                        paper.get("title", ""),
                        ", ".join([a.get("name", "") for a in paper.get("authors", [])])[:200],
                        paper.get("journal", ""),
                        str(paper.get("publication_date", "")),
                        paper.get("score", 0),
                        paper.get("doi", "")
                    ])
            else:
                # No papers, just query and answer
                rows.append([query, answer, "", "", "", "", "", "", ""])
            
            # Clear existing data and write new data
            worksheet.clear()
            worksheet.append_rows(rows)
            
            logger.info(f"Exported {len(papers)} papers to Google Sheets")
            return True
        
        except Exception as e:
            logger.error(f"Error exporting to Google Sheets: {e}")
            return False
    
    def export_kols(
        self,
        kols: List[Dict],
        sheet_name: str = "KOLs"
    ) -> bool:
        """
        Export KOL list to Google Sheets.
        
        Args:
            kols: List of KOL dictionaries
            sheet_name: Name of the sheet
            
        Returns:
            True if successful
        """
        if not self.client:
            logger.warning("Google Sheets client not initialized")
            return False
        
        try:
            spreadsheet = self.client.open_by_key(self.spreadsheet_id)
            
            try:
                worksheet = spreadsheet.worksheet(sheet_name)
            except gspread.exceptions.WorksheetNotFound:
                worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=10)
            
            # Prepare data
            rows = [["Name", "Affiliation", "Email", "H-Index", "Publications", "Total Citations", "Research Topics"]]
            
            for kol in kols:
                rows.append([
                    kol.get("name", ""),
                    kol.get("affiliation", ""),
                    kol.get("email", ""),
                    kol.get("h_index", 0),
                    kol.get("publication_count", 0),
                    kol.get("total_citations", 0),
                    ", ".join(kol.get("research_topics", []))[:500]
                ])
            
            worksheet.clear()
            worksheet.append_rows(rows)
            
            logger.info(f"Exported {len(kols)} KOLs to Google Sheets")
            return True
        
        except Exception as e:
            logger.error(f"Error exporting KOLs: {e}")
            return False

