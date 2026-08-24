# omdb_utils.py
#import requests

#def get_movie_details(title, api_key):

 #   url = f"http://www.omdbapi.com/?t={title}&plot=full&apikey={api_key}"
   ## res = requests.get(url).json()
   # if res.get("Response") == "True":
    #    result = res.get("Plot", "N/A"), res.get("Poster", "N/A")
    #    plot = result[0]
    #    poster = result[1]
    #    return plot, poster

   # return "N/A", "N/A"

import requests
import urllib.parse

def get_movie_details(title, api_key):
    encoded_title = urllib.parse.quote(title)
    url = f"http://www.omdbapi.com/?t={encoded_title}&plot=full&apikey={api_key}"
    
    res = requests.get(url).json()
    
    print("DEBUG:", title, res)   # 👈 ADD THIS LINE
    
    if res.get("Response") == "True":
        plot = res.get("Plot", "N/A")
        poster = res.get("Poster", "N/A")
        return plot, poster

    return "N/A", "N/A"
