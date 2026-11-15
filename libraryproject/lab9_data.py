from datetime import datetime, date, timezone
from apps.usermodule.models import Publisher, Author, Book

def dt(y, m, d):
    return datetime(y, m, d, tzinfo=timezone.utc)

p1 = Publisher.objects.create(name="Qassim Press", location="Buraydah, Saudi Arabia")
p2 = Publisher.objects.create(name="OReilly Media", location="Sebastopol, USA")
p3 = Publisher.objects.create(name="Pearson", location="London, UK")
p4 = Publisher.objects.create(name="Empty Publisher", location="Riyadh, Saudi Arabia")

a1 = Author.objects.create(name="Robert C. Martin", DOB=date(1952, 12, 5))
a2 = Author.objects.create(name="Martin Fowler", DOB=date(1963, 12, 18))
a3 = Author.objects.create(name="Andrew Hunt", DOB=date(1964, 1, 1))

b1 = Book.objects.create(title="Clean Code", price=120.0, quantity=7, pubdate=dt(2008, 8, 1), rating=5, publisher=p1)
b1.authors.add(a1)
b2 = Book.objects.create(title="Refactoring", price=95.0, quantity=20, pubdate=dt(1999, 7, 1), rating=4, publisher=p2)
b2.authors.add(a2)
b3 = Book.objects.create(title="The Pragmatic Programmer", price=60.0, quantity=3, pubdate=dt(1999, 10, 20), rating=4, publisher=p2)
b3.authors.add(a3)
b4 = Book.objects.create(title="Clean Architecture", price=80.0, quantity=50, pubdate=dt(2017, 9, 10), rating=3, publisher=p1)
b4.authors.add(a1)
b5 = Book.objects.create(title="UML Distilled", price=45.0, quantity=270, pubdate=dt(1997, 1, 1), rating=2, publisher=p3)
b5.authors.add(a2)
print("Lab9 demo data created.")