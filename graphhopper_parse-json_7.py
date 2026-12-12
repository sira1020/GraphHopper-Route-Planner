
import requests
import urllib.parse
import os

key = os.getenv("GRAPHHOPPER_API_KEY")

if not key:
    raise ValueError("GraphHopper API Key is not configured!")

geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"


def geocoding(location, key):
    # Validate empty location
    while not location.strip():
        print("Error: Location cannot be empty!")
        location = input("Enter the location again: ").strip()

    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key
    })

    try:
        replydata = requests.get(url, timeout=15)
        json_data = replydata.json()
        json_status = replydata.status_code

        if json_status == 200 and len(json_data.get("hits", [])) != 0:
            hit = json_data["hits"][0]

            lat = hit["point"]["lat"]
            lng = hit["point"]["lng"]

            name = hit.get("name", location)
            value = hit.get("osm_value", "unknown")

            country = hit.get("country", "")
            state = hit.get("state", "")

            if state and country:
                new_loc = name + ", " + state + ", " + country
            elif country:
                new_loc = name + ", " + country
            else:
                new_loc = name

            print("Location found:", new_loc)

        elif json_status == 200:
            lat = "null"
            lng = "null"
            new_loc = location
            print("Location not found:", location)

        else:
            lat = "null"
            lng = "null"
            new_loc = location
            print("Geocoding API Error:",
                  json_data.get("message", "Unknown API error"))

    except requests.exceptions.Timeout:
        print("Error: Geocoding request timed out!")
        return 0, "null", "null", location

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to Geocoding API!")
        return 0, "null", "null", location

    except requests.exceptions.RequestException as e:
        print("Request Error:", e)
        return 0, "null", "null", location

    except (ValueError, KeyError, TypeError):
        print("Error: Invalid response from Geocoding API!")
        return 0, "null", "null", location

    return json_status, lat, lng, new_loc



while True:
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Vehicle profiles available on Graphhopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    profile = ["car", "bike", "foot"]
    vehicle = input("Enter a vehicle profile from the list above: ")

    if vehicle == "quit" or vehicle == "q":
        break
    elif vehicle in profile:
        vehicle = vehicle
    else:
        vehicle = "car"
        print("No valid vehicle profile was entered. Using the car profile.")

    loc1 = input("Starting Location: ")
    if loc1 == "quit" or loc1 == "q":
        break

    orig = geocoding(loc1, key)

    loc2 = input("Destination: ")
    if loc2 == "quit" or loc2 == "q":
        break

    dest = geocoding(loc2, key)

    if orig[0] == 200 and dest[0] == 200 and orig[1] != "null" and dest[1] != "null":

        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])

        
        paths_url = route_url + urllib.parse.urlencode({
            "key": key,
            "vehicle": vehicle
        }) + op + dp

        try:
            paths_reply = requests.get(paths_url, timeout=15)
            paths_reply.raise_for_status()
            paths_data = paths_reply.json()
            paths_status = paths_reply.status_code

        except requests.exceptions.Timeout:
            print("Error: Routing request timed out!")
            continue

        except requests.exceptions.ConnectionError:
            print("Error: Unable to connect to Routing API!")
            continue

        except requests.exceptions.RequestException as e:
            print("Routing API Request Error:", e)
            continue

        except ValueError:
            print("Error: Invalid response from Routing API!")
            continue


        if paths_status == 200:
            distance = paths_data["paths"][0]["distance"] / 1000
            time = paths_data["paths"][0]["time"] / 1000 / 60

            print("=================================================")
            print("Directions from " + orig[3] + " to " + dest[3] + " by " + vehicle)
            print("=================================================")
            print("Distance: " + str(round(distance, 2)) + " km")
            print("Travel Time: " + str(round(time, 2)) + " minutes")
            print("=================================================")

            for each in paths_data["paths"][0]["instructions"]:
                print(each["text"] + " (" +
                      str(round(each["distance"], 2)) + " m)")

            print("**************************************************")

        else:
            print("Error message: " + paths_data["message"])
            print("**************************************************")

    else:
        print("Unable to find one or both locations.")
        print("Please try again.")
        print("**************************************************")
