
import requests
import urllib.parse
import csv
import os
from datetime import datetime

# Mengambil API Key dari environment variable
key = os.getenv("GRAPHHOPPER_API_KEY")

if not key:
    print("GraphHopper API Key belum diatur.")
    print("Atur GRAPHHOPPER_API_KEY terlebih dahulu.")
    exit()

geocode_url = "https://graphhopper.com/api/1/geocode?"
route_url = "https://graphhopper.com/api/1/route?"

# Nama file untuk menyimpan riwayat perjalanan
csv_file = "trip_history.csv"


# Fungsi untuk menyimpan riwayat perjalanan ke CSV
def save_trip_history(start, destination, vehicle, distance, duration):

    file_exists = os.path.isfile(csv_file)

    with open(csv_file, mode="a", newline="", encoding="utf-8") as file:

        fieldnames = [
            "Date",
            "Starting Location",
            "Destination",
            "Vehicle",
            "Distance (km)",
            "Duration (minutes)"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Membuat header jika file belum tersedia
        if not file_exists:
            writer.writeheader()

        # Menambahkan data perjalanan baru
        writer.writerow({
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Starting Location": start,
            "Destination": destination,
            "Vehicle": vehicle,
            "Distance (km)": round(distance, 2),
            "Duration (minutes)": round(duration, 2)
        })

    print("Trip history successfully saved to", csv_file)


# Fungsi untuk mencari koordinat lokasi
def geocoding(location, key):

    while location.strip() == "":
        location = input("Enter the location again: ")

    url = geocode_url + urllib.parse.urlencode({
        "q": location,
        "limit": "1",
        "key": key
    })

    try:
        replydata = requests.get(url, timeout=15)
        json_data = replydata.json()
        json_status = replydata.status_code

    except requests.exceptions.RequestException as e:
        print("Geocoding connection error:", e)
        return 0, "null", "null", location

    if json_status == 200 and len(json_data.get("hits", [])) != 0:

        lat = json_data["hits"][0]["point"]["lat"]
        lng = json_data["hits"][0]["point"]["lng"]

        name = json_data["hits"][0]["name"]
        value = json_data["hits"][0]["osm_value"]

        country = json_data["hits"][0].get("country", "")
        state = json_data["hits"][0].get("state", "")

        if len(state) != 0 and len(country) != 0:
            new_loc = name + ", " + state + ", " + country
        elif len(country) != 0:
            new_loc = name + ", " + country
        else:
            new_loc = name

        print("Geocoding API successfully found:", new_loc)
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

    return json_status, lat, lng, new_loc


# Program utama
while True:

    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Vehicle profiles available on Graphhopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    profile = ["car", "bike", "foot"]
    vehicle = input("Enter a vehicle profile from the list above: ").lower()

    if vehicle == "quit" or vehicle == "q":
        print("Program terminated.")
        break

    elif vehicle in profile:
        vehicle = vehicle

    else:
        vehicle = "car"
        print("No valid vehicle profile was entered. Using the car profile.")

    loc1 = input("Starting Location: ")

    if loc1.lower() in ["quit", "q"]:
        print("Program terminated.")
        break

    orig = geocoding(loc1, key)

    loc2 = input("Destination: ")

    if loc2.lower() in ["quit", "q"]:
        print("Program terminated.")
        break

    dest = geocoding(loc2, key)

    if (orig[0] == 200 and dest[0] == 200
            and orig[1] != "null" and dest[1] != "null"):

        op = "&point=" + str(orig[1]) + "%2C" + str(orig[2])
        dp = "&point=" + str(dest[1]) + "%2C" + str(dest[2])

        paths_url = route_url + urllib.parse.urlencode({
            "key": key,
            "vehicle": vehicle
        }) + op + dp

        try:
            paths_reply = requests.get(paths_url, timeout=30)
            paths_status = paths_reply.status_code
            paths_data = paths_reply.json()

        except requests.exceptions.RequestException as e:
            print("Routing connection error:", e)
            continue

        print("Routing API Status:", paths_status)

        if paths_status == 200:

            distance = paths_data["paths"][0]["distance"] / 1000
            time = paths_data["paths"][0]["time"] / 1000 / 60

            print("=================================================")
            print("Directions from " + orig[3] + " to " + dest[3] + " by " + vehicle)
            print("=================================================")
            print("Distance:", round(distance, 2), "km")
            print("Travel Time:", round(time, 2), "minutes")
            print("=================================================")

            # Menampilkan petunjuk arah perjalanan
            for each in paths_data["paths"][0]["instructions"]:
                print(each["text"] + " (" +
                      str(round(each["distance"], 2)) + " m)")

            print("**************************************************")

            # Menyimpan perjalanan setelah rute berhasil ditemukan
            save_trip_history(
                orig[3],
                dest[3],
                vehicle,
                distance,
                time
            )

            print("**************************************************")

        else:
            print("Error message:",
                  paths_data.get("message", "Unknown routing error"))
            print("**************************************************")

    else:
        print("Unable to find one or both locations.")
        print("Please try again.")
        print("**************************************************")
