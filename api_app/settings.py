''''
	Settings for idp-application. 
'''
#from django import forms
from django.conf import settings

''' idp run status codes. '''
STATUS_CODES = {
	'not_started': -1,
	'running': 1,
	'finished': 0,
	'failure': 2
}

''' give idp additional time [in seconds] to finish the calculation before we answer the requester '''
WAIT_FOR_IDPRESULT = 2

# number of days the inputs & results shall be kept as files
# used to prevent filling the file system
KEEP_INPUTSANDRESULTS_DAYS = 5
