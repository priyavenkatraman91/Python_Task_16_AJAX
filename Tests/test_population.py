

from Pages.population_page import PopulationPage


def test_world_population(driver):
    # Create an instance of the PopulationPage class
    population_page = PopulationPage(driver)

    # Call the method to get and print the population count
    population_page.get_population_count()