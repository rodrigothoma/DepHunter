"""
Main entry point for DepHunter.
Links Ingestion, Parsing, and Analysis in a single pipeline.
"""

from dephunter import (
    run_ingestion,
    run_parsing,
    run_analysis,
)


def run_dephunter(zip_path: str, custom_paths_to_ignore: list[str] = None) -> dict:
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

    # FINAL REPORT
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
            print(f"  -> {zombie}")
    else:
        print("  (✅ No zombies found! The configuration is clean.)")

    print("\n👻 GHOSTS (Used in code, but NOT declared):")
    if report["ghosts"]:
        for ghost, files in report["ghosts"].items():
            print(f"  -> {ghost}")
            for file in files:
                print(f"      📍 Found in: {file}")
    else:
        print("  (✅ No ghosts found! Dependencies are correct.)")

    print("\n⏳ OUTDATED (Based on PyPI):")
    if report["outdated"]:
        for out in report["outdated"]:
            if out.get("status") == "not_found":
                print(f"  -> {out['package']}: (❌ Not found on PyPI)")
            else:
                print(
                    f"  -> {out['package']}: {out['current_version']} ➡️  {out['latest_version']} (Upload: {out['upload_date'][:10]})"
                )
    else:
        print("  (✅ Everything up-to-date or versions not specified.)")
    print("===============================================\n")

    report["shadowed_modules"] = list(shadows)
    return report
