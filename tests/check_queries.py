'''
Runs the three SQL files on an empty MySQL server and compares the results with the right answers.
It is made for the test machine on GitHub: it creates the database dostavki.
'''
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# the rows from all SELECT queries in select.txt, in the same order
EXPECTED = [
    # 1. accounts with more than 80
    ['111', 'savings account', '12323.90'],
    ['222', 'savings account', '41451.29'],
    ['444', 'retirement account', '1444414.20'],
    ['555', 'credit', '425425522.88'],
    # 2. the biggest profit, 3. the profit from all orders
    ['105.89'],
    ['280.06'],
    # 4. the money left after paying
    ['Ivan Ivanov', '425425416.99'],
    ['Kaloyan Miliev', '1444336.30'],
    ['Krasimir Mirchev', '12299.00'],
    ['Mianmar Liliev', '41417.80'],
    # 5. all clients
    ['Ivan Ivanov', '105'],
    ['Kaloyan Miliev', '104'],
    ['Krasimir Mirchev', '101'],
    ['Mianmar Liliev', '102'],
    ['Monika Pokolieva', '103'],
    # 6. order 101
    ['Krasimir Mirchev', 'George Fakil', 'Sofia', 'Banishora'],
    # 7. names from I to L
    ['Ivan Ivanov', '000-000-015'],
    ['Kaloyan Miliev', '000-000-014'],
    ['Krasimir Mirchev', '000-000-011'],
    # 8. orders for each city
    ['Sofia', '3', '208.69'],
    ['Dimitrovgrad', '1', '37.88'],
    ['Pleven', '1', '33.49'],
    # 9. menus without an order
    ['26', 'Zelenchukova supa'],
    # 10. account 111 after paying
    ['12299.00'],
]


def mysql(sql):
    return subprocess.run(['mysql', '--user=root', '--batch', '--skip-column-names'],
                          input=sql, capture_output=True, text=True)


def run_file(name):
    with open(os.path.join(ROOT, name), encoding='utf-8') as f:
        result = mysql(f.read())
    assert result.returncode == 0, f'{name}: {result.stderr}'
    print('runs without errors:', name)
    return [line.split('\t') for line in result.stdout.splitlines()]


if __name__ == '__main__':
    run_file('dostavki1.txt')
    run_file('insert_project.txt')
    rows = run_file('select.txt')
    for row, right in zip(rows, EXPECTED):
        assert row == right, f'the result is {row}, but it should be {right}'
    assert len(rows) == len(EXPECTED), f'{len(rows)} rows instead of {len(EXPECTED)}'
    print('all results are right')

    # a foreign key must refuse an order for an address that does not exist
    result = mysql("INSERT INTO dostavki.orders VALUES (107, '2024-01-01', 9999, 21, 10);")
    assert 'foreign key constraint fails' in result.stderr, result.stderr
    print('a wrong address is refused')
