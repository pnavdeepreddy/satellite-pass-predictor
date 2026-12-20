# satellite-pass-predictor
Predicts certain satellites' passes over Hyderabad, India using Skyfield and Space-Track TLE data.<img width="1196" height="800" alt="map_predictions" src="https://github.com/user-attachments/assets/037a53b5-eec2-49f7-81e7-b81d06d8a70c" />
<img width="1196" height="800" alt="map_predictions" src="https://github.com/user-attachments/assets/b6993107-08cb-48aa-aefb-64914f488975" />


A Python tool that predicts when a satellite will pass over Hyderabad in the next 24 hours, with the azimuth and elevation at rise, peak and set. It uses orbital data (TLEs) from Space-Track.org and the Skyfield library.

## What it does
1. Asks you to choose a satellite: METEOR-M2 3, METEOR-M2 4 or the ISS.
2. Downloads its latest orbital data (TLE) from Space-Track.
3. Uses Skyfield to find every pass above 10 degrees elevation in the next 24 hours.
4. Prints the rise, peak and set times (in IST), the azimuth at rise and set, the peak elevation and the pass duration.

## Setup
1. Create a free account at space-track.org.
2. Install the libraries:

        pip install -r requirements.txt

3. Set your login as environment variables, in the same Terminal window you will run the script from. Your login is never stored in the code:

        export SPACETRACK_USER='your-email'
        export SPACETRACK_PASS='your-password'

4. Run:

        python3 satellite_pass_predictor.py

## Example output
<img width="936" height="684" alt="test_output" src="https://github.com/user-attachments/assets/ccdc5595-cad2-4a5c-9d86-feeeaed00026" />




## Validation
I compared the predicted ISS pass on 20th December 2026 with N2YO for Hyderabad.

<img width="1654" height="370" alt="n2yo_predictions" src="https://github.com/user-attachments/assets/aac461a8-edbe-4d16-8e8c-3a7b672610cd" /> 
<img width="1196" height="800" alt="map_predictions" src="https://github.com/user-attachments/assets/16990429-3705-4c85-a76e-9cf6a9c2cfa7" />


## What I learned
I learned how a satellite's orbit is described by a TLE and how Skyfield turns it into rise, peak and set events for a ground location. I also learned why login details must stay out of code that goes on GitHub, and that predictions are only as good as the age of the orbital data.

## Limitations and next steps
- The location (Hyderabad) is fixed in the code.
- TLE accuracy drops as the data ages, so predictions are best within a few days of the TLE epoch.
- Planned: use these passes to drive an antenna-pointing mount and a simulated signal-reception model.
