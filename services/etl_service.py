"""ETL service for Excel file processing."""

import os
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Any, Iterator
from datetime import datetime

import pandas as pd
from utils.exceptions import ETLProcessingError, FileValidationError
from utils.logger import get_logger
from config.settings import get_settings

logger = get_logger(__name__)


class ETLService:
    """Service for Extract, Transform, Load operations on Excel files."""

    def __init__(self):
        """Initialize ETL service."""
        self.settings = get_settings()
        self.chunk_size = self.settings.etl_chunk_size
        self.max_file_size_mb = self.settings.etl_max_file_size_mb
        self.upload_dir = Path(self.settings.upload_dir)
        self.processed_dir = Path(self.settings.processed_dir)

        # Create directories if they don't exist
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)

    def validate_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Validate Excel file before processing.

        Args:
            file_path: Path to the Excel file

        Returns:
            Dictionary with validation results and metadata
        """
        if not file_path.exists():
            raise FileValidationError(f"File not found: {file_path}")

        # Check file size
        file_size_mb = file_path.stat().st_size / (1024 * 1024)
        if file_size_mb > self.max_file_size_mb:
            raise FileValidationError(
                f"File size ({file_size_mb:.2f} MB) exceeds maximum allowed size ({self.max_file_size_mb} MB)"
            )

        # Check file extension
        if file_path.suffix.lower() not in [".xlsx", ".xls"]:
            raise FileValidationError(f"Invalid file type. Expected .xlsx or .xls, got {file_path.suffix}")

        # Try to read file to validate it's a valid Excel file
        try:
            excel_file = pd.ExcelFile(file_path)
            sheet_names = excel_file.sheet_names
            total_rows = sum(
                pd.read_excel(file_path, sheet_name=name, nrows=0).shape[0]
                if pd.read_excel(file_path, sheet_name=name, nrows=1).shape[0] > 0
                else 0
                for name in sheet_names
            )
        except Exception as e:
            raise FileValidationError(f"Invalid Excel file format: {str(e)}")

        return {
            "valid": True,
            "file_size_mb": file_size_mb,
            "sheet_names": sheet_names,
            "total_sheets": len(sheet_names),
        }

    def extract_sheets(self, file_path: Path) -> Dict[str, pd.DataFrame]:
        """
        Extract all sheets from Excel file.

        Args:
            file_path: Path to the Excel file

        Returns:
            Dictionary mapping sheet names to DataFrames
        """
        try:
            logger.info("Extracting sheets from Excel file", file_path=str(file_path))
            excel_file = pd.ExcelFile(file_path)
            sheets = {}

            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                sheets[sheet_name] = df
                logger.info(
                    "Extracted sheet",
                    sheet_name=sheet_name,
                    rows=len(df),
                    columns=len(df.columns),
                )

            return sheets
        except Exception as e:
            logger.error("Failed to extract sheets", error=str(e), file_path=str(file_path))
            raise ETLProcessingError(f"Failed to extract sheets: {str(e)}")

    def extract_chunked(
        self, file_path: Path, sheet_name: Optional[str] = None
    ) -> Iterator[pd.DataFrame]:
        """
        Extract data from Excel file in chunks for memory efficiency.

        Args:
            file_path: Path to the Excel file
            sheet_name: Specific sheet to extract (None for first sheet)

        Yields:
            DataFrame chunks
        """
        try:
            excel_file = pd.ExcelFile(file_path)
            target_sheet = sheet_name or excel_file.sheet_names[0]

            logger.info(
                "Extracting data in chunks",
                file_path=str(file_path),
                sheet_name=target_sheet,
                chunk_size=self.chunk_size,
            )

            # Read in chunks
            chunk_iterator = pd.read_excel(
                file_path,
                sheet_name=target_sheet,
                chunksize=self.chunk_size,
            )

            for chunk_num, chunk in enumerate(chunk_iterator, 1):
                logger.debug("Processing chunk", chunk_num=chunk_num, rows=len(chunk))
                yield chunk

        except Exception as e:
            logger.error("Failed to extract chunks", error=str(e), file_path=str(file_path))
            raise ETLProcessingError(f"Failed to extract chunks: {str(e)}")

    def transform_data(self, df: pd.DataFrame, transformations: Optional[Dict[str, Any]] = None) -> pd.DataFrame:
        """
        Transform DataFrame according to specified rules.

        Args:
            df: Input DataFrame
            transformations: Dictionary of transformation rules

        Returns:
            Transformed DataFrame
        """
        if transformations is None:
            transformations = {}

        transformed_df = df.copy()

        # Apply transformations
        if "drop_na" in transformations and transformations["drop_na"]:
            transformed_df = transformed_df.dropna()

        if "fill_na" in transformations:
            transformed_df = transformed_df.fillna(transformations["fill_na"])

        if "rename_columns" in transformations:
            transformed_df = transformed_df.rename(columns=transformations["rename_columns"])

        if "drop_columns" in transformations:
            transformed_df = transformed_df.drop(columns=transformations["drop_columns"], errors="ignore")

        if "data_types" in transformations:
            for col, dtype in transformations["data_types"].items():
                if col in transformed_df.columns:
                    try:
                        transformed_df[col] = transformed_df[col].astype(dtype)
                    except Exception as e:
                        logger.warning("Failed to convert column type", column=col, error=str(e))

        logger.info("Transformed data", original_rows=len(df), transformed_rows=len(transformed_df))
        return transformed_df

    def load_to_dict(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        """
        Load DataFrame to list of dictionaries.

        Args:
            df: Input DataFrame

        Returns:
            List of dictionaries representing rows
        """
        return df.to_dict(orient="records")

    def process_file(
        self,
        file_path: Path,
        sheet_name: Optional[str] = None,
        transformations: Optional[Dict[str, Any]] = None,
        chunked: bool = False,
    ) -> Dict[str, Any]:
        """
        Complete ETL pipeline: Extract, Transform, Load.

        Args:
            file_path: Path to the Excel file
            sheet_name: Specific sheet to process (None for all sheets)
            transformations: Transformation rules
            chunked: Whether to process in chunks

        Returns:
            Dictionary with processed data and metadata
        """
        try:
            # Validate
            validation = self.validate_file(file_path)
            logger.info("File validated", validation=validation)

            # Extract
            if chunked:
                chunks = list(self.extract_chunked(file_path, sheet_name))
                all_data = pd.concat(chunks, ignore_index=True)
                sheets_data = {sheet_name or "default": all_data}
            else:
                sheets_data = self.extract_sheets(file_path)
                if sheet_name:
                    sheets_data = {sheet_name: sheets_data[sheet_name]}

            # Transform and Load
            result = {
                "file_name": file_path.name,
                "processed_at": datetime.utcnow().isoformat(),
                "sheets": {},
            }

            for name, df in sheets_data.items():
                transformed_df = self.transform_data(df, transformations)
                records = self.load_to_dict(transformed_df)

                result["sheets"][name] = {
                    "rows": len(transformed_df),
                    "columns": list(transformed_df.columns),
                    "data": records,
                }

            # Move file to processed directory
            processed_path = self.processed_dir / f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}_{file_path.name}"
            shutil.move(str(file_path), str(processed_path))
            result["processed_file_path"] = str(processed_path)

            logger.info("File processed successfully", file_name=file_path.name, sheets=list(result["sheets"].keys()))
            return result

        except Exception as e:
            logger.error("ETL processing failed", error=str(e), file_path=str(file_path))
            raise ETLProcessingError(f"ETL processing failed: {str(e)}")

    def get_file_metadata(self, file_path: Path) -> Dict[str, Any]:
        """
        Get metadata about an Excel file without loading all data.

        Args:
            file_path: Path to the Excel file

        Returns:
            Dictionary with file metadata
        """
        try:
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
                    "dtypes": {col: str(dtype) for col, dtype in df_sample.dtypes.items()},
                }

            return metadata
        except Exception as e:
            logger.error("Failed to get file metadata", error=str(e))
            raise ETLProcessingError(f"Failed to get metadata: {str(e)}")

