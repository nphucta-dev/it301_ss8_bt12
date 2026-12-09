from loc_ca_si import ArtistPlaylist


def check(p, codes):
    actual = []
    node = p.head
    last = None
    while node is not None:
        actual.append(node.value.split(' - ')[0])
        assert len(actual) <= len(codes)
        last = node
        node = node.next
    assert actual == codes
    assert p.size == len(codes)
    assert p.tail is last
    if last is not None:
        assert last.next is None


def sample():
    p = ArtistPlaylist()
    for i, artist in enumerate(('Hoàng Lan', 'Hoàng Lan', 'Minh Khôi', 'Hoàng Lan', 'Thu An', 'Thu An'), 1):
        p.add_song(f'ZM{i:03}', 'Bài hát', artist)
    return p


def test_add_normalize():
    p = ArtistPlaylist()
    assert p.add_song(' zm002 ', ' Mưa đêm ', ' hoàng lan ') == 'Đã thêm: ZM002 - Mưa đêm - Hoàng Lan'
    check(p, ['ZM002'])


def test_count():
    p = sample()
    assert p.count_by_artist(' HOÀNG LAN ') == 3
    assert p.count_by_artist('Lê Vy') == 0
    assert ArtistPlaylist().count_by_artist('Hoàng Lan') == 0


def test_remove_head_and_middle():
    p = sample()
    kept = p.head.next.next
    assert p.remove_by_artist('hoàng lan') == 'Đã bỏ 3 bài của Hoàng Lan.'
    check(p, ['ZM003', 'ZM005', 'ZM006'])
    assert p.head is kept


def test_remove_tail_then_add():
    p = sample()
    assert p.remove_by_artist('Thu An') == 'Đã bỏ 2 bài của Thu An.'
    check(p, ['ZM001', 'ZM002', 'ZM003', 'ZM004'])
    p.add_song('ZM007', 'Đêm thành phố', 'Minh Khôi')
    check(p, ['ZM001', 'ZM002', 'ZM003', 'ZM004', 'ZM007'])


def test_remove_all_then_add():
    p = ArtistPlaylist()
    p.add_song('A', 'A', 'Hoàng Lan')
    p.add_song('B', 'B', 'Hoàng Lan')
    assert p.remove_by_artist('Hoàng Lan') == 'Đã bỏ 2 bài của Hoàng Lan.'
    check(p, [])
    p.add_song('C', 'C', 'Thu An')
    check(p, ['C'])


def test_remove_missing():
    p = sample()
    assert p.remove_by_artist(' lê vy ') == 'Không có bài nào của Lê Vy.'
    check(p, [f'ZM{i:03}' for i in range(1, 7)])


def test_empty():
    p = ArtistPlaylist()
    assert p.remove_by_artist('Lê Vy') == 'Không có bài nào của Lê Vy.'
    assert p.to_lines() == ['Danh sách phát đang trống.']
    check(p, [])


def test_lines():
    p = sample()
    p.remove_by_artist('Hoàng Lan')
    assert p.to_lines() == ['1. ZM003 - Bài hát - Minh Khôi', '2. ZM005 - Bài hát - Thu An', '3. ZM006 - Bài hát - Thu An']
