# Cartyx music

Each composition has its own folder. [Still Waiting](still-waiting/) contains the title music, Logic sessions, MIDI arrangements and listening copies. [Meetings](meetings/) is the music for entering the church in Boston. [Les Jours que nous n'aurons pas](les-jours-que-nous-naurons-pas/) is a looping scene. [L'Été Indien, Presto](lete-indien-presto/) is the battle music for the first area. [Cigarro de Dinero](cigarro-de-dinero/) (working title) is a looping Latin jazz scene. [Nouveaux Départs](nouveaux-departs/) is the waltz for arriving in Boston and walking its streets.

Before writing a new part, read [Writing MIDI for Logic](docs/writing-midi-for-logic.md). Logic's bass instruments sound an octave below the key played, and other traps there caused real problems.

Install Git LFS before cloning. If you already cloned without LFS, run the following from this repository.

```sh
git lfs install --local
git lfs pull
```

Open the Logic package in the song folder. Save and close it before committing. Git LFS stores audio, MIDI and the contents of Logic packages. Git tracks scripts and documentation directly. Project backups, autosaves and generated listening pages stay local.
