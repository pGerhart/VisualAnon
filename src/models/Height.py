from .HWeight import (load_distributions, height_coll, calculate_distributions,
                      calculate_set_size_no_old_populations, calculate_populations)


class Height:
    def __init__(self, data, country, district, sex, ages, values):
        self.data = data
        self.values = values

        distributions = calculate_distributions(self.data, ages, sex)
        (self.unisex_distribution, self.male_distribution, self.female_distribution, self.distribution) = distributions

        self.set_size = -1  # needed for evaluation table
        self.populations = None  # useful for evaluating weight

        if not values:
            return

        if district is not None:
            old_populations = (district.male_population, district.female_population)
            self.populations = calculate_populations(data, old_populations, ages, values)
            (male_population, female_population) = self.populations
            if sex == 'male':
                self.set_size = sum(male_population.values())
            elif sex == 'female':
                self.set_size = sum(female_population.values())
            else:
                self.set_size = sum(male_population.values()) + sum(female_population.values())
            self.set_size = int(self.set_size)
        else:
            self.set_size = calculate_set_size_no_old_populations(country.population, distributions, sex, values)

    @classmethod
    def load(cls, country, district, sex, ages, values):
        if country is None:
            return None
        data = load_distributions(height_coll, country.name)
        if data is None:
            print(f'Height.load: no data for country {country.name} found, aborting')
            return None
        if not ages:
            ages = country.ages
        return cls(data, country, district, sex, ages, values)