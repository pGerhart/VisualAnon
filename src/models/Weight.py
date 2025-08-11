from .HWeight import (load_distributions, weight_coll, calculate_distributions,
                      calculate_set_size_no_old_populations, calculate_populations)


class Weight:
    def __init__(self, data, country, height, sex, ages, values):
        self.data = data
        self.values = values

        distributions = calculate_distributions(self.data, ages, sex)
        (self.unisex_distribution, self.male_distribution, self.female_distribution, self.distribution) = distributions

        self.set_size = -1  # needed for evaluation table

        if not values:
            return

        if height is not None and height.populations is not None:
            self.populations = calculate_populations(data, height.populations, ages, values)
            (male_population, female_population) = self.populations
            if sex == 'male':
                self.set_size = sum(male_population.values())
            elif sex == 'female':
                self.set_size = sum(female_population.values())
            else:
                self.set_size = sum(male_population.values()) + sum(female_population.values())
            self.set_size = int(self.set_size)

        else:
            if height is not None and height.set_size != -1:
                max_set_size = height.set_size
            else:
                max_set_size = country.population
            self.set_size = calculate_set_size_no_old_populations(max_set_size, distributions, sex, values)

    @classmethod
    def load(cls, country, height, sex, ages, values):
        if country is None:
            return None
        data = load_distributions(weight_coll, country.name)
        if data is None:
            print(f'Weight.load: no data for country {country.name} found, aborting')
            return None
        if not ages:
            ages = country.ages
        return cls(data, country, height, sex, ages, values)