"""Test two deadlines when a portal records dates in UTC.

Author: Adrian Dunkley
Run with Python 3.10 or later. The exercise contains invented programme rules.
"""

# %% [markdown]
# # Test two deadlines when a portal records dates in UTC
#
# By Adrian Dunkley · [Notice case](README.md) · [Python copy](practice.py)
#
# Use the second notice, F1 to F3. In this exercise the programme office
# supplies its local clock offset as UTC minus four hours. The portal records
# times in UTC and accepts a submission exactly at the stated cutoff.
# References require an existing, timely application. Decide what to do with a
# reference received on 4 June when the application arrived one second late.
#
# This checks a practice rule against example records. The programme office
# would have to verify the live clock settings, deadline policy and each
# source record before using them to resolve a real dispute.

# %%
from datetime import datetime, timedelta, timezone

local = timezone(timedelta(hours=-4))
application_close = datetime(2027, 6, 2, 16, tzinfo=local)
reference_close = datetime(2027, 6, 5, 16, tzinfo=local)


def instant(value):
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("The record needs an explicit UTC offset.")
    return stamp


def inspect_record(application, reference):
    """Explain the first rule that needs attention. Never change a record."""
    if application is None:
        return "Check the missing application record."
    arrival = instant(application)
    if arrival > application_close:
        return "Application after F1. F3 leaves the deadline unchanged."
    if reference is None:
        return "Application within F1. No reference record supplied."
    uploaded = instant(reference)
    if uploaded < arrival:
        return "Check the event order with the programme office."
    if uploaded > reference_close:
        return "Application within F1. Reference after F2."
    return "Both within the stated deadlines."


# %% [markdown]
# ## Test the boundaries
#
# Identify the local time of the first application before running the cell.
# The final two rows distinguish a missing record from a late one.

# %%
on_time = "2027-06-02T20:00:00+00:00"
late = "2027-06-02T20:00:01+00:00"
ref_on_time = "2027-06-05T20:00:00+00:00"
ref_late = "2027-06-05T20:00:01+00:00"
print("First submission in local time", instant(on_time).astimezone(local))
for number, pair in enumerate([
    (on_time, ref_on_time),
    (late, "2027-06-04T14:00:00+00:00"),
    (on_time, ref_late),
    (None, ref_on_time),
    (on_time, None),
], 1):
    print(number, inspect_record(*pair))

# %% [markdown]
# ## Explain the difference
#
# At 20:00 UTC the exercise clock reads 16:00. Row 1 falls exactly on
# both cutoffs. In row 2 an early reference cannot repair the late application.
# Row 3 shows the reverse problem. Rows 4 and 5 need more evidence before
# anyone can say whether the missing event occurred.
#
# Try an event with no offset. Guessing the time zone could turn a valid
# application into a late one. Ask the portal owner for the recorded offset.
# Keep the notice editor responsible for deciding what applicants should read.

# %%
assert instant(on_time) == application_close
assert instant(ref_on_time) == reference_close
assert inspect_record(on_time, ref_on_time).startswith("Both within")
assert "after F1" in inspect_record(late, ref_on_time)
assert "after F2" in inspect_record(on_time, ref_late)
assert "missing" in inspect_record(None, ref_on_time)
assert "event order" in inspect_record(on_time, "2027-06-01T18:00:00+00:00")
try:
    inspect_record("2027-06-02T16:00:00", ref_on_time)
except ValueError as problem:
    print(problem)
else:
    raise AssertionError("Missing offset accepted.")
