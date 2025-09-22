"""Module that manages a store that sells movies."""

from datetime import datetime, date, timedelta


class Video:
    """Stores and displays info about a Video."""

    def __init__(self, title: str, year: int, runtime: int):
        """Initialises a Video Object with a title, release year and runtime (minutes)."""
        print("Video Init")
        if year < 1900:
            raise ValueError("Year must be after 1900.")

        if runtime <= 0:
            raise ValueError("Runtime must be longer than 0 minutes.")

        if not isinstance(title, str):
            raise TypeError("Title must be a string.")

        if not len(title) > 0:
            raise ValueError("Title must be at least 1 character long.")

        self.title = title
        self.year = year
        self.runtime = runtime
        self.is_rewound = True

    def display_title(self) -> str:
        """Displays the title and year of the Video."""
        return f'{self.title} ({self.year})'

    def rental_price(self) -> int:
        """Calculates what the rental price of a Video should be."""
        price = 0

        if self.year == datetime.now().year:
            price = 1000
        else:
            price = 500

        if self.runtime > 240:
            price = price * 2

        return price

    def display_price(self) -> str:
        """Displays the rental price of the Video in a suitable formate."""
        price = self.rental_price()
        return f'£{price/100:.2f}'

    def watch(self) -> None:
        """Watches a Video."""
        if self.is_rewound:
            self.is_rewound = False
        else:
            raise ValueError("Video has not been rewound.")

    def rewind(self) -> None:
        """Rewinds a Video."""
        if not self.is_rewound:
            self.is_rewound = True
        else:
            raise ValueError("Video is already rewound.")


class Customer:
    """Stores information about a customer."""

    def __init__(self, first_name: str, last_name: str, birthdate: str):
        """Initalises a Customer with a firstname, lastname and birthdate."""
        print("Customer Init")
        self.first_name = first_name
        self.last_name = last_name
        self.birthdate = birthdate

        if self.get_age() <= 13:
            raise ValueError("You must be over 13 years old.")

        self.name = f'{first_name} {last_name}'
        self.outstanding_fine = 0

    def get_full_name(self) -> str:
        """Returns the Customer's fullname as a space separated string."""
        return f'{self.first_name} {self.last_name}'

    def get_age(self) -> int:
        """Returns the age of the Customer object in years."""
        today = datetime.now()
        user_birthdate = datetime.strptime(self.birthdate, "%Y-%m-%d")

        age = today.year - user_birthdate.year - \
            ((today.month, today.day) < (user_birthdate.month, user_birthdate.day))

        return age

    def pay_off_fine(self) -> None:
        """Resets a Customer's outstanding balance."""
        self.outstanding_fine = 0


class Rental:
    """Links a Video, Customer and Date together when being rented."""

    def __init__(self, rental_video: Video | None, customer: Customer, due_date: date):
        """Creates a Rental object."""
        print("Rental Init")

        if not isinstance(rental_video, Video):
            raise ValueError("video must be of type Video.")
        if not isinstance(customer, Customer):
            raise ValueError("customer must be of type Customer.")
        if not isinstance(due_date, date):
            raise ValueError("due_date must be of type date.")

        self.video = rental_video
        self.customer = customer
        self.due_date = due_date


class VideoStore:
    """Stores a list of Videos that are in the store."""

    def __init__(self, videos: list[Video], max_videos: int = 10):
        """Creates a store containing a list of Video."""
        print("VideoStore Init")
        if 1 > len(videos) > max_videos:
            raise ValueError("Video store must have 1-10 Videos.")

        self.videos = videos

        availability = {}
        for vid in videos:
            availability[vid.title] = True
        self.availability = availability

    def find_video_by_title(self, name: str) -> Video | None:
        """Returns a Video if it can be found by title."""
        for vid in self.videos:
            if vid.title != name:
                raise ValueError("No Video found matching that title.")
            return vid

    def is_available(self, title: str) -> bool:
        """Returns True if the Video is available from the VideoStore."""

        self.find_video_by_title(title)

        return self.availability[title]

    def rent_video(self, title: str, customer: Customer) -> Rental:
        """Checks if a Customer is able to rent a given Video."""
        if customer.outstanding_fine > 5000:
            raise ValueError("Pay your outstanding fees first.")

        if not self.is_available(title):
            raise ValueError("This title is unavailable.")

        self.availability[title] = False

        rented_video = self.find_video_by_title(title)
        due_date = datetime.now() + timedelta(days=14)

        return Rental(rented_video, customer, due_date)

    def return_video(self, return_rental: Rental, return_date: str) -> None:
        """Checks if the Video is returned in the correct condition."""
        if not return_rental.video.is_rewound:
            raise ValueError(
                "The Video must be rewound before being returned.")

        self.availability[return_rental.video.title] = True

        return_date_obj = datetime.strptime(return_date, "%Y-%m-%d")

        if return_date_obj > return_rental.due_date:
            if return_rental.video.year == datetime.now().year:
                return_rental.customer.outstanding_fine += 1500
            else:
                return_rental.customer.outstanding_fine += 1000


class DVD(Video):
    """DVD."""

    def __init__(self, title: str, year: int, runtime: int):
        """Create DVD Object."""
        print("DVD Init")
        super().__init__(title, year, runtime)

    def rental_price(self) -> int:
        return 1200

    def watch(self) -> None:
        self.is_rewound = True

    def rewind(self) -> None:
        self.is_rewound = True


class VendingMachine(VideoStore):
    """VendingMachine."""

    def __init__(self, videos: list[Video]):
        """Create VendingMachine object. Max Videos = 5"""
        print("VendingMachine Init")

        super().__init__(videos, 5)

    def return_video(self, return_rental: Rental, return_date: str) -> None:
        self.availability[return_rental.video.title] = True


if __name__ == "__main__":
    store = VideoStore([
        Video("The Matrix", 1999, 150),
        Video("The Terminator", 1985, 108)
    ])

    john = Customer("John", "Smith", "1980-01-24")

    rental = store.rent_video("The Matrix", john)
    video = rental.video

    video.watch()
    video.rewind()
    store.return_video(rental, "2020-08-01")
