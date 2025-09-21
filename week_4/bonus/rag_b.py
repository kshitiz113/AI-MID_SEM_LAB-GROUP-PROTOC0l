from midiutil import MIDIFile
import random
import math


SARGAM = ['Sa', 'Re', 'Ga', 'Ma', 'Pa', 'Dha', 'Ni', 'Sa']

NOTE_TO_MIDI = {
    'Sa': 60,  # C4
    'Re': 62,  # D4
    'Ga': 64,  # E4
    'Ma': 65,  # F4
    'Pa': 67,  # G4
    'Dha': 69, # A4
    'Ni': 71,  # B4
}

TARGET_PHRASE = ['Sa', 'Re', 'Ga', 'Ma', 'Pa', 'Dha', 'Ni', 'Sa']


def generate_random_permutation(phrase):
    return random.sample(phrase, len(phrase))


def advanced_mutation(phrase):
    new_phrase = phrase[:]
    idx = random.randint(0, len(phrase) - 2)
    new_phrase[idx], new_phrase[idx + 1] = new_phrase[idx + 1], new_phrase[idx]
    return new_phrase


def evaluate_phrase(phrase):
    score = 0
    for i in range(len(phrase)):
        if phrase[i] == TARGET_PHRASE[i]:
            score += 2  
        elif phrase[i] in TARGET_PHRASE:
            score += 1
    return score


def acceptance_probability(delta_score, temperature):
    if delta_score > 0:
        return 1.0
    else:
        return math.exp(delta_score / temperature)


def advanced_simulated_annealing(initial_phrase, max_iterations, initial_temp, cooling_rate, min_temp):
    current_phrase = initial_phrase
    current_score = evaluate_phrase(current_phrase)
    
    for i in range(max_iterations):
        temperature = max(initial_temp * (cooling_rate ** i), min_temp)
        new_phrase = advanced_mutation(current_phrase)
        new_score = evaluate_phrase(new_phrase)
        delta_score = new_score - current_score
        
        if acceptance_probability(delta_score, temperature) > random.random():
            current_phrase = new_phrase
            current_score = new_score
        
        # Early exit if perfect match
        if current_score == 2 * len(TARGET_PHRASE):
            break
    
    return current_phrase, current_score


def create_midi_file(phrase, file_name="raag_bhairav_20sec.mid"):
    midi = MIDIFile(1)
    track = 0
    time = 0
    midi.addTrackName(track, time, "Raag Bhairav Melody")
    midi.addTempo(track, time, 90)  # slower tempo for classical feel

    duration = 0.5  # half-beat per note (adjustable for 20s total)
    volume = 100

   
    repeats = int(20 / (duration * len(phrase)))

    for r in range(repeats):
        for i, note in enumerate(phrase):
            midi_note = NOTE_TO_MIDI.get(note, 60)
            midi.addNote(track, 0, midi_note, time + i * duration + r * len(phrase) * duration, duration, volume)

    with open(file_name, "wb") as output_file:
        midi.writeFile(output_file)

    print(f"MIDI file saved as {file_name}")


initial_phrase = generate_random_permutation(SARGAM)
final_phrase, final_score = advanced_simulated_annealing(initial_phrase, max_iterations=5000,
                                                         initial_temp=100000, cooling_rate=0.99,
                                                         min_temp=0.001)

print("Final Phrase:", final_phrase)
print("Final Score:", final_score)
create_midi_file(final_phrase)
