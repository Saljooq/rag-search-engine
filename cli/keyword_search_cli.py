import argparse
import search


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(
        dest="command", help="Avaliable commands")

    search_parser = subparsers.add_parser(
        "search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")
            search_res = search.search(args.query)
            search_res.sort(key=lambda a: a['id'])
            for i in range(len(search_res[:5])):
                print(f"{i+1}. {search_res[i]['title']}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
