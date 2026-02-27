import threading
from collections import defaultdict
from statistics import mean


class Store:
    """Thread-safe in-memory store for submissions.

    Each submission is a dict: {"date": "YYYY-MM-DD", "nurse": int, "physician": int}
    """

    def __init__(self):
        self._lock = threading.Lock()
        self._submissions = []

    def add_submission(self, submission):
        with self._lock:
            self._submissions.append(submission.copy())

    def list_submissions(self):
        with self._lock:
            return list(self._submissions)

    def clear(self):
        with self._lock:
            self._submissions.clear()

    def get_averages_by_date(self):
        with self._lock:
            groups = defaultdict(list)
            for s in self._submissions:
                groups[s['date']].append(s)

        dates = sorted(groups.keys())
        nurse_avgs = []
        physician_avgs = []
        for d in dates:
            nurses = [s['nurse'] for s in groups[d]]
            physicians = [s['physician'] for s in groups[d]]
            nurse_avgs.append(round(mean(nurses), 2))
            physician_avgs.append(round(mean(physicians), 2))

        return dates, nurse_avgs, physician_avgs
