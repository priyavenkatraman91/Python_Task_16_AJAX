
import time

from Pages.base_page import BasePage
from Locators.population_locators import PopulationLocators


class PopulationPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    
    def get_population_count(self):
        print("press CTRL + C to stop printing the count")
        try:
            while True:
                population=(self.wait_for_element(PopulationLocators.POPULATION_COUNT).text)
                print(population)
                time.sleep(1)  # Wait for 1 second before printing the next count
        except KeyboardInterrupt:
            print("Stopped printing the population count.")

        