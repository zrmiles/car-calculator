import calculator


if __name__ == '__main__':
    calc = calculator.Calculator()

    calc.add_car(
        calculator.ElectroCar('Tesla Model S', 5000000, 30000, 300)
    )
    calc.add_car(
        calculator.Car('BMW M5', 11000000, 20, service_cost=30000, insurance_cost=10000)
    )
    calc.add_car(
        calculator.Car('Volvo S60', 2000000, 15, service_cost=30000, insurance_cost=10000)
    )
    calc.print_cars()


