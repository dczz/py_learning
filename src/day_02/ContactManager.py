import json
from typing import NamedTuple, List


class Contact(NamedTuple):
    id: int
    name: str
    age: int
    mobile: str
    email: str


class ContactManager:
    contacts: List[Contact]

    # 初始化联系人录
    def __init__(self):
        self.contacts = []
        self.load()
        pass

    # 关闭的时候保存
    def close(self):
        self.save()
        pass

    # 将联系人保存到文件系统
    def save(self):
        with open(file='contracts.txt', mode='w', encoding='utf-8') as f:
            temp = [contact._asdict() for contact in self.contacts]
            print(f"{len(temp)=}")
            json.dump(temp, fp=f, indent=4)
        pass

    # 加载文件函数
    def load(self):
        # 打开存储的文件
        with open(file='contracts.txt', mode='r', encoding='utf-8') as f:
            # 读取内容转换成python 对象

            try:
                content = f.read()
                if not content.strip():
                    return
                # 加载进管理器
                data_list_of_dict = json.loads(content)
                self.contacts = [Contact(**data_dict) for data_dict in data_list_of_dict]
                print(f"{self.contacts=}")
            except FileNotFoundError:
                print(f"文件不存在")
                return
            except json.decoder.JSONDecodeError:
                pass
        pass

    # 添加联系人到联系人录
    def add_contract(self, contact: Contact):
        try:
            idx = next(i for i, e in enumerate(self.contacts) if e.name == contact.name)
            self.contacts[idx] = contact
        except StopIteration:
            self.contacts.append(contact)

    # 删除联系人从联系人录
    def remove_contract(self, contact: Contact):
        self.contacts.remove(contact)

    # 通过id查找联系人
    def find_by_id(self, id: int) -> Contact | None:
        try:
            return next(e for i, e in enumerate(self.contacts) if e.id == id)
        except StopIteration:
            return None

    # 通过名称查找联系人
    def find_by_name(self, name: str) -> Contact | None:
        try:
            return next(e for i, e in enumerate(self.contacts) if e.name == name)
        except StopIteration:
            return None

    def size(self):
        return len(self.contacts)


if __name__ == '__main__':
    mgr = ContactManager()
    zhangsan = Contact(id=1,
                       name='zhangsan',
                       age=18,
                       mobile='123123',
                       email='syang2051@outlook.com')
    lisi = Contact(id=2,
                   name='lisi',
                   age=20,
                   mobile='2123123',
                   email='lisi@outlook.com')

    mgr.add_contract(zhangsan)
    mgr.add_contract(lisi)
    print(f"{mgr.size()=}")
    print(f"{mgr.find_by_id(1)=}")
    mgr.close()
