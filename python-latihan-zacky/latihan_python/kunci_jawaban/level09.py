# KUNCI JAWABAN LEVEL 9 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.


class Stack:
    def __init__(self):
        self._data = []

    def push(self, x):
        self._data.append(x)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)


class Queue:
    def __init__(self):
        self._data = []

    def enqueue(self, x):
        self._data.append(x)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue kosong")
        return self._data.pop(0)

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)


def cek_kurung(teks):
    pasangan = {")": "(", "]": "[", "}": "{"}
    s = Stack()
    for c in teks:
        if c in "([{":
            s.push(c)
        elif c in pasangan:
            if s.is_empty() or s.pop() != pasangan[c]:
                return False
    return s.is_empty()


class Node:
    def __init__(self, nilai):
        self.nilai = nilai
        self.berikut = None


class LinkedList:
    def __init__(self):
        self.kepala = None
        self._panjang = 0

    def tambah_depan(self, x):
        node = Node(x)
        node.berikut = self.kepala
        self.kepala = node
        self._panjang += 1

    def tambah_belakang(self, x):
        node = Node(x)
        if self.kepala is None:
            self.kepala = node
        else:
            akhir = self.kepala
            while akhir.berikut is not None:
                akhir = akhir.berikut
            akhir.berikut = node
        self._panjang += 1

    def cari(self, x):
        node = self.kepala
        while node is not None:
            if node.nilai == x:
                return True
            node = node.berikut
        return False

    def hapus(self, x):
        sebelum = None
        node = self.kepala
        while node is not None:
            if node.nilai == x:
                if sebelum is None:
                    self.kepala = node.berikut
                else:
                    sebelum.berikut = node.berikut
                self._panjang -= 1
                return True
            sebelum, node = node, node.berikut
        return False

    def ke_list(self):
        hasil = []
        node = self.kepala
        while node is not None:
            hasil.append(node.nilai)
            node = node.berikut
        return hasil

    def __len__(self):
        return self._panjang
