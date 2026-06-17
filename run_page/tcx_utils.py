import xml.etree.ElementTree as ET

CONNECT_API_PART_NUMBER = "006-D2449-00"

TCX_TYPE_DICT = {
    0: "Hiking",
    1: "Running",
    2: "Biking",
}

TCX_NAMESPACES = {
    "xmlns": "http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2",
    "xmlns:ns5": "http://www.garmin.com/xmlschemas/ActivityGoals/v1",
    "xmlns:ns3": "http://www.garmin.com/xmlschemas/ActivityExtension/v2",
    "xmlns:ns2": "http://www.garmin.com/xmlschemas/UserProfile/v2",
    "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
    "xmlns:ns4": "http://www.garmin.com/xmlschemas/ProfileExtension/v1",
    "xsi:schemaLocation": (
        "http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2 "
        "http://www.garmin.com/xmlschemas/TrainingCenterDatabasev2.xsd"
    ),
}


def create_tcx_root():
    """Create a <TrainingCenterDatabase> root element with standard namespaces."""
    root = ET.Element("TrainingCenterDatabase", TCX_NAMESPACES)
    ET.ElementTree(root)
    return root


def create_tcx_activity(sport_type, start_time_str, creator_name=None):
    """
    Build the Activities > Activity boilerplate with Id and optional Creator.

    Returns (activities_elem, activity_elem, activity_lap_elem) so callers
    can attach laps / tracks.
    """
    activities = ET.Element("Activities")
    activity = ET.Element("Activity", {"Sport": sport_type})
    activities.append(activity)

    activity_id = ET.Element("Id")
    activity_id.text = start_time_str
    activity.append(activity_id)

    if creator_name:
        creator = ET.Element("Creator", {"xsi:type": "Device_t"})
        activity.append(creator)
        name_elem = ET.Element("Name")
        name_elem.text = creator_name
        creator.append(name_elem)
        product_id = ET.Element("ProductID")
        product_id.text = "3441"
        creator.append(product_id)

    lap = ET.Element("Lap", {"StartTime": start_time_str})
    activity.append(lap)

    return activities, activity, lap


def create_tcx_author(part_number=CONNECT_API_PART_NUMBER):
    """Build the <Author> element commonly appended to TCX documents."""
    author = ET.Element("Author", {"xsi:type": "Application_t"})
    name = ET.Element("Name")
    name.text = "Connect Api"
    author.append(name)
    lang = ET.Element("LangID")
    lang.text = "en"
    author.append(lang)
    part = ET.Element("PartNumber")
    part.text = part_number
    author.append(part)
    return author


def formated_input(run_data, run_data_label, tcx_label):
    """Load a value from *run_data[run_data_label]* into a TCX element."""
    elem = ET.Element(tcx_label)
    elem.text = str(run_data[run_data_label])
    return elem
