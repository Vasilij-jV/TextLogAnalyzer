lines = ["2025-10-10 INFO auth user=vasil action=login", "2025-10-10 ERROR db code=500",
         "2025-10-11 INFO auth user=vasil action=logout"]


def data_structuring(one_line):
    structured_data = {}

    one_list = one_line.split(' ')
    if len(one_list) < 3:
        return

    structured_data['date'] = one_list[0]
    structured_data['level'] = one_list[1]
    structured_data['module'] = one_list[2]

    return structured_data


def level_aggregator(lines):
    number_of_messages_by_level = {}
    for one_line in lines:
        structured_data = data_structuring(one_line)

        if structured_data['level'] not in number_of_messages_by_level:
            number_of_messages_by_level[structured_data['level']] = 1
        else:
            number_of_messages_by_level[structured_data['level']] += 1

    return number_of_messages_by_level


ds = data_structuring(lines[0])
assert ds['level'].isupper()
assert ds['module'].islower()
print(ds)

la = level_aggregator(lines)
assert la['INFO'] == 2
assert la['ERROR'] == 1
assert len(la) == 2
print(la)
