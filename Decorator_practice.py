
def new_func(old_func):
    def wrap():
        print("before the execution of deco")
        old_func()
        print("after the execution of deco")
    return wrap()
@new_func
def old_func():
    print("We are in original func")
