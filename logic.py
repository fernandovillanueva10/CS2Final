from PyQt6.QtWidgets import *
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        Initializes the voting GUI window.
        Sets up the UI and connects the submit button to the vote handling method.
        :return: None
        """
        super().__init__()
        self.setupUi(self)

        self.submit_button.clicked.connect(self.submit_vote)

    #Gets the user to enter their ID #
    def submit_vote(self) -> None:
        """
        Method to handle vote submissions.
        Validates user input, checks for duplicate votes,
        and appends valid vote data to a CSV file. Lastly,
        it displays appropriate status messages based on user interaction.
        :return: None
        """
        user_id = self.input_id.text().strip()

        #Makes sure the user enters an ID number.
        if user_id == '':
            self.status_label.setText("Error: please fill out all values.")
            self.status_label.setStyleSheet("color: red;")
            return

        #ID has to be a number and eight digits long.
        if not user_id.isdigit() or len(user_id) != 8:
            self.status_label.setText("Please enter an 8 digit ID number")
            self.status_label.setStyleSheet("color: red;")
            return

        #checked to see if john or jane is selected.
        selected_button = self.group_candidate.checkedButton()

        if selected_button is None:
            self.status_label.setText("Error: please select a candidate.")
            self.status_label.setStyleSheet("color: red;")
            return

        #Gets the text of the selected button
        candidate = selected_button.text()

        #Read what's in the existing file
        with open('data.csv', 'r') as file:
            lines = file.readlines()[1:] #skip the header of the file I created
            for line in lines:
                existing_id = line.strip().split(',')[0] #removes newline, splits ID # & Candidate, The zero checks/grabs the ID from one line/row.
                if user_id == existing_id:
                    self.status_label.setText("Error: You have already voted.")
                    self.status_label.setStyleSheet("color: red;")
                    return

        #Append the data entered to the file
        try:
            with open('data.csv', 'a') as file:
                file.write(f"\n{user_id},{candidate}") #forward slash before user_id for it can be on a newline.
        except Exception as error:
            self.status_label.setText(f"Failed to save vote: {str(error)}")


        #Code provided by our professor (pdf radio button file).
        if self.group_candidate.checkedButton() is not None:
            self.group_candidate.setExclusive(False)
            self.group_candidate.checkedButton().setChecked(False)
            self.group_candidate.setExclusive(True)

        #Clear/Clean up the ID # entered by the user.
        self.input_id.clear()

        #If the user enters a valid ID # and no errors occur user receives a success message.
        self.status_label.setText("Vote submitted successfully!")
        self.status_label.setStyleSheet("color: green;")