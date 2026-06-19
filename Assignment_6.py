all_students = {"Alice", "Brian", "Charles", "Diana", "Emeka", "Faith", "Grace", "Henry", "Irene", "John"}


submitted_homework = {"Alice", "Brian", "Emeka", "Grace", "John"}

did_not_submit = all_students - submitted_homework


print("Students who submitted homework:")
print(submitted_homework)

print("\nStudents who did NOT submit:")
print(did_not_submit)


print("\n--- Summary ---")
print("Total students:", len(all_students))
print("Submitted:", len(submitted_homework))
print("Did not submit:", len(did_not_submit))    