#Implementation of Monkey and Banana problem using production system
monkey_at="A"
box_at="B"
banana_at="C"
monkey_on_box=False
has_banana=False
step=1 #step counter
print(f"Initial state: Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}\n")
while not has_banana:
    #Rule 1:Move monkey to box 
    if monkey_at !=box_at:
        monkey_at=box_at
        print(f"Step{step}: Move monkey to box. Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}")
        step+=1
        continue
    #Rule 2: Push box to banana
    if box_at != banana_at:
        box_at = banana_at
        print(f"Step{step}: Push box to banana. Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}")
        step+=1
        continue
    #Rule 3: Climb on box
    if not monkey_on_box:
        monkey_on_box = True
        print(f"Step{step}: Climb on box. Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}")
        step+=1
        continue
    #Rule 4: Take banana
    if monkey_on_box and box_at == banana_at:
        has_banana = True
        print(f"Step{step}: Take banana. Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}")
        step+=1
        continue
print(f"\nFinal state: Monkey at {monkey_at}, Box at {box_at}, Banana at {banana_at}, Monkey on box: {monkey_on_box}, Has banana: {has_banana}")
print(f"Total steps taken: {step-1}")
