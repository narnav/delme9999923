from icecream import ic

contacts = [
    {
        "id": 1,
        "name": "Eyal Gold",
        "phone": "050-1234567",
        "email": "eyal@example.com"
    },
    {
        "id": 2,
        "name": "Dana Cohen",
        "phone": "052-9876543",
        "email": "dana@example.com"
    }
]

ic(contacts[0])
ic(contacts[-1])
ic(len(contacts))