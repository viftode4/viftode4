"""Repro for the issue "Use subprocess.run and PGPASSWORD for client in postgres backend".

The issue asks that the PostgreSQL shell client pass the password to psql through
a custom environment given to subprocess.run (PGPASSWORD in env), instead of
mutating the process environment and calling a different subprocess helper.

Exit 1 (AssertionError or exception) while the bug is present; exit 0 once
runshell() hands PGPASSWORD to subprocess.run via env=.
"""
import inspect
import os
import subprocess
import sys
from types import SimpleNamespace

try:  # Django 2.x+ package name
    from django.db.backends.postgresql.client import DatabaseClient  # noqa: E402
except ImportError:  # older name used in the issue text
    from django.db.backends.postgres.client import DatabaseClient  # noqa: E402

PASSWORD = "repro-secret-pw"


def main():
    calls = []

    def fake_run(args, *a, **kw):
        calls.append(("run", list(args), kw))
        return subprocess.CompletedProcess(args, 0)

    def fake_check_call(args, *a, **kw):
        calls.append(("check_call", list(args), kw))
        return 0

    def fake_call(args, *a, **kw):
        calls.append(("call", list(args), kw))
        return 0

    def fake_popen(args, *a, **kw):
        raise AssertionError("client must not use Popen directly")

    settings_dict = {
        "NAME": "repro_db",
        "USER": "repro_user",
        "PASSWORD": PASSWORD,
        "HOST": "localhost",
        "PORT": "5432",
        "OPTIONS": {},
    }
    client = DatabaseClient(SimpleNamespace(settings_dict=settings_dict))

    saved_env = os.environ.pop("PGPASSWORD", None)
    real = (subprocess.run, subprocess.check_call, subprocess.call, subprocess.Popen)
    subprocess.run = fake_run
    subprocess.check_call = fake_check_call
    subprocess.call = fake_call
    subprocess.Popen = fake_popen
    try:
        if list(inspect.signature(client.runshell).parameters):
            client.runshell([])
        else:
            client.runshell()
        leaked = os.environ.get("PGPASSWORD")
    finally:
        subprocess.run, subprocess.check_call, subprocess.call, subprocess.Popen = real
        if saved_env is None:
            os.environ.pop("PGPASSWORD", None)
        else:
            os.environ["PGPASSWORD"] = saved_env

    runs = [c for c in calls if c[0] == "run"]
    assert runs, "subprocess.run was not used to start psql; calls were %r" % (calls,)
    env = runs[0][2].get("env")
    assert env is not None, "subprocess.run was called without a custom env"
    assert env.get("PGPASSWORD") == PASSWORD, (
        "PGPASSWORD missing from the env passed to subprocess.run: %r" % (env,)
    )
    assert leaked is None, "PGPASSWORD was written into os.environ instead of the subprocess env"
    return 0


if __name__ == "__main__":
    sys.exit(main())
