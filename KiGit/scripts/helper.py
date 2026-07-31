import sexpdata
import scripts.BasicChange as bc

def extract_parameters(element):
    # convert string into S-expression
    if isinstance(element, str):
        element = sexpdata.loads(element)

    params = {}
    # we skip first entry since its only component part
    for item in element[1:]:
        #we process s-expression lists
        if isinstance(item, list):
            # first element is the parameter name
            key = str(item[0])
            #UUID not relevant for user
            if key == "uuid":
                continue
            #parameter with single values
            if len(item) == 2:
                params[key] = str(item[1])
            #parameters with multiple values
            else:
                params[key] = sexpdata.dumps(item[1:])
    #return extracted parameters for the Renderer
    return params

def format_parameters(changes, detail):
    """
    Formats component parameters according to the requested details
    detail:
        []              -> no output
        ["all"]         -> all parameters
        ["start"]       -> only start
        ["start","end"] -> only start and end
    """
    #if no details
    if not detail:
        return "-"

    all_params = []
    #we go thorugh components
    for change in changes:
        # Modified components
        if isinstance(change, bc.ComponentModified):
            # only show modified values if requested
            if "modified" not in detail:
                continue
            changed = get_modified_parameters(change.before, change.after)
            if not changed:
                continue
            if all_params:
                all_params.append("")
            all_params.append("[Modified]")
            for key, values in changed.items():
                all_params.append(f"{key}: {values['before']} -> {values['after']}")
            continue
        # Added / Removed components
        params = extract_parameters(change.component)
        match_params = []
        for key, value in params.items():
            if "all" in detail:
                match_params.append(f"{key}={value}")
            elif key in detail:
                match_params.append(f"{key}={value}")
    # nothing requested for this component
        if not match_params:
            continue
        if all_params:
            all_params.append("")
        if isinstance(change, bc.ComponentAdded):
            all_params.append("[Added]")
        elif isinstance(change, bc.ComponentRemoved):
            all_params.append("[Removed]")
        all_params.extend(match_params)      
    #formatted output getting returned 
    return "\n".join(all_params) if all_params else "-"

def filter_parameters(params, detail):
    """
    Filters a parameter dictionary for JSON output.
    Returns:
        {}                  -> no details requested
        params              -> all parameters requested
        filtered dict       -> only the selected parameters
    """
    #if no details
    if not detail:
        return {}
    # Return the complete parameter set
    if "all" in detail:
        return params
    # Return only the parameters requested in a dictionary
    filtered_params = {}
    # Iterate over all extracted parameters and keep requested ones
    for key, value in params.items():
        if key in detail:
            filtered_params[key] = value

    return filtered_params
def get_modified_parameters(before, after):
    """
    Returns only the parameters that actually changed.
    Output format:
    {
        "width": {"before": "0.25", "after": "0.5"},
        "layer": {"before": "F.Cu", "after": "B.Cu"}
    }
    """
    before_params = extract_parameters(before)
    after_params = extract_parameters(after)
    changed = {}
    tracked  = {"width", "layer", "net", "pts","start","end","stroke"}
    for key in tracked:
        if before_params.get(key) != after_params.get(key):
            changed[key] = {"before": before_params.get(key),"after":after_params.get(key)}
    return changed