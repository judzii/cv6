[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/xNwWYtnX)
# Analýza růstu buněk

Tvým úkolem bude načíst data z CSV souboru a převést je do vhodné datové struktury, se kterou bude možné dále pracovat.

V tomto úkolu se zaměříš pouze na načtení a zpracování vstupních dat.

Řešení úkolu budeš implementovat v souboru `cells_analysis.py`.

## Vstupní data

Vstupní soubor `samples.csv` obsahuje na každém řádku jeden vzorek buněk. Každý řádek má následující strukturu:

* **První hodnota** je název vzorku.
* **Další hodnoty** jsou velikosti buněk v jednotlivých časových intervalech.

Příklad souboru:

```csv
SampleA,10,12,14,16
SampleB,5,7,9,11
SampleC,3,4,6,8
SampleD,20,22,24,26
```

---

## ÚKOL: Načtení dat

Vytvoř funkci `load_samples()`:
* Funkce přijímá jeden vstupní parametr - název/cestu k souboru (např. `samples.csv`).
* Funkce načte data z CSV souboru a zpracuje je tak, že pro každý řádek oddělí název vzorku od jeho hodnot.
* Funkce vrátí slovník, kde klíči jsou názvy vzorků a hodnotami jsou seznamy čísel (velikosti vzorků), např.:

```python
{
    "SampleA": [10, 12, 14, 16],
    "SampleB": [5, 7, 9, 11]
}
```

---

### Spouštění programu
- Spouštění programu prováděj v souboru `cells_analysis.py` v podmínce `if __name__ == "__main__":`, např.:

  ```python
  if __name__ == "__main__":
      samples = load_samples("samples.csv")
      print("Data načtena a zpracována.")
  ```

### Testování řešení
- Hlavní ověření řešení probíhá po odeslání na GitHub Classroom, kde se automaticky spustí testy.
- Pro rychlejší kontrolu před odesláním můžeš testy spouštět lokálně:
  - všechny testy: `uv run pytest`
  - jeden test soubor: `uv run pytest .\tests\test_load_samples.py`
  - (v případě potřeby nejdřív synchronizuj prostředí příkazem `uv sync`)
- Doporučený postup řešení:
  1. Pro každou funkci si připrav ukázkový vstup pro rychlé testování.
  2. Logiku si nejdřív vyzkoušej jako jednoduchý skript.
  3. Funkční kód zabal do funkce a ověř ho zavoláním funkce s ukázkovým vstupem.
  4. Spusť automatický test pro danou funkci (např. `uv run pytest .\tests\test_load_samples.py`).
  5. Na další funkci přejdi až ve chvíli, kdy aktuální funkce prochází testem.
