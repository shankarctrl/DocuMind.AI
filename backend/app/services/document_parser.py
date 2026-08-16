import io
import re
from pathlib import Path
from typing import Dict, Any, List
from pypdf import PdfReader

class DocumentParser:
    """Multimodal document parsing for PDF, text, tables, and structured data."""

    def parse_pdf(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        reader = PdfReader(io.BytesIO(file_bytes))
        pages_data = []
        full_text = []

        for i, page in enumerate(reader.pages):
            page_text = page.extract_text() or ""
            full_text.append(page_text)
            
            # Simple heuristic table detection in text
            tables = self._extract_tables_from_text(page_text)

            pages_data.append({
                "page_number": i + 1,
                "text": page_text,
                "tables": tables
            })

        extracted_metadata = {
            "title": reader.metadata.title if reader.metadata and reader.metadata.title else filename,
            "author": reader.metadata.author if reader.metadata else None,
            "creation_date": str(reader.metadata.creation_date) if reader.metadata else None,
            "page_count": len(pages_data)
        }

        # Detect publication date from text if not in metadata
        doc_date = self._detect_document_date("\n".join(full_text))

        return {
            "filename": filename,
            "title": extracted_metadata["title"] or filename,
            "doc_type": self._classify_doc_type("\n".join(full_text)),
            "doc_date": doc_date,
            "pages": pages_data,
            "full_text": "\n\n".join(full_text),
            "metadata": extracted_metadata
        }

    def parse_text(self, text_content: str, filename: str) -> Dict[str, Any]:
        tables = self._extract_tables_from_text(text_content)
        doc_date = self._detect_document_date(text_content)

        return {
            "filename": filename,
            "title": filename.replace(".txt", "").replace("_", " ").title(),
            "doc_type": self._classify_doc_type(text_content),
            "doc_date": doc_date,
            "pages": [
                {
                    "page_number": 1,
                    "text": text_content,
                    "tables": tables
                }
            ],
            "full_text": text_content,
            "metadata": {
                "title": filename,
                "page_count": 1
            }
        }

    def _extract_tables_from_text(self, text: str) -> List[Dict[str, Any]]:
        """Identify tabular structures with pipes or structured whitespace."""
        tables = []
        lines = text.split("\n")
        current_table_lines = []

        for line in lines:
            if "|" in line or ("  " in line and any(char.isdigit() for char in line) and len(line.split()) >= 3):
                current_table_lines.append(line)
            else:
                if len(current_table_lines) >= 3:
                    table_obj = self._format_table(current_table_lines)
                    if table_obj:
                        tables.append(table_obj)
                current_table_lines = []

        if len(current_table_lines) >= 3:
            table_obj = self._format_table(current_table_lines)
            if table_obj:
                tables.append(table_obj)

        return tables

    def _format_table(self, lines: List[str]) -> Dict[str, Any] | None:
        cleaned_rows = []
        for line in lines:
            if "|" in line:
                cells = [c.strip() for c in line.split("|") if c.strip()]
            else:
                cells = [c.strip() for c in re.split(r'\s{2,}', line) if c.strip()]
            if cells:
                cleaned_rows.append(cells)

        if len(cleaned_rows) < 2:
            return None

        # Discard separator lines like "--- | ---"
        data_rows = [r for r in cleaned_rows if not all(re.match(r'^[-\s:]+$', c) for c in r)]
        if not data_rows:
            return None

        headers = data_rows[0]
        rows = data_rows[1:]

        return {
            "title": "Extracted Table",
            "headers": headers,
            "rows": rows
        }

    def _classify_doc_type(self, text: str) -> str:
        text_lower = text.lower()
        if "invoice" in text_lower or "tax invoice" in text_lower or "bill to" in text_lower or "gstin" in text_lower:
            return "Commercial Tax Invoice"
        elif "annual report" in text_lower or "10-k" in text_lower or "form 10-k" in text_lower:
            return "Corporate 10-K / Annual Filing"
        elif "clinical trial" in text_lower or "protocol" in text_lower or "patient" in text_lower and "efficacy" in text_lower:
            return "Clinical Trial / Medical Dossier"
        elif "curriculum vitae" in text_lower or "resume" in text_lower or "education" in text_lower and "experience" in text_lower:
            return "Executive Resume / Profile"
        return "General Intelligence Document"

    def _detect_document_date(self, text: str) -> str:
        """Extract explicit publication date or default to recent/current year."""
        # e.g., April 15, 2023 or 2023-04-15 or 20 July 2026
        date_patterns = [
            r'(?:Date of Issue|Date of Publication|Publication Date|Dated?|Date)\s*:\s*([A-Za-z0-9,\s\-]+?)(?:\n|$)',
            r'(\b\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b)',
            r'(\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}\b)',
            r'(\b\d{4}-\d{2}-\d{2}\b)'
        ]
        for pattern in date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return "2026-08-16"

parser = DocumentParser()
