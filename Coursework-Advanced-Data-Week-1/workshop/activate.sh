# A function that will create a venv and install all of our requirements

activate () {
  if [ -d ".venv" ]; then
    source .venv/bin/activate
  elif [[ $1 = "new" ]]; then
    python3 -m venv .venv
    activate
    if [ -f "requirements.txt" ]; then
      pip3 install -r requirements.txt
    else
      echo "No requirements file found"
    fi
  else
    echo "Please run the function with the argument 'new' if you'd like to create a venv."
  fi
}

activate new