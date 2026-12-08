"""Original, season-independent robotics experiment cards. No robot connection."""
import argparse
import json

CARDS = {
    'straight-drive': dict(title='Straight-Line Detective', variable='Drive speed setting',
        question='Does a different speed setting change how consistently the robot stops at a target?',
        fixed=['Same robot, wheels and attachment', 'Same surface, start pose and target distance', 'Same program except the speed setting'],
        measure='Signed stopping error in cm: short of the target is negative, beyond it is positive. Also record absolute error; do not let opposite errors cancel.',
        setup='Mark a short route on a clear, level practice surface. Pick two coach-approved speed settings A and B.'),
    'turn-repeatability': dict(title='Turn Detective', variable='Turn speed setting',
        question='Which of two turn speeds gives more repeatable final headings?',
        fixed=['Same robot and wheel arrangement', 'Same marked start heading and surface', 'Same requested turn angle and program except speed'],
        measure='Final heading error in degrees from the marked target. Use the same measurement method for every run and note its uncertainty.',
        setup='Mark a start and target heading on a clear practice surface. Pick two coach-approved turn speeds A and B.'),
    'attachment-guide': dict(title='Attachment Guide Lab', variable='Presence of a passive alignment guide',
        question='Does adding one guide improve repeatable contact with a practice target?',
        fixed=['Same robot, program and target', 'Same start position and attachment apart from the guide', 'Same success rule agreed before testing'],
        measure='Record success or miss using your prewritten rule, plus what you observed at contact. Report counts out of attempts for each version.',
        setup='Use a lightweight practice target. A is the baseline; B adds one passive guide. Do not change the program at the same time.'),
}


def experiment(key, pairs=3):
    if key not in CARDS:
        raise ValueError('Unknown challenge')
    if isinstance(pairs,bool) or not isinstance(pairs,int) or not 2 <= pairs <= 10:
        raise ValueError('pairs must be an integer from 2 to 10')
    card = CARDS[key]
    # Alternate the first condition in each pair to reduce a fixed order effect.
    order = [condition for pair in range(pairs) for condition in ('AB' if pair % 2 == 0 else 'BA')]
    return {**card, 'fixed':list(card['fixed']), 'id':key,
            'trials':[{'trial':i+1,'condition':condition} for i,condition in enumerate(order)],
            'care':'A coach checks the practice area and settings. Keep hands, hair and loose items clear of moving parts; stop the robot before adjustments.',
            'reflect':'Compare both typical error/success and variation. Note battery or surface changes and all misses. A small practice sample is not proof of a general result.'}


def render(result):
    lines = ['ROBOREPLAY EXPERIMENT | '+result['title'], '', result['question'],
             'CHANGE ONLY: '+result['variable'], 'KEEP FIXED:']
    lines.extend('- '+item for item in result['fixed'])
    lines += ['', result['setup'], 'A setting/version: __________________', 'B setting/version: __________________',
              'Prediction and reason: ____________________________________', '', 'MEASURE: '+result['measure'], '',
              'Trial | Condition | Measurement / success | Observation']
    lines.extend(f"{trial['trial']:>5} | {trial['condition']:^9} | _____________________ | __________________" for trial in result['trials'])
    lines += ['', 'Reset the starting pose before each trial. Record interruptions; do not silently discard unsuccessful runs.',
              'Trial order alternates AB then BA by pair; it reduces a fixed order effect but does not eliminate drift or other confounders.',
              '', result['reflect'], 'Next single change: ____________________________________', '', result['care'], '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('challenge',choices=sorted(CARDS))
    parser.add_argument('--pairs',type=int,default=3)
    parser.add_argument('--json',action='store_true')
    args = parser.parse_args()
    try: result = experiment(args.challenge,args.pairs)
    except ValueError as exc: parser.error(str(exc))
    print(json.dumps(result,indent=2) if args.json else render(result))

if __name__=='__main__': main()
