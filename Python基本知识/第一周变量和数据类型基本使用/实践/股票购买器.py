# ==========================================
# 第一部分：数据层（全局变量，保存系统状态）
# ==========================================

# 1. 股票行情：字典（代码 -> 单价）
stocks = {
    "AAPL": 180.0,
    "NVDA": 140.0,
    "TSLA": 250.0,
    "MSFT": 420.0
}

# 2. 账户信息：嵌套字典（现金 + 持仓字典）
account = {
    "cash": 10000.0,
    "positions": {}  # 买入后会变成 {"AAPL": 10}
}

# 3. 交易记录：列表嵌套字典（按时间顺序记录每一笔成交）
trades = []


# ==========================================
# 第二部分：业务层（封装独立的功能函数）
# ==========================================

def show_market():
    """查看股票行情"""
    print("\n====== 股票行情 ======")
    for symbol, price in stocks.items():
        print(f"{symbol:<6} | ${price:>8.2f}")


def buy(symbol, quantity):
    """买入股票，返回 True 表示成功，False 表示失败"""
    # 1. 校验股票代码是否存在
    if symbol not in stocks:
        print(f"买入失败：未找到股票代码 {symbol}")
        return False

    # 2. 校验买入数量是否合法
    if quantity <= 0:
        print("买入失败：买入数量必须大于 0")
        return False

    # 3. 计算所需资金并校验余额
    price = stocks[symbol]
    cost = price * quantity
    if cost > account["cash"]:
        print(f"买入失败：资金不足（需要 ${cost:.2f}，当前可用 ${account['cash']:.2f}）")
        return False

    # 4. 更新账户状态（扣钱 + 加仓）
    account["cash"] -= cost
    # dict.get(symbol, 0) 表示：如果已有持仓就取原数量，没有就默认 0
    account["positions"][symbol] = account["positions"].get(symbol, 0) + quantity

    # 5. 记录交易流水
    trades.append({
        "symbol": symbol,
        "side": "BUY",
        "quantity": quantity,
        "price": price
    })

    print(f"买入成功：{symbol} × {quantity}，花费 ${cost:.2f}")
    return True


def sell(symbol, quantity):
    """卖出股票，返回 True 表示成功，False 表示失败"""
    # 1. 校验是否持有该股票
    if symbol not in account["positions"]:
        print(f"卖出失败：当前未持有 {symbol}")
        return False

    # 2. 校验卖出数量是否合法
    if quantity <= 0:
        print("卖出失败：卖出数量必须大于 0")
        return False

    # 3. 校验持仓数量是否足够
    owned = account["positions"][symbol]
    if quantity > owned:
        print(f"卖出失败：持仓不足（当前仅持有 {owned} 股）")
        return False

    # 4. 更新账户状态（加钱 + 减仓）
    price = stocks[symbol]
    revenue = price * quantity
    account["cash"] += revenue
    account["positions"][symbol] -= quantity

    # 如果全部卖光了，从持仓字典中删除该键，保持数据整洁
    if account["positions"][symbol] == 0:
        del account["positions"][symbol]

    # 5. 记录交易流水
    trades.append({
        "symbol": symbol,
        "side": "SELL",
        "quantity": quantity,
        "price": price
    })

    print(f"卖出成功：{symbol} × {quantity}，获得 ${revenue:.2f}")
    return True


def show_positions():
    """查看当前账户现金与持仓"""
    print("\n====== 账户持仓 ======")
    print(f"可用资金: ${account['cash']:.2f}")

    if not account["positions"]:
        print("当前无持仓")
        return

    for symbol, quantity in account["positions"].items():
        market_value = stocks[symbol] * quantity
        print(f"{symbol:<6} | 数量: {quantity:<5} | 市值: ${market_value:.2f}")


def show_trades():
    """查看历史交易记录"""
    print("\n====== 交易记录 ======")
    if not trades:
        print("暂无交易记录")
        return

    for i, trade in enumerate(trades, start=1):
        amount = trade["price"] * trade["quantity"]
        print(
            f"{i}. [{trade['side']:<4}] {trade['symbol']} × {trade['quantity']} "
            f"@ ${trade['price']:.2f} (总额: ${amount:.2f})"
        )


def calculate_assets():
    """计算账户总资产（现金 + 所有持仓市值）"""
    total = account["cash"]
    for symbol, quantity in account["positions"].items():
        total += stocks[symbol] * quantity
    return total


# ==========================================
# 第三部分：控制层（主循环与用户交互）
# ==========================================

def main():
    while True:
        print("\n====== 股票交易系统 V1.0 ======")
        print("1. 查看行情")
        print("2. 买入股票")
        print("3. 卖出股票")
        print("4. 查看持仓")
        print("5. 查看交易记录")
        print("6. 查看总资产")
        print("0. 退出系统")

        choice = input("请输入指令：").strip()

        if choice == "1":
            show_market()

        elif choice == "2":
            symbol = input("股票代码：").strip().upper()
            try:
                quantity = int(input("买入数量："))
            except ValueError:
                print("输入错误：数量必须是整数")
                continue
            buy(symbol, quantity)

        elif choice == "3":
            symbol = input("股票代码：").strip().upper()
            try:
                quantity = int(input("卖出数量："))
            except ValueError:
                print("输入错误：数量必须是整数")
                continue
            sell(symbol, quantity)

        elif choice == "4":
            show_positions()

        elif choice == "5":
            show_trades()

        elif choice == "6":
            total_assets = calculate_assets()
            print(f"\n当前账户总资产：${total_assets:.2f}")

        elif choice == "0":
            print("已退出系统，再见！")
            break

        else:
            print("无效指令，请输入 0-6 之间的数字")


if __name__ == "__main__":
    main()