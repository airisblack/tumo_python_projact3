import time 

def countdown_timer():
	user_input = input("Enter the time the countdow (h:m:s): ")

	try: 
		h, m, s = map(int, user_input.split(':'))
		total_second = h * 3600 + m * 60 + s

		print("The countdown started")

		while total_second >= 0:
			mins, secs = divmod(total_second, 60)
			hours, mins = divmod(mins, 60)
			
			timer_display = f"{hours:02d}:{mins:02d}:{secs:02d}"
			print(timer_display)

			time.sleep(1)
			
			total_second -= 1 
		print("\n Time's up")

                        

	except ValueError:
		print("Error! Please enter time format hpur: minutes:seconds (example, 0:55:32)")

if __name__ == "__main__":

	countdown_timer() 
