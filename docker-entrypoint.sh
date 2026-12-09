#!/bin/bash

cd /home/idp
# Wait for the database if necessary
if [ -n "${STEX_DBHOST}" ]; then
    dbport=$STEX_DBPORT
    if [ -z "${STEX_DBPORT}" ]; then
        case $STEX_DBENGINE in
            mysql)
            dbport="3306"
            ;;
            postgresql_psycopg2)
            dbport="5432"
            ;;
        esac
    fi
    now=$(date)
    echo $now
    echo "Waiting for ${STEX_DBHOST}:${dbport} to come online"
    ./wait-for-it.sh "${STEX_DBHOST}:${dbport}" -t 60 -- echo "######### Initialising Stexaminer #########"
fi

# Do the necessary DB migrations
echo "######### Doing database migrations #########"
cd /home/idp
echo "### Pack py-model changes into a file ('makemigrations')###"
#python manage.py makemigrations
python manage.py makemigrations api_app
echo "### Apply those changes to the database ('migrate') ###"
#python manage.py migrate --run-syncdb
python manage.py migrate    ### what is the difference to above?!

# Start celery worker
echo "######### Starting Celery workers #########"
#celery -E -A idp3_async_api_djproj worker &
#celery -A idp3_async_api_djproj worker --config=settings &     ### Error: No such option: --config
#celery -A idp3_async_api_djproj worker -B --loglevel=DEBUG &    ### -B: start the worker with embedded Beat
celery -A idp3_async_api_djproj worker --loglevel=DEBUG &
celery -A idp3_async_api_djproj beat --loglevel=INFO &      ### run beat as a separate process, i.e. not embedded into the worker processes
                ### beat is needed for scheduled celery tasks;
                ### see also CELERY_BEAT_SCHEDULE in idp3_async_api_djproj/settings.py

# Start Django server
echo "######### Starting Django server #########"
python manage.py runserver 0.0.0.0:8000

# Start flower web app to provide real-time information about the status of 
# Celery workers and tasks
##echo "######### Starting Celery flower #########"
##celery -A idp3_async_api_djproj flower
