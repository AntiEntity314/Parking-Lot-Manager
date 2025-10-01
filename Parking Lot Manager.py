cars = []
capacity = 100
print("Press 1 to park your car")
print("Press 2 to remove your car")
print("Press 3 to view current parking lot status")
print("Press 4 to view definitive list of parked cars with number plates")
print("Press 5 to check if parking lot is empty")
while capacity == 100:
    inputuser = int(input("Enter command number: "))
    if inputuser == 1:
        def park_car():
            if len(cars) < capacity:
                car = input("Enter car to park: ").lower()
                if car not in cars:
                    cars.append(car)
                    print("List of parked cars: ", set(cars))
                else:
                    print("This car is already parked here")
            else:
                print("Sorry, no more parking slots available")
        park_car()
    elif inputuser == 2:
        def remove_car():
            n = int(input("How many cars do you want to remove: "))
            for i in range(n):
                carrem = input("Enter car you want to remove: ").lower()
                if carrem in cars:
                    if carrem == cars[-1]:
                        cars.remove(carrem)
                        print("The car has been removed, this is the parking lot status:", set(cars))
                    elif carrem != cars[-1]:
                        carremindex = cars.index(carrem)
                        tempremcar = cars[carremindex + 1:]
                        cars[:] = cars[:carremindex]
                        cars.extend(tempremcar)
                        print("The car has been removed, this is the parking lot status:", set(cars))
                else:
                    print("This car is not parked here")
        remove_car()
    elif inputuser == 3:
        def display_parking_lot():
            print(f"Cars present in parking lot {cars[::-1]}")
        display_parking_lot()
    elif inputuser == 4:
        def is_duplicate_car_entry():
            unique_cars = set(cars)
            unique_cars = list(unique_cars)
            print("This is the definitive list of parked cars\n", unique_cars)
        is_duplicate_car_entry()
    elif inputuser == 5:
        def is_empty():
            if len(cars) == 0:
                print("No cars parked yet, feel free to park!")
            elif capacity> len(cars) > 0:
                print(f"This parking lot is not completely empty but {100 - len(cars)} spaces are free")
            elif len(cars) == capacity:
                print("The parking lot is full!")
        is_empty()
    else:
        print("invalid input")
