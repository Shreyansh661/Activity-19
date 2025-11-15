ride_type = input("Please enter your prefered way to travel(Bike/Car): ")
if ride_type.lower() == "bike":
    bike_type = input("Which type of bike would you like to have(scooty/bicycle): ")
    if bike_type.lower() == "scooty":
        print("You have bought a scooty")
    else:
        print("You have bought a bicycle")
else:
    car_type = input("Which type of car would you like to have(SUV/sedan): ")
    if car_type.lower() == "suv":
        print("You have bought a SUV")
    else:
        print("You have bought a Sedan")