import asyncio
from Planet import Planet
from Form import Form


async def main():
    planet = Planet()
    form = Form(planet)
    await asyncio.gather(
        planet.generation_cycle(),
        form.loop()
    )


if __name__ == '__main__':
    asyncio.run(main())
    # ioloop = asyncio.get_event_loop()
    # asyncio.set_event_loop(ioloop)
    # tasks = [
    #     ioloop.create_task(planet.generation_cycle()),
    #     ioloop.create_task(form.loop())
    # ]
    # ioloop.run_until_complete(asyncio.wait(tasks))
    # ioloop.close()

