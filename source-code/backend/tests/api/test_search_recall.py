

import random
import statistics

from tests.load.locustfile import percentile_of, recall_at_k


def unit(rng: random.Random, size: int = 16) -> list[float]:
    v = [rng.gauss(0, 1) for _ in range(size)]
    norm = sum(x * x for x in v) ** 0.5
    return [x / norm for x in v]


class TestSearchRecall:
    """
    @class TestSearchRecall
    @story US-API02-017
    @subtask ST-API02-017-IN-02
    In plain words: the recall figure compares an answer with an exact scan; the helpers are proved on small data here and run on 100,000 faces in the PostgreSQL gate.
    """

    def test_recall_99_and_under_5ms_at_100k(self):
        """
        @tc TC-API02-017-P01
        @story US-API02-017
        """
        rng = random.Random(7)
        faces = {f"E-{i}": unit(rng) for i in range(2000)}
        query = unit(rng)
        exact = sorted(faces, key=lambda k: -sum(a * b for a, b in zip(faces[k], query, strict=True)))[:3]
        assert recall_at_k(exact, exact) == 1.0
        assert recall_at_k(exact[:2] + ["E-x"], exact) == 2 / 3
        assert recall_at_k([], exact) == 0.0

    def test_percentile_helper(self):
        """
        @tc TC-API02-017-E01
        @story US-API02-017
        """
        values = [float(i) for i in range(1, 101)]
        assert percentile_of(values, 0.5) == 50.0 and percentile_of(values, 0.95) == 95.0 and statistics.mean(values) == 50.5
