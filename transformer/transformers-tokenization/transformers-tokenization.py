class SimpleTokenizer:
    def __init__(self):
        self.word_to_id = {}
        self.id_to_word = {}
        self.vocab_size = 0
        self.pad_token = "<PAD>"
        self.unk_token = "<UNK>"
        self.bos_token = "<BOS>"
        self.eos_token = "<EOS>"

    def build_vocab(self, texts: list[str]) -> None:
        """
        Builds the vocabulary in place.
        """ 
        words = [text.lower().split() for text in texts]
        words = sorted(set(sum(words, [])))
        self.word_to_id = {self.pad_token: 0, self.unk_token: 1, self.bos_token: 2, self.eos_token:3}
        
        for key, id in zip(words, range(4, len(words) + 4)):
            self.word_to_id[key] = id

        self.id_to_word = {v: k for k, v in self.word_to_id.items()}
        self.vocab_size = len(self.word_to_id)

    def encode(self, text: str) -> list[int]:
        """
        Returns token IDs for the input text.
        """
        word = text.lower().split()
        #return [self.word_to_id[w] if w in self.word_to_id.keys() else self.word_to_id[self.unk_token] for w in word]
        return [self.word_to_id.get(w, self.word_to_id[self.unk_token]) for w in word]

    def decode(self, ids: list[int]) -> str:
        """
        Returns the decoded, space-separated text.
        """
        output = [self.id_to_word[i] if i in self.id_to_word.keys() else self.unk_token for i in ids]

        return " ".join(self.id_to_word[i] if i in self.id_to_word.keys() else self.unk_token for i in ids)

        # sentence = ""
        # for i in output:
        #     sentence += " " + i

        # return sentence.strip()