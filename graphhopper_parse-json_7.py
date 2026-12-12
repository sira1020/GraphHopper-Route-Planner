
import requests
import urllib.parse
import os

key = os.getenv("GRAPHHOPPER_API_KEY")

if not key:
    raise ValueError("GraphHopper API Key is not configured!")

geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"


# Fungsi untuk mencari koordinat lokasi
def geocoding(location, key):

    # Validasi input lokasi kosong
    while not location.strip():
        print("Error: Location cannot be empty!")
        location = input("Enter the location again: ").strip()

        if location.lower() in ["quit", "q"]:
            return 0, "null", "null", location

    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key
    })

    try:
        replydata = requests.get(url, timeout=15)
        replydata.raise_for_status()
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
            print("Location Type:", value)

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

    except requests.exceptions.HTTPError as error:
        print("Geocoding HTTP Error:", error)
        return 0, "null", "null", location

    except requests.exceptions.RequestException as error:
        print("Geocoding Request Error:", error)
        return 0, "null", "null", location

    except (ValueError, KeyError, TypeError):
        print("Error: Invalid response from Geocoding API!")
        return 0, "null", "null", location

    return json_status, lat, lng, new_loc


# Program utama
while True:

    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Vehicle profiles available on Graphhopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    profile = ["car", "bike", "foot"]

    # Validasi pilihan kendaraan
    vehicle = input("Enter a vehicle profile from the list above: ").strip().lower()

    if vehicle in ["quit", "q"]:
        print("Program terminated.")
        break

    elif vehicle in profile:
        pass

    else:
        vehicle = "car"
        print("No valid vehicle profile was entered. Using the car profile.")

    # Input lokasi awal
    loc1 = input("Starting Location: ").strip()

    if loc1.lower() in ["quit", "q"]:
        print("Program terminated.")
        break

    # Input lokasi tujuan
    loc2 = input("Destination: ").strip()

    if loc2.lower() in ["quit", "q"]:
        print("Program terminated.")
        break

    # Proses pencarian lokasi awal
    orig = geocoding(loc1, key)

    if orig[0] == 0:
        print("Unable to process starting location.")
        print("**************************************************")
        continue

    # Proses pencarian lokasi tujuan
    dest = geocoding(loc2, key)

    if dest[0] == 0:
        print("Unable to process destination.")
        print("**************************************************")
        continue

    # Validasi hasil pencarian lokasi
    if (orig[0] == 200 and dest[0] == 200
            and orig[1] != "null" and dest[1] != "null"):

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

        except requests.exceptions.HTTPError as error:
            print("Routing HTTP Error:", error)
            continue

        except requests.exceptions.RequestException as error:
            print("Routing API Request Error:", error)
            continue

        except (ValueError, KeyError, TypeError):
            print("Error: Invalid response from Routing API!")
            continue

        print("Routing API Status:", paths_status)

        if paths_status == 200 and paths_data.get("paths"):

            try:
                distance = paths_data["paths"][0]["distance"] / 1000
                time = paths_data["paths"][0]["time"] / 1000 / 60

                print("=================================================")
                print("Directions from " + orig[3] + " to " + dest[3] + " by " + vehicle)
                print("=================================================")
                print("Distance: " + str(round(distance, 2)) + " km")
                print("Travel Time: " + str(round(time, 2)) + " minutes")
                print("=================================================")

                # Menampilkan petunjuk arah perjalanan
                for each in paths_data["paths"][0]["instructions"]:
                    print(each["text"] + " (" +
                          str(round(each["distance"], 2)) + " m)")

                print("**************************************************")

            except (KeyError, IndexError, TypeError, ValueError):
                print("Error: Invalid route data received.")
                print("**************************************************")

        else:
            print("Error message:",
                  paths_data.get("message", "No route found."))
            print("**************************************************")

    else:
        print("Unable to find one or both locations.")
        print("Please try again.")
        print("**************************************************")
