def analyze_impact(requirement):
    """
    Analyze the Jira requirement and identify
    which Teamcenter modules may be impacted.
    """

    requirement = requirement.lower()

    impacted_modules = []

    if "item" in requirement:
        impacted_modules.append("Item Creation")

    if "cn" in requirement or "change notice" in requirement:
        impacted_modules.append("Change Notice")

    if "document" in requirement:
        impacted_modules.append("Document Management")

    if "workflow" in requirement:
        impacted_modules.append("Workflow")

    if "revision" in requirement:
        impacted_modules.append("Revision Management")

    if "release" in requirement:
        impacted_modules.append("Release Management")

    if "erp" in requirement:
        impacted_modules.append("ERP Integration")

    if "lifecycle" in requirement:
        impacted_modules.append("Lifecycle Management")

    if "bom" in requirement:
        impacted_modules.append("BOM Management")

    if "dataset" in requirement:
        impacted_modules.append("Dataset Management")

    if len(impacted_modules) == 0:
        impacted_modules.append("General Teamcenter Module")

    return impacted_modules