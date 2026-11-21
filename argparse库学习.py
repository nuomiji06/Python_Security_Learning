#学 argparse 库，让脚本支持命令行传参。
import argparse


# ============================================================
# 知识点：自定义 type 校验函数（type 不只可以是 int/float/str）
# ============================================================
def port_type(s):
    v = int(s)
    if not 1 <= v <= 65535:
        raise argparse.ArgumentTypeError(f"端口必须在 1-65535，收到 {s}")
    return v


# ============================================================
# 知识点：子命令处理函数（配合 set_defaults(func=...) 做分发）
# ============================================================
def do_scan(args):
    print("== scan ==")
    print(f"  host={args.host}  port={args.port}  mode={args.mode}")
    print(f"  proto={args.proto}  tag={args.tag}  scan={args.scan}")


def do_ping(args):
    print("== ping ==")
    for h in args.hosts:
        print(f"  {h} x {args.count}")


def do_multi(args):
    print("== multi ==")
    print(f"  pair={args.pair}  maybe={args.maybe}  files={args.files}")


# ============================================================
# 知识点：formatter_class / epilog / prog / description
# ============================================================
def build_parser():
    parser = argparse.ArgumentParser(
        prog="toolbox",
        description="综合演示 argparse 全部常用知识点的工具箱",
        epilog=(
            "示例：\n"
            "  python toolbox.py -vv scan 1.2.3.4 -p 8080 --mode udp --tag a --tag b --tcp --scan\n"
            "  python toolbox.py ping 8.8.8.8 1.1.1.1 -c 2\n"
            "  python toolbox.py multi --pair 1 2 a b c\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    # ---- 全局参数（必须写在子命令之前）----
    # 知识点：action="count"，-v / -vv / -vvv
    parser.add_argument("-v", "--verbose", action="count", default=0,
                        help="详细度，可叠加 -vv")
    # 知识点：metavar + type + default
    parser.add_argument("--config", type=str, default="config.json", metavar="FILE",
                        help="配置文件路径")
    # 知识点：dest 自定义（属性名不等于选项名）
    parser.add_argument("-j", "--jobs", dest="threads", type=int, default=1,
                        help="并发数，结果存到 args.threads")

    # ---- 知识点：子命令 ----
    sub = parser.add_subparsers(dest="cmd", required=True, title="子命令")

    # ==================== 子命令：scan ====================
    p_scan = sub.add_parser("scan", help="扫描单个主机", description="扫描单个主机")
    # 知识点：位置参数（必填）
    p_scan.add_argument("host", help="目标主机")
    # 知识点：自定义 type 校验 + default
    p_scan.add_argument("-p", "--port", type=port_type, default=80,
                        help="端口，默认 80（自定义校验）")
    # 知识点：choices 限定取值
    p_scan.add_argument("--mode", choices=["tcp", "udp", "icmp"], default="tcp",
                        help="扫描模式")
    # 知识点：action="append"，可多次给出 → 列表
    p_scan.add_argument("--tag", action="append", default=[],
                        help="标签，可多次给出")
    # 知识点：action="store_true" 布尔开关
    p_scan.add_argument("--scan", action="store_true", help="是否真正执行扫描")
    # 知识点：互斥组 + action="store_const" + dest 复用
    g = p_scan.add_mutually_exclusive_group()
    g.add_argument("--tcp", action="store_const", const="tcp", dest="proto",
                   help="强制 TCP")
    g.add_argument("--udp", action="store_const", const="udp", dest="proto",
                   help="强制 UDP")
    # 知识点：set_defaults 把处理函数挂到 args 上
    p_scan.set_defaults(func=do_scan)

    # ==================== 子命令：ping ====================
    p_ping = sub.add_parser("ping", help="Ping 一个或多个主机")
    # 知识点：位置参数 nargs="+"（1 个或多个）
    p_ping.add_argument("hosts", nargs="+", help="一个或多个主机")
    p_ping.add_argument("-c", "--count", type=int, default=4, metavar="N",
                        help="Ping 次数")
    p_ping.set_defaults(func=do_ping)

    # ==================== 子命令：multi ====================
    p_multi = sub.add_parser("multi", help="演示 nargs 各取值")
    # 知识点：nargs=2 恰好两个 + metavar 用元组
    p_multi.add_argument("--pair", nargs=2, type=int, metavar=("A", "B"),
                         help="正好两个整数")
    # 知识点：nargs="?"（0 或 1 个）+ const
    p_multi.add_argument("--maybe", nargs="?", const="DEFAULT",
                         help="0 或 1 个值；--maybe 无值时用 const")
    # 知识点：位置参数 nargs="*"（0 个或多个）
    p_multi.add_argument("files", nargs="*", help="0 个或多个文件")
    p_multi.set_defaults(func=do_multi)

    return parser


def main(argv=None):
    parser = build_parser()
    # 知识点：parse_args 可手动传列表（测试友好）；不传则读 sys.argv[1:]
    args = parser.parse_args(argv)

    print("== 全局参数 ==")
    print(f"  verbose={args.verbose}  config={args.config}  "
          f"threads={args.threads}  cmd={args.cmd}")

    # 知识点：子命令分发（避免一长串 if/elif）
    args.func(args)


if __name__ == "__main__":
    main()