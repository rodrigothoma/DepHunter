"""
Main entry point for DepHunter.
Links Ingestion, Parsing, and Analysis in a single pipeline.
"""

from typing import Any
from dephunter import (
    run_ingestion,
    run_parsing,
    run_analysis,
)


def run_dephunter(zip_path: str, custom_paths_to_ignore: list[str] | None = None) -> dict[str, Any]:
    """
    Executes the complete DepHunter pipeline: ingestion, parsing, and analysis.

    Args:
        zip_path (str): The path to the ZIP file or directory to be analyzed.
        custom_paths_to_ignore (list[str] | None, optional): Additional paths to ignore 
            during ingestion. Defaults to None.

    Returns:
        dict[str, Any]: The final analysis report containing zombies, ghosts, 
            outdated packages, and shadowed modules.
    """
    print("🚀 STARTING DEP HUNTER 🚀\n")

    # 1. INGESTION
    print("📦 Phase 1: File Ingestion...")
    categorized_files = run_ingestion(
        zip_path, custom_paths_to_ignore=custom_paths_to_ignore
    )

    # 2. PARSING
    print("\n📖 Phase 2: Reading code and dependencies...")
    extracted_data = run_parsing(categorized_files)

    # 3. ANALYSIS
    print("\n🔬 Phase 3: Cross-referencing data...")
    report = run_analysis(
        project_name=extracted_data.get("project_name", "unknown_project"),
        declared_dependencies_list=extracted_data["declared_deps"],
        installed_versions_dict=extracted_data["installed_versions"],
        used_dependencies_raw=extracted_data["raw_imports"],
        import_map=extracted_data["import_map"],
        dynamic_local_modules=extracted_data.get("dynamic_local_modules", set()),
    )

    # FINAL REPORT - CLI Output
    print("\n===============================================")
    print("📊 FINAL DEPENDENCY REPORT - DEPHUNTER")
    print("===============================================")
    print(
        f"📁 Analyzed Project: {extracted_data.get('project_name', 'Name not found')}\n"
    )

    shadows = extracted_data.get("shadowed_modules", set())
    if shadows:
        print("⚠️  WARNING: MODULE SHADOWING DETECTED!")
        for shadow in shadows:
            print(
                f"  -> You have a local file/folder named '{shadow}' that is blocking a PyPI package!"
            )
        print()

    print("🧟 ZOMBIES (Declared in config, but NEVER used):")
    if report["zombies"]:
        for zombie in report["zombies"]:
            # Agora 'zombie' é um dicionário com metadados
            size_kb = zombie.get('size_bytes', 0) / 1024
            raw_date = zombie.get('upload_date', 'N/A')
            date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
            print(f"  -> {zombie['package']} (Size: {size_kb:.2f} KB, Date: {date_str})")
    else:
        print("  (✅ No zombies found! The configuration is clean.)")

    print("\n👻 GHOSTS (Used in code, but NOT declared):")
    if report["ghosts"]:
        for ghost in report["ghosts"]:
            # Agora 'ghosts' é uma lista de dicionários, não mais um dict direto
            size_kb = ghost.get('size_bytes', 0) / 1024
            raw_date = ghost.get('upload_date', 'N/A')
            date_str = raw_date[:10] if raw_date != "N/A" else "N/A"
            print(f"  -> {ghost['package']} (Size: {size_kb:.2f} KB, Date: {date_str})")
            for file in ghost.get('files', []):
                print(f"      📍 Found in: {file}")
    else:
        print("  (✅ No ghosts found! Dependencies are correct.)")

    print("\n⏳ OUTDATED (Based on PyPI):")
    if report["outdated"]:
        for out in report["outdated"]:
            if out.get("status") == "not_found":
                print(f"  -> {out['package']}: (❌ Not found on PyPI)")
            elif out.get("status") == "connection_error":
                print(f"  -> {out['package']}: (⚠️ PyPI connection error)")
            else:
                date_str = out.get('upload_date', 'N/A')[:10]
                print(
                    f"  -> {out['package']}: {out['current_version']} ➡️  {out['latest_version']} (Upload: {date_str})"
                )
    else:
        print("  (✅ Everything up-to-date or versions not specified.)")
    print("===============================================\n")

    report["shadowed_modules"] = list(shadows)
    return report