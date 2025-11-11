from local import add_not_to_file, read_notes

if __name__ == '__main__':
    print('Calling add_not_to_file...')
    res = add_not_to_file('test note from test_append')
    print('add_not_to_file ->', res)
    print('Reading notes:')
    print(read_notes())
