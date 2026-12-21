# Contributing to Human Taxonomy

Thanks for helping. There are two ways to contribute.

## Suggest a change

Open an issue with one of the templates:

- **Propose a new class** for something the taxonomy can't classify today.
- **Fix a seed or definition** that is wrong, misplaced or unclear.

Real examples help most: the queries, content or product data that you couldn't classify well.

## Change the data

1. Edit the category file in `data/categories/`. **Never edit `dist/` by hand.**
2. Run the build:

   ```bash
   pip install -r requirements.txt
   python scripts/build.py
   pytest
   ```

3. Commit both your `data/` change and the regenerated `dist/` files, and open a pull request.

The same checks run automatically on every pull request.

## Rules the build enforces

- **Class IDs are permanent.** Never remove, renumber or repurpose a published class ID. To retire one, remove it from its category and add it to `data/reserved.yml` with a note saying where its meaning went. The number is never reused.
- A class ID's number matches its category: `12X` lives in category 12.
- New classes take the next free letter in their category.
- Every class has a name, a definition and exactly **ten** seeds.
- Seeds are lowercase and unique across the whole taxonomy.

## Guidelines

- **Classify by the role the thing plays.** A company is a Brand, a person is a Persona, an activity is a Pursuit, a creative work is Media.
- **Definitions say what is in, and when helpful, what is out.** For example: "as distinct from pet care (12S)".
- **Seeds mix instances and concepts:** a few well-known examples (tokyo) and a few general terms (destination). Prefer widely recognized terms, and examples from outside the US and Europe are welcome.
