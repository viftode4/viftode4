"""Reproduces django__django-11141: migrations directories without __init__.py
(implicit namespace packages, no __file__) should still be loaded by Django.

Exit 1 (AssertionError/exception) while the bug is present; exit 0 once fixed.
"""
import os
import shutil
import sys
import tempfile

import django
from django.conf import settings

APP_LABEL = "reproapp11141"

tmp_root = tempfile.mkdtemp(prefix="repro11141_")
try:
    # A regular app package whose migrations/ directory has NO __init__.py.
    app_dir = os.path.join(tmp_root, APP_LABEL)
    mig_dir = os.path.join(app_dir, "migrations")
    os.makedirs(mig_dir)
    with open(os.path.join(app_dir, "__init__.py"), "w") as f:
        f.write("")
    with open(os.path.join(mig_dir, "0001_initial.py"), "w") as f:
        f.write(
            "from django.db import migrations\n\n"
            "class Migration(migrations.Migration):\n"
            "    initial = True\n"
            "    dependencies = []\n"
            "    operations = []\n"
        )
    sys.path.insert(0, tmp_root)

    settings.configure(
        INSTALLED_APPS=[APP_LABEL],
        DATABASES={},
    )
    django.setup()

    from django.db.migrations.loader import MigrationLoader

    # connection=None: no database needed to load migrations from disk.
    loader = MigrationLoader(None, ignore_no_migrations=True)

    # The migrations package has no __file__ (namespace package) but has __path__.
    import importlib
    mod = importlib.import_module(APP_LABEL + ".migrations")
    assert getattr(mod, "__file__", None) is None, "expected namespace package"
    assert list(mod.__path__), "expected __path__ to be populated"

    assert APP_LABEL not in loader.unmigrated_apps, (
        "app with namespace migrations package was treated as unmigrated"
    )
    assert APP_LABEL in loader.migrated_apps, (
        "app with namespace migrations package was not loaded as migrated"
    )
    assert (APP_LABEL, "0001_initial") in loader.disk_migrations, (
        "migration 0001_initial was not discovered on disk"
    )
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)
