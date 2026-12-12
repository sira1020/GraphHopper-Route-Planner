
import requests
import urllib.parse

key = "gnati api key masing-masing"

geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"


def geocoding(location, key):
    while location == "":
        location = input("Enter the location again: ")

    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key
    })

    replydata = requests.get(url)
    json_data = replydata.json()
    json_status = replydata.status_code

    if json_status == 200 and len(json_data["hits"]) != 0:
        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]

        name = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        if "country" in json_data["hits"][0]:
            country = json_data["hits"][0]["country"]
        else:
            country = ""

        if "state" in json_data["hits"][0]:
            state = json_data["hits"][0]["state"]
        else:
            state = ""

        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(country) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name

        print("Geocoding API URL for " + new_loc +
              " (Location Type: " + value + ")\n" + url)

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

    return json_status, lat, lng, new_loc


def format_duration(minutes):
    # Ubah durasi (menit) menjadi format jam dan menit agar mudah dibaca,
    # contoh: 52 menit atau 2 jam 15 menit
    total_minutes = int(round(minutes))
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60

    if hours == 0:
        return str(remaining_minutes) + " menit"
    elif remaining_minutes == 0:
        return str(hours) + " jam"
    else:
        return str(hours) + " jam " + str(remaining_minutes) + " menit"


def show_trip_summary(start, destination, vehicle, distance_km, time_minutes):
    # Tampilkan ringkasan perjalanan secara terstruktur dan terpisah dari
    # petunjuk arah, supaya hasil pencarian rute lebih mudah dibaca
    print("=================================================")
    print("Trip Summary")
    print("=================================================")
    print("Starting Location : " + start)
    print("Destination       : " + destination)
    print("Vehicle           : " + vehicle)
    print("Distance          : " + format(distance_km, ".2f") + " km")
    print("Estimated Time    : " + format_duration(time_minutes))
    print("=================================================")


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

        paths_reply = requests.get(paths_url)
        paths_status = paths_reply.status_code
        paths_data = paths_reply.json()

        print("Routing API Status: " + str(paths_status))
        print("Routing API URL:\n" + paths_url)

        if paths_status == 200:
            distance = paths_data["paths"][0]["distance"] / 1000
            time = paths_data["paths"][0]["time"] / 1000 / 60

            # Tampilkan ringkasan perjalanan sebelum petunjuk arah
            show_trip_summary(orig[3], dest[3], vehicle, distance, time)

            print("=================================================")
            print("Directions from " + orig[3] + " to " + dest[3] + " by " + vehicle)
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
