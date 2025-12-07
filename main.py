#!/usr/bin/env python
import sys
import os

import argparse
import datetime

from generic import setup_cleanup_on_exit, callback_on_exit
from generic.config import set_active_config
from generic.config_logging import init_logging

##########################################################################################################


def main():
    parser = argparse.ArgumentParser(
        description='??')

    parser.add_argument(
        '--target_env', metavar='target_env', type=str,
        help='target environment (TEST/PROD)')


    parser.add_argument("--static_data", nargs='?', type=bool,
                        const=True, default=False)

    args = parser.parse_args()

    active_config = set_active_config(args.target_env, get_app_name())
    logging = init_logging(active_config)

    logging.info('>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
    logging.info('>> ??? >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')


    logging.info('')
    logging.info('<< ??? <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<')
    logging.info('>> ??? >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')


    logging.info('')
    logging.info('<< ??? <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<')
    logging.info('>> ??? >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')


    logging.info('')
    logging.info('<< ??? <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<')
    logging.info('<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<')

##########################################################################################################

def get_app_name():
    return os.path.splitext(os.path.basename(__file__))[0]

##########################################################################################################


if __name__ == '__main__':
    start_time = datetime.datetime.now()
    sys.__stdout__.write('%s \n' % start_time.ctime())
    sys.__stdout__.flush()

    try:
        setup_cleanup_on_exit()
        main()
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print("KeyboardInterrupt received, exiting...")
        callback_on_exit()

    end_time = datetime.datetime.now()
    sys.__stdout__.write('%s \n' % end_time.ctime())
    sys.__stdout__.write('TOTAL DURATION = %s \n' % (end_time - start_time))
    sys.__stdout__.flush()
