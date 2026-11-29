for id in "KSC-20261113-VP-FJM01-Space Starts Here A Conversation with NASA Administrator Jared Isaacman WON_M28460" "iss075m262661716_NASA_Astronaut_Discusses_Life_in_Space_with_Brain_Surgeon’s_Take_Podcast_260923" "KSC-20261023-VP-RTD01-001-ARTEMIS-ACCELERATION-CONFERENCE-PROGRAM-1080-M27955"; do
  echo "=== $id"
  enc=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$id")
  curl -s "https://images-api.nasa.gov/asset/$enc" | jq -r '.collection.items[].href' | grep -Ei 'mp4|srt|vtt|json' 
  curl -s "https://images-api.nasa.gov/metadata/$enc" | jq -r '.location' 2>/dev/null
done
