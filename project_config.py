"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    56: project("Enterprise Business Continuity Management Platform", "Record continuity exercises and recovery performance.",
                [field("scenario", "Disruption scenario"), field("target", "Recovery target (hours)", "number", default=8),
                 field("actual", "Exercise recovery time (hours)", "number", default=6), DATE, STATUS], "continuity"),
}

# Additional workflow fields
PROJECTS[56]["fields"].extend([
    field('exercise_date', 'Exercise date', 'date', (), ''),
    field('outcome', 'Exercise outcome', 'select', ('Planned', 'Passed', 'Needs improvement'), 'Planned'),
    field('actions', 'Follow-up actions', 'long', (), ''),
])
