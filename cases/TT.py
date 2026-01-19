import asyncio


# 定义生产者协程
async def producer(queue):
    for i in range(5):
        # 模拟生产数据
        item = f"Item {i}"
        print(f"生产者生产了: {item}")
        # 将数据放入队列
        await queue.put(item)
        # 模拟生产耗时
        await asyncio.sleep(1)
    # 发送结束信号
    await queue.put(None)


# 定义消费者协程
async def consumer(queue):
    while True:
        # 从队列中取出数据
        item = await queue.get()
        if item is None:
            # 收到结束信号，退出循环
            break
        print(f"消费者消费了: {item}")
        # 模拟消费耗时
        await asyncio.sleep(0.5)


async def main():
    # 创建异步队列
    queue = asyncio.Queue()
    # 创建生产者和消费者任务
    producer_task = asyncio.create_task(producer(queue))
    consumer_task = asyncio.create_task(consumer(queue))
    # 等待生产者任务完成
    await producer_task
    # 等待消费者任务完成
    await consumer_task


if __name__ == "__main__":
    # 启动事件循环
    # asyncio.run(main())
    device_id = '2024013110003531'
    DATA_HEX = 'A5 09 08 98 62 02 40 41 60 02 0D 37 2f 00 61 33 31 35 30 2e 37 38 37 36 36 4e 31 31 37 31 31 2e 39 33 32 38 34 45 00 07 00 08 00 08 00 00 0A 00 25 00 01 0A 00 26 00 02 0A 00 27 00 03 0A 00 28 18 26 12'
    hex_data_strip = DATA_HEX.replace(' ', '')
    print(hex_data_strip)
    hex_data_new = hex_data_strip[:4] + device_id + hex_data_strip[20:]
    print(hex_data_new)