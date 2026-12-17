USE international_airlines;

ALTER TABLE clean_flights
ADD CONSTRAINT fk_flights_airlines
FOREIGN KEY (airline_code)
REFERENCES clean_airlines(airline_code);