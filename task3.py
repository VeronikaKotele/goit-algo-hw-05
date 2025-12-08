import timeit
import random
from kmp_search import kmp_search
from boyer_moore_search import boyer_moore_search
from rabin_karp_search import rabin_karp_search

number_of_repeated_exec = int(input("Enter number of times to repeat execution for time measurement (e.g., 1000): "))
number_of_random_patterns = int(input("Enter number of random patterns to generate for testing (e.g., 10): "))

def get_string_pattern_search_average_time(source_string: str, patterns: list[str], search_function: callable) -> float:
    total_time = 0.0
    for pattern in patterns:
        print(f"Measuring time for pattern: '{pattern}' in source_string {source_string[:10]}... using {search_function.__name__}")
        exec_time = timeit.timeit(lambda: search_function(source_string, pattern), number=number_of_repeated_exec)
        print(f"Time taken: {exec_time} seconds")
        total_time += exec_time
    average_time = total_time / len(patterns) if patterns else 0.0
    return average_time

def compare_string_pattern_search_for_file(source_file_name: str) -> dict[str, float]:
    """
    Порівнює позиції першого входження підрядка в основний рядок,
    використовуючи три різні алгоритми пошуку підрядка.
    Використовуючи timeit, треба виміряти час виконання кожного алгоритму для двох видів підрядків: одного, що дійсно існує в тексті, та іншого — вигаданого
    """
    source_string = ""
    with open(source_file_name, 'r', encoding='utf-8') as file:
        source_string = file.read()

    # Create some random patterns that should exist in the source_string
    patterns_to_be_found = []
    for _ in range(number_of_random_patterns):
        rand_pattern_length = random.randint(3, 20)
        rand_pattern_starting_index = random.randint(0, len(source_string) - rand_pattern_length)
        pattern = source_string[rand_pattern_starting_index: rand_pattern_starting_index + rand_pattern_length]
        patterns_to_be_found.append(pattern)

    # Create some random patterns that should not exist in the source_string
    patterns_do_not_exist = []
    for _ in range(number_of_random_patterns):
        rand_pattern_length = random.randint(3, 20)
        pattern = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=rand_pattern_length))
        patterns_do_not_exist.append(pattern)

    results = {
        "KMP-found-average":          get_string_pattern_search_average_time(source_string, patterns_to_be_found, kmp_search),
        "Boyer-Moore-found-average":  get_string_pattern_search_average_time(source_string, patterns_to_be_found, boyer_moore_search),
        "Rabin-Karp-found-average":   get_string_pattern_search_average_time(source_string, patterns_to_be_found, rabin_karp_search),
        "KMP-hasnt-average":         get_string_pattern_search_average_time(source_string, patterns_do_not_exist, kmp_search),
        "Boyer-Moore-hasnt-average": get_string_pattern_search_average_time(source_string, patterns_do_not_exist, boyer_moore_search),
        "Rabin-Karp-hasnt-average":  get_string_pattern_search_average_time(source_string, patterns_do_not_exist, rabin_karp_search),
    }
    return results

if __name__ == "__main__":
    results1 = compare_string_pattern_search_for_file('стаття 1.txt')
    results2 = compare_string_pattern_search_for_file('стаття 2.txt')

    average_when_pattern_exists = {
        "KMP": (results1["KMP-found-average"] + results2["KMP-found-average"]) / 2,
        "Boyer-Moore": (results1["Boyer-Moore-found-average"] + results2["Boyer-Moore-found-average"]) / 2,
        "Rabin-Karp": (results1["Rabin-Karp-found-average"] + results2["Rabin-Karp-found-average"]) / 2,
    }
    best_when_pattern_exists = min(average_when_pattern_exists, key=average_when_pattern_exists.get)

    average_when_pattern_not_exists = {
        "KMP": (results1["KMP-hasnt-average"] + results2["KMP-hasnt-average"]) / 2,
        "Boyer-Moore": (results1["Boyer-Moore-hasnt-average"] + results2["Boyer-Moore-hasnt-average"]) / 2,
        "Rabin-Karp": (results1["Rabin-Karp-hasnt-average"] + results2["Rabin-Karp-hasnt-average"]) / 2,
    }
    best_when_pattern_not_exists = min(average_when_pattern_not_exists, key=average_when_pattern_not_exists.get)

    # md_file.write results in aligned markdown table format
    with open('results.md', 'w', encoding='utf-8') as md_file:
        
        label_width = 33
        kmp_width = 14
        bm_width = 17
        rk_width = 14
        row_template = (
            f"| {{label:<{label_width}}} | {{kmp:>{kmp_width}}} | {{bm:>{bm_width}}} | {{rk:>{rk_width}}} |\n"
        )

        md_file.write(row_template.format(
            label="Pattern search average Time",
            kmp="KMP",
            bm="Boyer-Moore",
            rk="Rabin-Karp",
        ))
        md_file.write(row_template.format(
            label="-" * label_width,
            kmp="-" * kmp_width,
            bm="-" * bm_width,
            rk="-" * rk_width,
        ))
        md_file.write(row_template.format(
            label="article 1 - pattern exists",
            kmp=f"{results1['KMP-found-average']:.10f}",
            bm=f"{results1['Boyer-Moore-found-average']:.10f}",
            rk=f"{results1['Rabin-Karp-found-average']:.10f}",
        ))
        md_file.write(row_template.format(
            label="article 1 - pattern not found",
            kmp=f"{results1['KMP-hasnt-average']:.10f}",
            bm=f"{results1['Boyer-Moore-hasnt-average']:.10f}",
            rk=f"{results1['Rabin-Karp-hasnt-average']:.10f}",
        ))
        md_file.write(row_template.format(
            label="article 2 - pattern exists",
            kmp=f"{results2['KMP-found-average']:.10f}",
            bm=f"{results2['Boyer-Moore-found-average']:.10f}",
            rk=f"{results2['Rabin-Karp-found-average']:.10f}",
        ))
        md_file.write(row_template.format(
            label="article 2 - pattern not found",
            kmp=f"{results2['KMP-hasnt-average']:.10f}",
            bm=f"{results2['Boyer-Moore-hasnt-average']:.10f}",
            rk=f"{results2['Rabin-Karp-hasnt-average']:.10f}",
        ))
        md_file.write(row_template.format(
            label="the best when pattern exists",
            kmp="yes" if best_when_pattern_exists == "KMP" else "no",
            bm="yes" if best_when_pattern_exists == "Boyer-Moore" else "no",
            rk="yes" if best_when_pattern_exists == "Rabin-Karp" else "no",
        ))
        md_file.write(row_template.format(
            label="the best when pattern not found",
            kmp="yes" if best_when_pattern_not_exists == "KMP" else "no",
            bm="yes" if best_when_pattern_not_exists == "Boyer-Moore" else "no",
            rk="yes" if best_when_pattern_not_exists == "Rabin-Karp" else "no",
        ))

    print("Results written to results.md")
