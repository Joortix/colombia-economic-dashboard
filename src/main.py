from downloader import create_sample_dataset, save_dataset


def main():

    df = create_sample_dataset()

    output = save_dataset(
        df,
        "inflation_sample.csv"
    )

    print(df)

    print(f"\nArchivo guardado en:\n{output}")


if __name__ == "__main__":
    main()