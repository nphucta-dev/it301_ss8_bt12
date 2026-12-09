class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class ArtistPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_song(self, code, title, artist):
        value = f'{code.strip().upper()} - {title.strip()} - {artist.strip().title()}'
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1
        return f'Đã thêm: {value}'

    def count_by_artist(self, artist):
        artist = artist.strip().title()
        current = self.head
        count = 0
        while current is not None:
            if current.value.split(' - ')[2] == artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        artist = artist.strip().title()
        previous = None
        current = self.head
        removed = 0
        while current is not None:
            next_node = current.next
            if current.value.split(' - ')[2] == artist:
                # Nối node đứng trước với node kế tiếp, hoặc đổi head.
                if previous is None:
                    self.head = next_node
                else:
                    previous.next = next_node
                current.next = None
                self.size -= 1
                removed += 1
            else:
                previous = current
            # Luôn kiểm tra node kế tiếp; previous chỉ tiến khi giữ node.
            current = next_node
        # previous là node cuối được giữ lại, hoặc None nếu rỗng.
        self.tail = previous
        if removed == 0:
            return f'Không có bài nào của {artist}.'
        return f'Đã bỏ {removed} bài của {artist}.'

    def to_lines(self):
        if self.head is None:
            return ['Danh sách phát đang trống.']
        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f'{index}. {current.value}')
            current = current.next
            index += 1
        return lines


def main():
    playlist = ArtistPlaylist()
    for song in (
        ('ZM001', 'Bình minh trên phố', 'Hoàng Lan'),
        ('ZM002', 'Mưa đêm', 'Hoàng Lan'),
        ('ZM003', 'Đường về nhà', 'Minh Khôi'),
        ('ZM004', 'Phố cũ', 'Hoàng Lan'),
        ('ZM005', 'Gió qua thềm', 'Thu An'),
        ('ZM006', 'Ngày nắng', 'Thu An'),
    ):
        print(playlist.add_song(*song))
    print('Số bài của Hoàng Lan:', playlist.count_by_artist('Hoàng Lan'))
    print(playlist.remove_by_artist('Hoàng Lan'))
    print(*playlist.to_lines(), sep='\n')
    print(playlist.remove_by_artist('Hoàng Lan'))
    print(playlist.remove_by_artist('Thu An'))
    print(f'Số bài: {playlist.size} | bài cuối: {playlist.tail.value}')
    print(playlist.add_song('ZM007', 'Đêm thành phố', 'Minh Khôi'))
    print(playlist.remove_by_artist('Minh Khôi'))
    print(*playlist.to_lines(), sep='\n')


if __name__ == '__main__':
    main()
