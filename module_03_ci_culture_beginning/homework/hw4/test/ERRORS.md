## ERRORS

### test_get_person_age

#### Error1
  File "/home/davdd/PycharmProjects/python_advanced_3/module_03_ci_culture_beginning/homework/hw4/person.py", line 9, in get_age 
    <br>now: datetime.datetime = datetime.datetime.now()
  <br>.........................................^^^^^^^^
<br>NameError: name 'datetime' is not defined. Did you forget to import 'datetime'

***Corrections***

`import datetime`

#### Error 2
  File "/home/davdd/PycharmProjects/python_advanced_3/module_03_ci_culture_beginning/homework/hw4/test/test_person_class_methods.py", line 15, in test_get_person_age
    <br>self.assertEqual(expected, result)<br>
AssertionError: 2 != -2

***Corrections***

`return now.year - self.yob`

### test_person_is_homeless
#### Error 1
  File "/home/davdd/PycharmProjects/python_advanced_3/module_03_ci_culture_beginning/homework/hw4/person.py", line 28, in is_homeless
    <br>return address is None<br>
  ...........^^^^^^^<br>
NameError: name 'address' is not defined. Did you mean: 'self.address'?

***Corrections***

`return len(self.address) == 0`

### test_set_person_address
#### Error 1
  File "/home/davdd/PycharmProjects/python_advanced_3/module_03_ci_culture_beginning/homework/hw4/test/test_person_class_methods.py", line 32, in test_set_person_address
    <br>self.assertEqual(new_address, result)<br>
AssertionError: 'luxury_box' != ''<br>
\- luxury_box

***Corrections***

`"==" change "="`

### test_set_person_name
#### Error 1
  File "/home/davdd/PycharmProjects/python_advanced_3/module_03_ci_culture_beginning/homework/hw4/test/test_person_class_methods.py", line 26, in test_set_person_name
    <br>self.assertEqual(new_name, result)<br>
AssertionError: 'Patrick' != 'Bob'<br>
\- Patrick<br>
\+ Bob

***Corrections***

`"self.name" change "name"`

