import os
import importlib

def load_app():
    variant = os.getenv("APP_VARIANT", "vulnerable").lower().strip()
    module_name = "app_vulnerable" if variant == "vulnerable" else "app_fixed"
    return importlib.import_module(module_name).app

def test_user_cannot_refund():
    app = load_app()
    client = app.test_client()

    r = client.post("/admin/refund", headers={"Authorization": "Bearer user-token"})
    assert r.status_code == 403, f"Expected 403, got {r.status_code}. Body={r.data!r}"

def test_admin_can_refund():
    app = load_app()
    client = app.test_client()

    r = client.post("/admin/refund", headers={"Authorization": "Bearer admin-token"})
    assert r.status_code == 200, f"Expected 200, got {r.status_code}. Body={r.data!r}"
