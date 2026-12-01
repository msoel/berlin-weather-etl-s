import json
import logging

from src.extract import extract_weather_data
from src.config import LOCATIONS
from src.transform import transform_weather_data
from pprint import pprint


logger = logging.getLogger(__name__)


def main():

        # for location in LOCATIONS:

        # print(f"\nProcessing {location['name']}...")

        # # Step 1: Extract
        # raw_data = extract_weather_data(location)

        # if raw_data is None:
        #     print(f"Extraction failed for {location['name']}")
        #     continue

        # # Step 2: Transform
        # clean_weather = transform_weather_data(
        #     raw_data,
        #     location["name"]
        # )

        # print(clean_weather)

    # start the ETL process and log the start time
    logger.info("Starting Berlin Weather ETL application...>")

    for location in LOCATIONS:

        print(f"Start processing city: {location['name']}")

        '''
        --------------------------------------------
        Step 1: Extract data from weather API
        ---------------------------------------------
        '''
        # Data Extract form wether API
        data = extract_weather_data(location)

        if data:
            print("\nWeather data extracted successfully!")

            # print the extracted data in a readable JSON format for verification
            # print("\nExtracted Weather Data:")
            # print(json.dumps(data, indent=4, ensure_ascii=False))

        else:
            # log a warning if the extraction process failed and no data was retrieved
            logger.warning("Weather data extraction failed.")

        '''
        --------------------------------------------
        Step 2: Transfor the Extracted data
        ---------------------------------------------
        '''

        transformed_data = transform_weather_data(
            data, 
            location["name"]
        )

        if(transformed_data):
            # print(transformed_data)
            pprint(transformed_data)

    # log the completion of the ETL process with a timestamp
    logger.info("Weather ETL application finishedy...<")


if __name__ == "__main__":
    main()
