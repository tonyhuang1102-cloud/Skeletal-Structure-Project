"""Text content for the site: chemistry fun facts and flashcard decks."""

FACTS = [{'text': 'Italian researchers have found a new use for DNA: as a flame retardant. Coating cotton '
          'cloth with DNA extracted from herring sperm, the scientists found that the genetic '
          'material reduced the fabric’s flammability.',
  'source': 'https://doi.org/10.1039/c3ta00107e'},
 {'text': 'The tear-producing—or lachrymatory—effect of onions is a type of chemical warfare used '
          'by the plants to ward off would-be predators and knife-wielding chefs alike. Onion '
          'cells contain pockets of fluid filled with an enzyme called allinase. When an onion is '
          "sliced, these sacs rupture, releasing the allinase which then reacts with the onion's "
          'amino acids to create sulfenic acid. That sulfenic acid then enters into another '
          'reaction, helped along by an enzyme known as lachrymatory factor synthase (LFS), which '
          'creates a volatile compound known as lachrymatory factor (LF) that wafts into the air '
          'and reacts with the nerves of your cornea, causing  uncontrollable tears.',
  'source': 'https://www.smithsonianmag.com/smart-news/researchers-finally-figure-out-onion-enzyme-makes-you-cry-180964325/'},
 {'text': 'On August 18, 1868 French astronomer Pierre Jules César Janssen was in Guntur, India, '
          'observing an eclipse. Using a spectroscope, he detected a bright yellow spectral line '
          'near, but distinct from sodium lines. Two days later, English astronomer Joseph Norman '
          'Lockyer independently observed the same line in the Sun’s chromosphere. He concluded it '
          'indicated the presence of an unknown element. Lockyer named the element Helium after '
          'the Greek god of the Sun.',
  'source': 'https://www.smithsonianmag.com/history/how-scientists-discovered-helium-first-alien-element-1868-180970057/'}]

DECKS = {'Functional Groups': {'meth-': '1 carbon',
                       'eth-': '2 carbon chain',
                       'prop-': '3 carbon chain',
                       'but-': '4 carbon chain',
                       'pent-': '5 carbon chain',
                       'hex-': '6 carbon chain',
                       'hept-': '7 carbon chain',
                       'oct-': '8 carbon chain',
                       'non-': '9 carbon chain',
                       'dec-': '10 carbon chain',
                       '-ol': 'Alcohol',
                       '-al': 'Aldehyde',
                       '-one': 'Ketone',
                       'chloro-': 'Chlorine substituent',
                       'fluoro-': 'Fluorine substituent',
                       'bromo-': 'Bromine substituent',
                       'iodo-': 'Iodine substituent',
                       '-oic acid': 'Carboxylic acid',
                       '-ene / -en': 'Alkene (double bond)',
                       '-ane / -an': 'Alkane (single bonds)',
                       '-yne / -yn': 'Alkyne (triple bond)'},
 'Stereochemistry': {'Stereochemistry': 'a branch of chemistry that involves the study of the '
                                        'different spatial arrangements of atoms in molecules',
                     'Constitutional Isomers': 'Molecules with the same molecular formula but '
                                               'different connectivity',
                     'Stereoisomers': 'Molecules with the same molecular formula and connectivity, '
                                      'but different arrangement of atoms in space',
                     'Enantiomers': 'Stereoisomers that are non-superimposable mirror images '
                                    '[chiral]',
                     'Diastereomers': 'Stereoisomers but are not mirror images',
                     'Chiral Center': 'A tetrahedral [sp3] carbon atom that is bonded to 4 unique '
                                      'substances',
                     'Meso Compound': 'A molecule that contains 2 or more chiral centers but is '
                                      'not chiral as it is superimposable on its mirror image '
                                      '[achiral]',
                     'Chiral': 'adjective denoting that an object is non-superimposable on its '
                               'mirror image',
                     'Achiral': 'adjective denoting that an object is superimposable on its mirror '
                                'image [ie has a plane of symmetry]',
                     'Superimposable': 'Identical'},
 'Acids and Bases': {'Bronsted-Lowry Acid': 'A compound that donates H! and becomes its conjugate '
                                            'base',
                     'Brownsted-Lowry Base': 'A compound that can accept H! and becomes its '
                                             'conjugate acid',
                     'Conjugate Base': 'The species formed when an acid donates H!',
                     'Conjugate Acid': 'The species formed when a base accepts H!',
                     'Charge effect on Acidity and Bacisity': 'A positive charge generally makes a '
                                                              'species more acidic and less basic; '
                                                              'a negative charge generally makes a '
                                                              'species more basic and less acidic',
                     'Electronegativity effect on Acidity and Bacisity': 'A more electronegative '
                                                                         'atom bonded to H '
                                                                         'generally makes that H '
                                                                         'more acidic; a less '
                                                                         'electronegative atom '
                                                                         'bearing an available '
                                                                         'lone pair generally '
                                                                         'makes a stronger base',
                     'Hybridization effect on Acidity and Bacisity': 'For atoms bearing a negative '
                                                                     'charge, greater s-character '
                                                                     'stabilizes the charge and '
                                                                     'generally increases acidity: '
                                                                     'sp > sp² > sp³. Greater '
                                                                     's-character generally '
                                                                     'decreases basicity',
                     'Atom Size effect on Acidity and Bacisity': 'When comparing atoms in the same '
                                                                 'group, a larger atom bonded to H '
                                                                 'generally makes the compound '
                                                                 'more acidic because it can '
                                                                 'better stabilize negative '
                                                                 'charge; a smaller atom generally '
                                                                 'makes a stronger base',
                     'Resonance effect on Acidity and Bacisity': 'Acidity increases when the '
                                                                 'conjugate base can delocalize '
                                                                 'its negative charge. Basicity '
                                                                 'decreases when protonation would '
                                                                 'reduce or disrupt resonance '
                                                                 'stabilization',
                     'Aromaticity effect on Acidity and Bacisity': 'Acidity can increase when '
                                                                   'deprotonation forms an '
                                                                   'aromatic conjugate base. '
                                                                   'Basicity can decrease when '
                                                                   'protonation disrupts '
                                                                   'aromaticity',
                     'Inductive Effect': 'The polarization of electron density in a covalent bond '
                                         'caused by the electronegativity of a nearby atom; '
                                         'adjacent opposite charges are generally stabilizing',
                     'Electron-Withdrawing Groups': 'Groups that draw electron density through '
                                                    'resonance or inductive effects; they usually '
                                                    'increase acidity and decrease basicity. Look '
                                                    'for electronegative atoms such as F, O, N, or '
                                                    'Cl',
                     'Electron-Donating Groups': 'Groups that donate electron density through '
                                                 'resonance or inductive effects; they usually '
                                                 'decrease acidity and increase basicity. Examples '
                                                 'include O or N atoms with lone pairs that can '
                                                 'participate in resonance',
                     'Acid–Base Extraction': 'A method for separating organic compounds by using '
                                             'their pKa values and adding an acid or base to '
                                             'change the solubility of one compound. The aqueous '
                                             'and organic layers are then separated to isolate the '
                                             'compounds',
                     'Lewis Acid': 'A species that accepts electron pairs',
                     'Lewis Base': 'A species that donates electron pairs',
                     'Nucleophile': 'A species that donates electrons to form bonds',
                     'Electrophile': 'A species that accepts electrons to break bonds',
                     'Keq': 'The equilibrium constant for an acid–base reaction; Keq = 10^(pKa of '
                            'the conjugate acid − pKa of the acid). A Keq greater than 10³ '
                            'strongly favors products'}}
