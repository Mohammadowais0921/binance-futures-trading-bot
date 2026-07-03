from bot.cli import run_cli
from bot.logging_config import logger


def main():
    logger.info("=" * 60)
    logger.info("Trading Bot Started")
    logger.info("=" * 60)

    run_cli()


if __name__ == "__main__":
    main()