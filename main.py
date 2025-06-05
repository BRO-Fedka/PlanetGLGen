import asyncio


def run_generation():
    pass


def run_visualization():
    pass


if __name__ == '__main__':
    ioloop = asyncio.get_event_loop()
    tasks = [
        ioloop.create_task(run_generation),
        ioloop.create_task(run_visualization)
    ]
    ioloop.run_until_complete(asyncio.wait(tasks))
    ioloop.close()
