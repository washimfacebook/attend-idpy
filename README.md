# Staff attendance check in ID reader Python

Clocks staff in and out with a face check that cannot be faked with a photo. This is the ID reader Python version, written in Python.

Terminal captures, liveness runs, and the match decides whether the punch is recorded.

The matching runs in the FaceOnLive SDK, so the images stay on your own device or server.

## Getting it running

1. Install the requirements with `pip install -r requirements.txt`.
2. Start the document service on port 8082.
3. Run `python app.py` and open http://127.0.0.1:8000. Test with documents you're allowed to use.

## Files

- `app.py`
- `requirements.txt`
- `frontend/index.html`
- `frontend/styles.css`
- `frontend/app.js`

## Things to know

The result is the raw engine JSON, so read `errorCode` and not the HTTP status.

Feel free to copy any of this into your own project.
