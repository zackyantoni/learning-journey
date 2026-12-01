import pytest
from level09 import Stack, Queue, cek_kurung, LinkedList


def test_stack_dasar():
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert len(s) == 2
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()


def test_stack_kosong_error():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_queue_dasar():
    q = Queue()
    assert q.is_empty()
    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    assert len(q) == 3
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert len(q) == 1


def test_queue_kosong_error():
    with pytest.raises(IndexError):
        Queue().dequeue()


@pytest.mark.parametrize("teks, hasil", [
    ("(a + b) * [c]", True),
    ("{[()]}", True),
    ("", True),
    ("(]", False),
    ("((", False),
    ("))", False),
    ("([)]", False),
])
def test_cek_kurung(teks, hasil):
    assert cek_kurung(teks) == hasil


def test_linked_list_tambah():
    ll = LinkedList()
    assert len(ll) == 0
    assert ll.ke_list() == []
    ll.tambah_belakang(2)
    ll.tambah_belakang(3)
    ll.tambah_depan(1)
    assert ll.ke_list() == [1, 2, 3]
    assert len(ll) == 3


def test_linked_list_cari():
    ll = LinkedList()
    ll.tambah_belakang("x")
    assert ll.cari("x")
    assert not ll.cari("y")


def test_linked_list_hapus_tengah_dan_kepala():
    ll = LinkedList()
    for x in [1, 2, 3, 2]:
        ll.tambah_belakang(x)
    assert ll.hapus(2) is True
    assert ll.ke_list() == [1, 3, 2]
    assert ll.hapus(1) is True
    assert ll.ke_list() == [3, 2]
    assert ll.hapus(99) is False
    assert len(ll) == 2


def test_linked_list_hapus_lalu_tambah_belakang():
    ll = LinkedList()
    ll.tambah_belakang(1)
    ll.tambah_belakang(2)
    ll.hapus(2)
    ll.tambah_belakang(3)
    assert ll.ke_list() == [1, 3]
