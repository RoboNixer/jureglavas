cd ~/vid/parcel; rm -f p_[0-9]*.jpg; python3 mkset.py; python3 film.py test $1 ${2:-.5} 2>&1 | grep -E "Error|line [0-9]+|^T "; python3 sheet.py ${3:-5} $(ls p_[0-9]*.jpg)
