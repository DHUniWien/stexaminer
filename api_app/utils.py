'''
	Some utility functions to help algorithm runs, etc.
'''
import os
import string
import random
import logging
import time
import shutil
from . settings import KEEP_INPUTSANDRESULTS_DAYS
from django.template.defaultfilters import slugify
from django.shortcuts import get_object_or_404


def id_generator(size=8, chars=string.ascii_uppercase + string.digits):
	''' Semiunique ID generator -- copypaste code.

		Source:	http://stackoverflow.com/questions/2257441/python-random-string-generation-with-upper-case-letters-and-digits

		size:	length of the random string. Default 8.
		chars:	set of chars from which the string is created

		Returns random string.
	'''
	return ''.join(random.choice(chars) for x in range(size))

def cleanup_tempfilesanddirs():
    """ intended to remove script files as well as input and result data files and directories 
        in /home/idp/files/ folder which are older than KEEP_INPUTSANDRESULTS_DAYS 
        Temporary folders contain: 
        - input data file: *_indata.json    (where * represents the run-id)
        - result file: *_result.json		(where * represents the run-id)
        - calculation scripts (*.idp, json.lua)
        e.g.:
        .
		├── 20261117-101221-6FAHLR3E
		   ├── 1_indata.json
		   ├── 1_result.json
		   ├── findClasses.idp
		   ├── findGroupings.idp
		   ├── findSources.idp
		   ├── json.lua
		   ├── main.idp
		   ├── main_divbyzero.idp
		   ├── main_intentional-error.idp
		   └── readData.idp

    """
    logger = logging.getLogger("api_app.execute_calc")
    directory = "/home/idp/files"
    retention_seconds = int(KEEP_INPUTSANDRESULTS_DAYS) * 24 * 60 * 60

    # add 3 days for quickly testing the cleanup (and set settings.py/KEEP_INPUTSANDRESULTS_DAYS = 1):
    #reference_time = time.time() + 3 * 24 * 60 * 60
    reference_time = time.time()	### = NOW as Unix timestamp in seconds
    cutoff = reference_time - retention_seconds

    logger.info("############## RUNNING cleanup_tempfilesanddirs() #############")
    try:
        with os.scandir(directory) as entries:
            for entry in entries:
                try:
                    if not entry.is_dir(follow_symlinks=False):
                        continue
                    if entry.stat(follow_symlinks=False).st_mtime <= cutoff:
                        shutil.rmtree(entry.path)
                        logger.info("successfully deleted: %s", entry.path)
                except OSError:
                    logger.exception("failed to cleanup this directory: %s", entry.path)
    except OSError:
        logger.exception("Working directory could not be read: %s", directory)


"""

def validate_json(json_data, algo_id):
	''' Validate that json contains all the needed parameters 

	returns 2-tuple (boolean, error message). If boolean is true, json
	is valid, otherwise the error message informs what is missing.
	'''

	if 'userid' not in json_data: return (False, "No userid given.")
	if 'content' not in json_data: return (False, "No data key present")
	if 'content.groupings' not in json_data: return (False, "No groupings present")
	if 'content.graph' not in json_data: return (False, "No stemmastring present")
	if 'content.command' not in json_data: return (False, "No algorithm present")
	
	if 'return_host' not in json_data: return (False, "No return_host present")
	if 'return_path' not in json_data: return (False, "No return_path present")

	

	params = json_data['parameters']
	for arg in algorithm.args.all().filter(external = True):
		if arg.key in params:
			value = params[arg.key]
			if not validate_parameter(value, arg.value):
				return (False, "Parameter %s = %s had wrong type. Expected %s." %\
					(arg.key, value, arg.value))
		else:
			return (False, "No parameter %s present" % (arg.key))

	return (True, "")


def validate_parameter(value, param_type):
	''' Validate, that value can be converted safely into param_type. '''
	if param_type == "positive_integer":
		if type(value) == int:
			return value > 0
		else:
			return False
	if param_type == "integer":
		return type(value) == int
	if param_type == "float":
		return type(value) == float
	if param_type == "boolean":
		if type(value) == bool:
			return True
		else:
			return False
	if param_type == "string":
		return type(str(value)) == str
	return False
"""
