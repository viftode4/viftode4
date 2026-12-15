"""Reproduces django__django-11734: OuterRef inside exclude() or ~Q() is not
resolved against the outer query, so evaluating the outer queryset raises
ValueError("This queryset contains a reference to an outer query ...").

Exit 1 (AssertionError) while the bug is present, exit 0 once it is fixed.
"""
import django
from django.conf import settings

settings.configure(
    DATABASES={
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": ":memory:",
        }
    },
    INSTALLED_APPS=[],
)
django.setup()

from django.db import connection, models  # noqa: E402
from django.db.models import Exists, OuterRef, Q  # noqa: E402


class Number(models.Model):
    class Meta:
        app_label = "repro"


class Tag(models.Model):
    category = models.ForeignKey(Number, on_delete=models.CASCADE)

    class Meta:
        app_label = "repro"


class Item(models.Model):
    tags = models.ManyToManyField(Tag)

    class Meta:
        app_label = "repro"


def create_tables():
    with connection.schema_editor() as editor:
        for model in (Number, Tag, Item):
            editor.create_model(model)


def check(label, queryset):
    try:
        # print(qs) in the issue evaluates the queryset; repr() does the same.
        repr(queryset)
    except ValueError as exc:
        raise AssertionError(f"{label} raised ValueError: {exc}") from exc


def main():
    create_tables()

    # filter(): works in the issue
    check(
        "filter()",
        Number.objects.annotate(
            foo=Exists(Item.objects.filter(tags__category_id=OuterRef("pk")))
        ).filter(foo=True),
    )

    # exclude(): crashes in the issue
    check(
        "exclude()",
        Number.objects.annotate(
            foo=Exists(Item.objects.exclude(tags__category_id=OuterRef("pk")))
        ).filter(foo=True),
    )

    # filter(~Q()): crashes in the issue
    check(
        "filter(~Q())",
        Number.objects.annotate(
            foo=Exists(
                Item.objects.filter(~Q(tags__category_id=OuterRef("pk")))
            )
        ).filter(foo=True),
    )


if __name__ == "__main__":
    main()
    print("OK: OuterRef in exclude()/~Q() resolves correctly")
