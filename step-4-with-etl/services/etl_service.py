"""Step 4: ETL service for Excel file processing.

Learn: How to process Excel files with pandas, validate files, and transform data.
"""

from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime

import pandas as pd
from config.settings import get_settings


class ETLService:
    """Service for Extract, Transform, Load operations on Excel files."""

    def __init__(self):
        """Initialize ETL service."""
        self.settings = get_settings()
        self.upload_dir = Path(self.settings.upload_dir)
        self.processed_dir = Path(self.settings.processed_dir)

        # Create directories if they don't exist
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)

    def validate_file(self, file_path: Path) -> Dict[str, Any]:
        """Validate Excel file before processing."""
        if not file_path.exists():
            raise ValueError(f"File not found: {file_path}")

        # Check file extension
        if file_path.suffix.lower() not in [".xlsx", ".xls"]:
            raise ValueError(f"Invalid file type. Expected .xlsx or .xls")

        # Check file size
        file_size_mb = file_path.stat().st_size / (1024 * 1024)
        if file_size_mb > self.settings.etl_max_file_size_mb:
            raise ValueError(f"File too large: {file_size_mb:.2f} MB")

        # Try to read file to validate it's a valid Excel file
        try:
            excel_file = pd.ExcelFile(file_path)
            sheet_names = excel_file.sheet_names
        except Exception as e:
            raise ValueError(f"Invalid Excel file format: {str(e)}")

        return {
            "valid": True,
            "file_size_mb": file_size_mb,
            "sheet_names": sheet_names,
            "total_sheets": len(sheet_names),
        }

    def extract_sheets(self, file_path: Path) -> Dict[str, pd.DataFrame]:
        """Extract all sheets from Excel file."""
        excel_file = pd.ExcelFile(file_path)
        sheets = {}

        for sheet_name in excel_file.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            sheets[sheet_name] = df

        return sheets

    def transform_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform DataFrame (basic cleaning)."""
        # Remove completely empty rows
        transformed_df = df.dropna(how='all')
        return transformed_df

    def load_to_dict(self, df: pd.DataFrame) -> list:
        """Load DataFrame to list of dictionaries."""
        return df.to_dict(orient="records")

    def process_file(self, file_path: Path) -> Dict[str, Any]:
        """Complete ETL pipeline: Extract, Transform, Load."""
        # Validate
        validation = self.validate_file(file_path)

        # Extract
        sheets_data = self.extract_sheets(file_path)

        # Transform and Load
        result = {
            "file_name": file_path.name,
            "processed_at": datetime.utcnow().isoformat(),
            "sheets": {},
        }

        for name, df in sheets_data.items():
            transformed_df = self.transform_data(df)
            records = self.load_to_dict(transformed_df)

            result["sheets"][name] = {
                "rows": len(transformed_df),
                "columns": list(transformed_df.columns),
                "data": records,
            }

        return result

    def get_file_metadata(self, file_path: Path) -> Dict[str, Any]:
        """Get metadata about an Excel file without loading all data."""
        validation = self.validate_file(file_path)
        excel_file = pd.ExcelFile(file_path)

        metadata = {
            "file_name": file_path.name,
            "file_size_mb": validation["file_size_mb"],
            "sheet_names": excel_file.sheet_names,
            "total_sheets": len(excel_file.sheet_names),
            "sheets_info": {},
        }

        for sheet_name in excel_file.sheet_names:
            df_sample = pd.read_excel(file_path, sheet_name=sheet_name, nrows=100)
            metadata["sheets_info"][sheet_name] = {
                "columns": list(df_sample.columns),
                "sample_rows": len(df_sample),
            }

        return metadata

