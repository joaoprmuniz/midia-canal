b="http://images-assets.nasa.gov/video"
a="KSC-20261113-VP-FJM01-Space Starts Here A Conversation with NASA Administrator Jared Isaacman WON_M28460"
c="KSC-20261023-VP-RTD01-001-ARTEMIS-ACCELERATION-CONFERENCE-PROGRAM-1080-M27955"
for id in "$a" "$c"; do
  echo "=== SRT $id"
  curl -s -G --data-urlencode "x=1" -o /dev/null "https://example.invalid" 2>/dev/null
  u="$b/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$id")/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$id").srt"
  curl -sL "$u" | sed 's/\r//' | awk 'BEGIN{RS="";FS="\n"}{t=$2; $1="";$2=""; gsub(/\n/," ",$0); print substr(t,1,8) " " $0}' 
done
