import pandas as pd

def clean_cell(cell: str):
    """
        Changes cell format to anticipated
    """
    chars = ",{}()"
    cell = cell.translate(str.maketrans("", "", chars))
    cell = "".join(c for c in cell if c.isalpha())
    if cell == "":
        return None
    else:
        return cell
    
def print_read_data(equasions, A, w):
    """
        Prints results.
         A  - alphabet
         w  - word with letters from A
        (x) - equasion associated with letter x from A
    """
    print(f"DATA:\n")
    print(f"A = {", ".join(sorted(list(A)))}\n")
    print(f"w = {w}\n")
    for a in sorted(list(A)):
        print(f"({a}) {list(equasions[a].keys())[0]} = f({", ".join(list(equasions[a].values())[-1])})")
    print()

def read_file(file_name: str = "data.csv", print_data: bool = True):
    """
        Reading file and processing data to anticipated format
        Returns equasions, alphabet A, word w
    """

    df = pd.read_csv(file_name, sep=" ", engine="python", header=None)

    df = df.applymap(lambda x: clean_cell(x) if isinstance(x, str) else x)

    data = dict()
    for _, inner_d in df.to_dict(orient="index").items():
        inner_d_list = list(inner_d.values())[::-1]

        key = inner_d_list.pop()
        variable_key = inner_d_list.pop()

        if variable_key is None:
            data[key] = {v for v in inner_d_list if v is not None}
        else:
            data[key] = {variable_key: {v for v in inner_d_list if v is not None}}
        
    A = data.pop("A")
    w = list(data.pop("w"))[0]
    equasions = dict()

    equasions = data

    if print_data:
        print_read_data(equasions, A, w)

    return equasions, A, w

