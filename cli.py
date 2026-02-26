#!/usr/bin/env python3
"""
cli.py

This module provides a command-line interface for managing backup schedules.
"""

import argparse
from typing import List
from py_backup_scheduler.scheduler import BackupScheduler

def main(args: List[str]):
    parser = argparse.ArgumentParser(description='A CLI-based backup scheduler')
    subparsers = parser.add_subparsers(dest='command')

    # Add schedule subcommand
    schedule_parser = subparsers.add_parser('schedule', help='Schedule a new backup')
    schedule_parser.add_argument('cron_expression', type=str, help='Cron expression for the backup schedule')
    schedule_parser.add_argument('target', type=str, help='Backup target (local/cloud)')
    schedule_parser.add_argument('--compress', action='store_true', help='Compress the backup')
    schedule_parser.add_argument('--encrypt', action='store_true', help='Encrypt the backup')

    # Add list subcommand
    list_parser = subparsers.add_parser('list', help='List all scheduled backups')

    args = parser.parse_args(args)

    scheduler = BackupScheduler()

    if args.command == 'schedule':
        scheduler.schedule_backup(
            cron_expression=args.cron_expression,
            target=args.target,
            compress=args.compress,
            encrypt=args.encrypt
        )
        print("Backup schedule added successfully.")
    elif args.command == 'list':
        backups = scheduler.list_backups()
        for backup in backups:
            print(backup)

if __name__ == '__main__':
    import sys
    main(sys.argv[1:])