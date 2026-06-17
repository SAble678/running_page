import os
import xml.etree.ElementTree as ET

import gpxpy.gpx

GARMIN_TRACKPOINT_NS = (
    "http://www.garmin.com/xmlschemas/TrackPointExtension/v1"
)


def create_gpx_track(track_name, sport_type=None):
    """
    Create a GPX object with a single track and segment, pre-configured
    with the Garmin TrackPointExtension namespace.

    Returns (gpx, gpx_segment) so callers can append points to the segment.
    """
    gpx = gpxpy.gpx.GPX()
    gpx.nsmap["gpxtpx"] = GARMIN_TRACKPOINT_NS

    gpx_track = gpxpy.gpx.GPXTrack()
    gpx_track.name = track_name
    if sport_type:
        gpx_track.type = sport_type
    gpx.tracks.append(gpx_track)

    gpx_segment = gpxpy.gpx.GPXTrackSegment()
    gpx_track.segments.append(gpx_segment)

    return gpx, gpx_segment


def create_gpx_hr_extension(heart_rate):
    """
    Build a <gpxtpx:TrackPointExtension> element containing a heart-rate value.
    """
    return ET.fromstring(
        f'<gpxtpx:TrackPointExtension xmlns:gpxtpx="{GARMIN_TRACKPOINT_NS}">'
        f"<gpxtpx:hr>{heart_rate}</gpxtpx:hr>"
        f"</gpxtpx:TrackPointExtension>"
    )


def create_gpx_extension(heart_rate=None, cadence=None):
    """
    Build a <gpxtpx:TrackPointExtension> element with optional hr and cadence.
    Returns None if neither value is provided.
    """
    if heart_rate is None and cadence is None:
        return None
    hr_str = f"<gpxtpx:hr>{heart_rate}</gpxtpx:hr>" if heart_rate is not None else ""
    cad_str = f"<gpxtpx:cad>{cadence}</gpxtpx:cad>" if cadence is not None else ""
    return ET.fromstring(
        f'<gpxtpx:TrackPointExtension xmlns:gpxtpx="{GARMIN_TRACKPOINT_NS}">'
        f"{hr_str}{cad_str}"
        f"</gpxtpx:TrackPointExtension>"
    )


def download_gpx_file(gpx_data, file_id, folder):
    """
    Write GPX XML data to *folder*/<file_id>.gpx.

    Returns the written file path on success, None on error.
    """
    try:
        file_path = os.path.join(folder, str(file_id) + ".gpx")
        with open(file_path, "w") as fb:
            fb.write(gpx_data)
        return file_path
    except Exception as e:
        print(f"Failed to write GPX for id {file_id}: {e}")
        return None
