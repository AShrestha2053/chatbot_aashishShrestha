"""
Terminal chat client.

Run with: python manage.py chat
Type "quit", "exit", or "bye" to end the conversation.
"""

from django.conf import settings
from django.core.management.base import BaseCommand

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Anything the user types that should end the chat.
EXIT_COMMANDS = {'quit', 'exit', 'bye', 'goodbye'}


class Command(BaseCommand):
    help = 'Start an interactive terminal chat session with the bot.'

    def add_arguments(self, parser):
        # Lets us force retraining later without wiping the database by hand.
        parser.add_argument(
            '--retrain',
            action='store_true',
            help='Retrain the bot even if it already has data.',
        )

    def handle(self, *args, **options):
        chatbot = ChatBot(**settings.CHATTERBOT)

        # Only train on the first run, when the database is still empty.
        if options['retrain'] or not chatbot.storage.count():
            self.stdout.write('Training the bot, please wait...')
            trainer = ChatterBotCorpusTrainer(chatbot)
            trainer.train(
                'chatterbot.corpus.english.greetings',
                'chatterbot.corpus.english.conversations',
            )
            self.stdout.write(self.style.SUCCESS('Training complete!'))

        self.stdout.write("Chat with the bot below. Type 'quit' to exit.\n")

        while True:
            try:
                user_input = input('user: ')
            except (KeyboardInterrupt, EOFError):
                self.stdout.write('\nbot: Goodbye!')
                break

            if user_input.strip().lower() in EXIT_COMMANDS:
                self.stdout.write('bot: Goodbye!')
                break

            if not user_input.strip():
                continue

            response = chatbot.get_response(user_input)
            self.stdout.write(f'bot: {response}')
