from services.hs_service import get_category
from services.standards_service import get_standards
from services.saber_service import check_saber

def run_compliance(data):
    product = data.get("product")
    market = data.get("market", "KSA")
    docs = data.get("documents", [])

    category = get_category(product)
    standards = get_standards(category)
    saber_required = check_saber(category, market)

    missing = []

    if "Test Report" not in docs:
        missing.append("Test Report")

    if saber_required and "SABER Certificate" not in docs:
        missing.append("SABER Certificate")

    return {
        "category": category,
        "standards": standards,
        "missing": missing,
        "status": "PASS" if not missing else "FAIL"
    }