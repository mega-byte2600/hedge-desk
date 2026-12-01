"""Tests for hedge_desk.sqlite_thread — the thread-safety helpers behind the
SQLite-backed membership/broker stores.

Regression context (module docstring): a store built while handling one
request raised ``ProgrammingError`` as soon as another thread touched the
same connection, surfacing as an HTTP 500 on sign-in under any real
concurrency. These tests pin the contract: cross-thread use works, public
methods are serialized, and guarded methods may call each other (the lock
is re-entrant).

Deterministic by design: fixed thread counts and fixed iteration counts,
no sleeps, no timing assertions. The only timeout is a join guard so a
re-entrancy regression fails the test instead of hanging the suite.
"""

import threading

from hedge_desk.sqlite_thread import new_lock, open_connection, serialized, thread_safe


def test_open_connection_usable_from_another_thread(tmp_path):
    db_path = str(tmp_path / "store.db")
    conn = open_connection(db_path)
    conn.execute("CREATE TABLE kv (k TEXT PRIMARY KEY, v INTEGER)")
    conn.execute("INSERT INTO kv VALUES ('a', 1)")
    conn.commit()

    errors = []

    def write_from_worker():
        try:
            conn.execute("INSERT INTO kv VALUES ('b', 2)")
            conn.commit()
        except Exception as exc:  # pragma: no cover - failure path
            errors.append(exc)

    worker = threading.Thread(target=write_from_worker)
    worker.start()
    worker.join(timeout=5)
    assert not worker.is_alive()
    assert errors == []

    rows = conn.execute("SELECT k, v FROM kv ORDER BY k").fetchall()
    assert rows == [("a", 1), ("b", 2)]
    conn.close()


@thread_safe
class Counter:
    def __init__(self):
        self._lock = new_lock()
        self.value = 0

    def increment(self):
        self.value += 1

    def add(self, amount):
        for _ in range(amount):
            self.increment()

    def _helper(self):
        return "private"


def test_thread_safe_serializes_concurrent_increments():
    counter = Counter()
    threads = 8
    per_thread = 125
    barrier = threading.Barrier(threads)

    def work():
        barrier.wait(timeout=5)
        counter.add(per_thread)

    workers = [threading.Thread(target=work) for _ in range(threads)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join(timeout=10)
        assert not worker.is_alive()
    assert counter.value == threads * per_thread


def test_thread_safe_allows_reentrant_guarded_calls():
    """A guarded method calling another guarded method must not deadlock:
    the lock is re-entrant. Run in a thread with a join timeout so a
    regression fails instead of hanging the suite."""

    @thread_safe
    class Reentrant:
        def __init__(self):
            self._lock = new_lock()
            self.calls = 0

        def inner(self):
            self.calls += 1

        def outer(self):
            self.inner()
            self.inner()

    store = Reentrant()
    errors = []

    def work():
        try:
            store.outer()
        except Exception as exc:  # pragma: no cover - failure path
            errors.append(exc)

    worker = threading.Thread(target=work)
    worker.start()
    worker.join(timeout=5)
    assert not worker.is_alive()
    assert errors == []
    assert store.calls == 2


def test_thread_safe_skips_private_methods():
    # functools.wraps marks wrapped methods with __wrapped__; private
    # helpers are left alone.
    assert not hasattr(Counter._helper, "__wrapped__")
    assert hasattr(Counter.increment, "__wrapped__")
    assert Counter.increment.__name__ == "increment"


def test_new_lock_is_reentrant():
    lock = new_lock()
    assert lock.acquire(blocking=False)
    assert lock.acquire(blocking=False)
    lock.release()
    lock.release()
    assert lock.acquire(blocking=False)
    lock.release()


def test_serialized_holds_instance_lock_while_running():
    seen_owned = []

    class Store:
        def __init__(self):
            self._lock = new_lock()

        @serialized
        def guarded(self):
            seen_owned.append(self._lock._is_owned())

    store = Store()
    store.guarded()
    assert seen_owned == [True]
