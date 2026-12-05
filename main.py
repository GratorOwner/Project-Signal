# This file is the starting point.
# It can take a single command line argument for the question or if none is provided, it can take a user supplied question.
def main():
  print('Welcome to Project Signal.')
  print('Built by Philip Ikani.')
  print('This is an AI powered Python application that takes a question '
        'and uses ai to provide a probability score for that question. \n'
        'It is powered by OpenAI models. \n'
        'Type a question and the research will begin.')
  while True:
    research_question = input('Question: ').strip()

    if not research_question:
      print('Please enter a research question.')
      continue

    break


  print(f"Your question was: \"{research_question}\"")
  print('Project Signal is beginning the research. \n'
        'Research status updates will appear below. \n'
        '***STATUS UPDATES BEGIN HERE*** \n')


if __name__ == "__main__":
  main()
