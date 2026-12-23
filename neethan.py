# Evan Di Unna Pethan • 2:14 - 2:40
# Love in Code — Poetic Python Lyrics


class Feeling:
  """Represents an emotion or person in the song."""

  def __init__(self, label):
    self.label = label

  def playlist(self, line):
    print(f"[itunes]   {line}")

  def love(self, line):
    print(f"[songs]    {line}")

  def play(self, line):
    print(f"[speaker]  {line}")

  def call(self, line):
    print(f"[{self.label:<8}] {line}")

  def treasure(self, line):
    print(f"[soul]     {line}")

  def whisper(self, line):
    print(f"[prayer]   {line}")

  def hold(self, line):
    print(f"[breath]   {line}")

  def everything(self, line):
    print(f"[me]       {line}")

  def repeat(self, line):
    print(f"[heart]    {line}")

  def beats(self):
    return True


itunes = Feeling("itunes")
songs = Feeling("songs")
speaker = Feeling("speaker")
father = Feeling("father")
mother = Feeling("mother")
soul = Feeling("soul")
prayer = Feeling("prayer")
breath = Feeling("breath")


def evan_di_unna_pethan(you, me):
  heart = me.heart
  life = None

  # My whole vibe is you
  itunes.playlist("En itune playlist-um neethan")
  songs.love("Adhil love songs-um neethan")
  speaker.play("Adhil play agura speaker neethan")

  # My home, my peace, my strength
  father.call("En appavum neethan")
  mother.call("En ammavum neethan")
  soul.treasure("En sothu sugam ellamae neethan")

  # My faith, my breath, my everything
  if life is None:
    prayer.whisper("En kadavulum neethan")
    breath.hold("En uyirum neethan")

  while heart.beats():
    me.everything("Enaku ellamae neethan")
    heart.repeat("Neethan neethan neethan...")
    break

  return "Forever Neethan ❤️"


if __name__ == "__main__":
  class Me(Feeling):
    def __init__(self):
      super().__init__("me")
      self.heart = Feeling("heart")

  result = evan_di_unna_pethan(you="You", me=Me())
  print(f"\n> Output: {result}")
