"""
Data Ingestion Orchestration Module (Pipeline).

Acts as the factory manager: it connects the three machines
(Decompressor -> Hunter -> Filter) and makes the project flow from the .zip
file to the final list of useful files.
"""

import logging

from dephunter.ingestion.decompressor import extract_project
from dephunter.ingestion.path_hunter import hunt_paths
from dephunter.ingestion.filter import file_filter
from dephunter.constants import DEFAULT_PATHS_TO_IGNORE

# Configura um "gravador" de logs para este arquivo específico
logger = logging.getLogger(__name__)


def run_ingestion(
    zip_path: str, custom_paths_to_ignore: list[str] | None = None
) -> dict[str, list[str]]:
    """
    Orchestrates the entire ingestion stage of a .zip project.

    Args:
        zip_path (str): The absolute path to the .zip file to be analyzed.
        custom_paths_to_ignore (list[str] | None, optional): Custom list of folders 
            to ignore from the GUI. If None, the default list is used.

    Returns:
        dict[str, list[str]]: A dictionary containing file paths divided by category.
    """
        
    paths_to_ignore = (
        custom_paths_to_ignore 
        if custom_paths_to_ignore is not None 
        else DEFAULT_PATHS_TO_IGNORE
    )

    logger.info(f"1. Extracting project '{zip_path}' to temporary folder...")
    extracted_folder = extract_project(zip_path)

    logger.info("2. Hunting all project files...")
    all_found_paths = hunt_paths(extracted_folder)

    logger.info("3. Filtering unwanted directories and extensions...")
    final_files = file_filter(all_found_paths, paths_to_ignore)

    logger.info("Ingestion completed successfully!")
    
    return final_files