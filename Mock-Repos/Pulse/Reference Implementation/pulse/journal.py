"""In-memory append log, partitioned by workshop."""
from collections import defaultdict


class Journal:
    def __init__(self):
        self._streams = defaultdict(list)

    def append(self, workshop, event):
        self._streams[workshop].append(event)

    def events(self, workshop):
        return tuple(self._streams.get(workshop, ()))

    def snapshot(self, workshop, through=None):
        latest = {}
        for event in self.events(workshop):
            if through is not None and event.at > through:
                continue
            prior = latest.get(event.lab)
            if prior is None or event.at >= prior.at:
                latest[event.lab] = event
        return latest
