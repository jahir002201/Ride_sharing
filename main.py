from ride import Ride, RideMatching, RideRequest, RideSharing
from users import Rider, Driver
from vehicle import Car, Bike

uber = RideSharing("Uber")
jahir = Rider("Jahirul Islam", "jahir@gmail.com", 1224, "dhanmondi 32", 1200)
uber.add_rider(jahir)
kamal = Driver("Kamal", "kamal@gmail.com", 1245, "panthopath")
uber.add_driver(kamal)
jahir.request_ride(uber, "airport", 'bike')
kamal.reach_destination(jahir.current_ride)
jahir.show_current_ride()