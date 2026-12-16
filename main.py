import turtle
import pandas

screen = turtle.Screen()
#screen.setup(width=800, height=600)
image= "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data=pandas.read_csv("50_states.csv")
all_states=data.state.to_list()
guess_state=[]



while len(guess_state)<50:
        answer_text = screen.textinput(title=f"{len(guess_state)}/50",
                                       prompt="What is another states name?").title()
        if answer_text in all_states:
                guess_state.append(answer_text)
                t=turtle.Turtle()
                t.hideturtle()
                t.penup()
                state_data=data[data.state==answer_text]
                t.goto(state_data.x.item(),state_data.y.item())
                t.write(answer_text)
        if answer_text=="Exit":
                missing=[]
                for state in all_states:
                        if state not in guess_state:
                                missing.append(state)
                missing_data=pandas.DataFrame(missing)
                missing_data.to_csv("missing_data.csv")
                print(missing)
                break


