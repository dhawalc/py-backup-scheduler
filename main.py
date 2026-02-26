# main.py

import argparse
from scheduler import BackupScheduler

def main():
    parser = argparse.ArgumentParser(description="A simple, CLI-based backup scheduler")
    parser.add_argument('cron_expression', type=str, help='Cron expression for scheduling backups')
    parser.add_argument('--target', type=str, required=True, choices=['local', 'cloud'], help='Backup target (local/cloud)')
    parser.add_argument('--destination', type=str, required=True, help='Destination path or URL for the backup')
    parser.add_argument('--encrypt', action='store_true', help='Enable encryption of the backup')
    parser.add_argument('--compress', action='store_true', help='Enable compression of the backup')

    args = parser.parse_args()

    scheduler = BackupScheduler(
        cron_expression=args.cron_expression,
        target=args.target,
        destination=args.destination,
        encrypt=args.encrypt,
        compress=args.compress
    )

    try:
        scheduler.schedule()
        print("Backup scheduled successfully.")
    except Exception as e:
        print(f"Failed to schedule backup: {e}")

if __name__ == "__main__":
    main()