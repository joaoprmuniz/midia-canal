for q in "artemis news conference" "astronaut interview" "NASA administrator" "ISS crew" "science briefing" "Isaacman"; do
  echo "=== $q"
  curl -s "https://images-api.nasa.gov/search?q=$(echo $q | sed 's/ /%20/g')&media_type=video&year_start=2026&page_size=25" | jq -r '.collection.items[] | "\(.data[0].date_created[0:10]) | \(.data[0].nasa_id) | \(.data[0].title[0:90])"' | sort -r | head -25
done
