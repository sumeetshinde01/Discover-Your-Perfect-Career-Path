"""
CareerPath Pro - SQLite Database Setup
Run this once to create tables and seed data.
"""
import sqlite3
import os
import json

DB_PATH = os.path.join(os.path.dirname(__file__), 'careerpath.db')


def setup():
    print(f"[DB] Setting up SQLite database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys=ON")
    c = conn.cursor()

    # ── USERS ───────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        stream TEXT CHECK(stream IN ('Science','Commerce','Arts')) DEFAULT NULL,
        year TEXT CHECK(year IN ('11th','12th','Graduate')) DEFAULT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    # ── APTITUDE QUESTIONS ──────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS aptitude_questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        stream TEXT NOT NULL,
        year TEXT NOT NULL,
        question TEXT NOT NULL,
        option_a TEXT NOT NULL,
        option_b TEXT NOT NULL,
        option_c TEXT NOT NULL,
        option_d TEXT NOT NULL,
        correct_option TEXT NOT NULL,
        category TEXT NOT NULL,
        difficulty TEXT DEFAULT 'Medium'
    )''')

    # ── TEST RESULTS ─────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS test_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        total_score INTEGER NOT NULL,
        max_score INTEGER NOT NULL,
        percentage REAL NOT NULL,
        category_scores TEXT,
        taken_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')

    # ── CAREERS ──────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        stream TEXT NOT NULL,
        description TEXT,
        avg_salary TEXT,
        growth_rate TEXT,
        required_skills TEXT,
        icon TEXT DEFAULT 'briefcase'
    )''')

    # ── SKILLS ───────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT
    )''')

    # ── USER SELECTED CAREERS ─────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS user_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        selected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
        UNIQUE(user_id, career_id)
    )''')

    # ── SKILL RESOURCES ───────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS skill_resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        resource_type TEXT NOT NULL,
        url TEXT,
        platform TEXT,
        duration TEXT,
        is_free INTEGER DEFAULT 1,
        FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
    )''')

    # ── RECOMMENDATIONS ───────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        match_score REAL NOT NULL,
        generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
    )''')

    print("[OK] Tables created.")

    # ── SEED: APTITUDE QUESTIONS ──────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM aptitude_questions").fetchone()[0]
    if existing == 0:
        questions = [
            # ── SCIENCE 11th ─────────────────────────────────────
            ('Science','11th',
             'A projectile is launched at 45° with initial speed 20 m/s. What is its horizontal range? (g = 10 m/s²)',
             '20 m','40 m','80 m','10 m','B','Physics','Medium'),
            ('Science','11th',
             'In a reversible adiabatic process, which thermodynamic quantity remains constant?',
             'Temperature','Pressure','Entropy','Internal Energy','C','Physics','Hard'),
            ('Science','11th',
             'Hybridization of carbon in ethyne (C₂H₂) is?',
             'sp³','sp²','sp','sp³d','C','Chemistry','Medium'),
            ('Science','11th',
             'Which of the following correctly describes Raoult\'s Law for an ideal solution?',
             'Partial pressure = mole fraction × vapour pressure of pure solvent',
             'Partial pressure = molality × vapour pressure of solvent',
             'Partial pressure = mole fraction × total pressure',
             'Partial pressure = molarity × vapour pressure','A','Chemistry','Hard'),
            ('Science','11th',
             'A function f(x) = x³ − 6x² + 9x − 4 has a local maximum at x = ?',
             'x = 1','x = 2','x = 3','x = 4','A','Mathematics','Hard'),
            ('Science','11th',
             'Two resistors 4Ω and 6Ω are connected in parallel. If 12V is applied, what is the total current?',
             '2 A','3 A','5 A','6 A','C','Physics','Medium'),
            ('Science','11th',
             'In Mendel\'s dihybrid cross (AaBb × AaBb), what fraction of offspring shows both dominant traits?',
             '1/4','3/4','9/16','1/16','C','Biology','Hard'),
            ('Science','11th',
             'For the reaction N₂ + 3H₂ → 2NH₃, if 2 moles of N₂ react completely, moles of NH₃ produced is?',
             '2','3','4','6','C','Chemistry','Medium'),
            ('Science','11th',
             'The sum of the infinite geometric series 1 + 1/3 + 1/9 + … is?',
             '3/2','2','3','1','A','Mathematics','Medium'),
            ('Science','11th',
             'In simple harmonic motion, when displacement is maximum, which of the following is also maximum?',
             'Velocity','Acceleration','Kinetic energy','Momentum','B','Physics','Medium'),

            # ── SCIENCE 12th ───────────────────────────────────────
            ('Science','12th',
             'In a p-n junction diode under forward bias, the barrier potential?',
             'Increases','Decreases','Remains the same','Becomes zero','B','Physics','Medium'),
            ('Science','12th',
             'What is the time complexity of Dijkstra\'s shortest path algorithm using a min-heap?',
             'O(V²)','O(E log V)','O(V log E)','O(E + V)','B','Computer Science','Hard'),
            ('Science','12th',
             'The van\'t Hoff factor (i) for Na₂SO₄ in dilute solution is?',
             '1','2','3','4','C','Chemistry','Hard'),
            ('Science','12th',
             'IUPAC name of CH₃−CH(OH)−COOH is?',
             '2-hydroxypropanoic acid','3-hydroxypropanoic acid','Propan-2-ol-1-acid','Lactic dicarboxylic acid','A','Chemistry','Medium'),
            ('Science','12th',
             'If ∫₀¹ x² dx is evaluated, what is the result?',
             '1/4','1/3','1/2','1','B','Mathematics','Medium'),
            ('Science','12th',
             'In a transformer, the primary has 500 turns and secondary has 100 turns. If primary voltage is 220V, secondary voltage is?',
             '44 V','110 V','440 V','1100 V','A','Physics','Medium'),
            ('Science','12th',
             'The Hardy-Weinberg equilibrium is violated when?',
             'Population is large','Mating is random','Natural selection is present','No mutation occurs','C','Biology','Hard'),
            ('Science','12th',
             'Which data structure is most efficient for implementing a priority queue?',
             'Array','Linked List','Binary Search Tree','Heap','D','Computer Science','Medium'),
            ('Science','12th',
             'In the reaction: Fe³⁺ + e⁻ → Fe²⁺, Fe³⁺ undergoes?',
             'Oxidation','Reduction','Hydrolysis','Complexation','B','Chemistry','Medium'),
            ('Science','12th',
             'A 2 kg object moves with velocity 3 m/s. A force acts for 2s and velocity becomes 9 m/s. Work done by force is?',
             '36 J','72 J','48 J','90 J','B','Physics','Hard'),

            # ── COMMERCE 11th ──────────────────────────────────────
            ('Commerce','11th',
             'A company\'s revenue is ₹10 lakh and total cost is ₹7 lakh, including fixed costs of ₹3 lakh. What is the contribution?',
             '₹3 lakh','₹4 lakh','₹6 lakh','₹7 lakh','C','Accountancy','Hard'),
            ('Commerce','11th',
             'Under the FIFO method, which stock is assumed to be sold first?',
             'Last purchased','First purchased','Most expensive','Least expensive','B','Accountancy','Medium'),
            ('Commerce','11th',
             'Which elasticity measures responsiveness of quantity demanded to a change in consumer income?',
             'Price elasticity','Cross elasticity','Income elasticity','Advertising elasticity','C','Economics','Medium'),
            ('Commerce','11th',
             'The concept of "opportunity cost" in economics refers to?',
             'Cost of production','The next best alternative foregone','Sunk cost','Variable cost','B','Economics','Medium'),
            ('Commerce','11th',
             'In a partnership firm, interest on drawings is charged to?',
             'Profit & Loss Account','Partners\' Capital Account','Partners\' Current Account','Drawing Account','C','Accountancy','Hard'),
            ('Commerce','11th',
             'Which of the following is a feature of a sole proprietorship?',
             'Separate legal entity','Unlimited liability','Perpetual succession','Shared profits','B','Business Studies','Easy'),
            ('Commerce','11th',
             'If the price elasticity of supply is 0.5 and price rises by 10%, quantity supplied changes by?',
             '20%','10%','5%','2%','C','Economics','Medium'),
            ('Commerce','11th',
             'Which journal entry is passed when a debtor becomes insolvent and pays 60 paise per rupee?',
             'Debit Bad Debts, Credit Debtor & Debit Bank, Credit Debtor',
             'Debit Bank, Debit Bad Debts, Credit Debtor',
             'Debit Debtor, Credit Bad Debts',
             'Debit Bad Debts, Credit Bank','B','Accountancy','Hard'),
            ('Commerce','11th',
             'What is the primary goal of cost accounting?',
             'Prepare tax returns','Determine the cost of producing goods or services','Detect fraud','Record external transactions','B','Accountancy','Medium'),
            ('Commerce','11th',
             'The multiplier effect in Keynesian economics suggests?',
             'Investment decreases output by a multiple','A change in investment leads to a magnified change in income','Government spending reduces private investment','Savings always equal investment','B','Economics','Hard'),

            # ── ARTS 11th ────────────────────────────────────────
            ('Arts','11th',
             'Which sociological concept describes the feeling of being disconnected from one\'s work under capitalism?',
             'Anomie','Alienation','False Consciousness','Social Mobility','B','Sociology','Medium'),
            ('Arts','11th',
             'Plato\'s "Allegory of the Cave" is primarily a metaphor for?',
             'Democracy\'s flaws','The nature of reality and enlightenment','The importance of education','Political tyranny','B','Political Science','Hard'),
            ('Arts','11th',
             'Which literary device does "the sun smiled down on us" exemplify?',
             'Simile','Hyperbole','Personification','Irony','C','Literature','Easy'),
            ('Arts','11th',
             'The Marshall Plan (1948) was primarily designed to?',
             'Contain Soviet military expansion','Rebuild war-torn European economies','Establish Israel','Create NATO','B','History','Medium'),
            ('Arts','11th',
             'In a 2×2 prisoner\'s dilemma game, the dominant strategy leads to a?',
             'Pareto optimal outcome','Nash equilibrium with mutual defection','Cooperative outcome','Stackelberg equilibrium','B','Sociology/Economics','Hard'),
            ('Arts','11th',
             'Which geographical concept explains why certain locations become centres of global trade?',
             'Site','Hinterland','Situation','Enclave','C','Geography','Medium'),
            ('Arts','11th',
             'Émile Durkheim\'s concept of "collective conscience" refers to?',
             'Individual moral compass','Mass hysteria','Shared beliefs binding a society together','Unconscious group bias','C','Sociology','Medium'),
            ('Arts','11th',
             'The literary period known as Romanticism primarily emphasised?',
             'Reason and logic','Emotion, nature and individualism','Industrial progress','Classical Greek forms','B','Literature','Medium'),
            ('Arts','11th',
             'Montesquieu\'s "Spirit of the Laws" proposed which governance theory?',
             'Divine right of kings','Separation of powers','Social contract','Federalism','B','Political Science','Hard'),
            ('Arts','11th',
             'In cognitive psychology, "schema" refers to?',
             'A type of brain disorder','A mental framework organising knowledge','A language acquisition device','A memory encoding error','B','Psychology','Medium'),

            # ── COMMERCE 12th ──────────────────────────────────────
            ('Commerce','12th',
             'A company issues 1,000 debentures of ₹100 each at 10% discount, redeemable at 5% premium. What is the total loss on redemption?',
             '₹10,000','₹5,000','₹15,000','₹1,500','C','Accountancy','Hard'),
            ('Commerce','12th',
             'Under the Capital Asset Pricing Model (CAPM), which risk is NOT rewarded by the market?',
             'Systematic risk','Market risk','Unsystematic risk','Beta risk','C','Finance','Hard'),
            ('Commerce','12th',
             'The concept of "moral hazard" in economics refers to?',
             'Unethical accounting practices','Increased risk-taking after being insured against risk','Market manipulation','Conflict of interest between shareholders','B','Economics','Hard'),
            ('Commerce','12th',
             'In the Indian context, which market regulator oversees commodity derivatives?',
             'SEBI','RBI','IRDAI','SEBI (after FMC merger)','D','Economics','Hard'),
            ('Commerce','12th',
             'A firm has current ratio of 2.5 and quick ratio of 1.5. If current liabilities = ₹2 lakh, inventory is?',
             '₹1 lakh','₹2 lakh','₹3 lakh','₹5 lakh','B','Accountancy','Hard'),
            ('Commerce','12th',
             'Which financial concept best explains why investors prefer a rupee today over a rupee tomorrow?',
             'Inflation','Risk Premium','Time Value of Money','Opportunity Cost','C','Finance','Medium'),
            ('Commerce','12th',
             'Under SEBI takeover code, an acquirer must make an open offer if acquisition crosses?',
             '15%','25%','26%','51%','C','Business Studies','Hard'),
            ('Commerce','12th',
             'A budget deficit occurs when?',
             'Exports exceed imports','Government spending exceeds tax revenue','Savings exceed investment','Current account is negative','B','Economics','Medium'),
            ('Commerce','12th',
             'In Transfer Pricing, MNCs manipulate prices to?',
             'Increase customer satisfaction','Shift profits to lower-tax jurisdictions','Reduce logistics costs','Improve CSR rating','B','Business Studies','Hard'),
            ('Commerce','12th',
             'What does the Gini Coefficient measure?',
             'Economic growth rate','Income inequality in a country','Inflation rate','Foreign reserves','B','Economics','Medium'),

            # ── COMMERCE GRADUATE ──────────────────────────────────
            ('Commerce','Graduate',
             'The Modigliani-Miller theorem (without taxes) suggests that a firm\'s value is?',
             'Maximized with 100% debt','Independent of its capital structure','Maximized with 100% equity','Dependent on dividend policy','B','Finance','Hard'),
            ('Commerce','Graduate',
             'In Black-Scholes option pricing, which variable represents implied volatility?',
             'Delta','Sigma (σ)','Theta','Rho','B','Finance','Hard'),
            ('Commerce','Graduate',
             'Adverse selection in financial markets is best described as?',
             'Agents taking excessive risks post-contract','Information asymmetry leading to bad deals before a transaction','Market manipulation by insiders','Loss of value due to poor management','B','Economics','Hard'),
            ('Commerce','Graduate',
             'A company\'s EBITDA is ₹50 crore and enterprise value is ₹400 crore. The EV/EBITDA multiple is?',
             '4x','6x','8x','10x','C','Finance','Medium'),
            ('Commerce','Graduate',
             'Which of the following best describes a "poison pill" in M&A strategy?',
             'Using debt to fund an acquisition','A defensive tactic making hostile takeover expensive','Acquiring a competitor to create monopoly','Liquidating assets before sale','B','Business Studies','Hard'),
            ('Commerce','Graduate',
             'The Efficient Market Hypothesis (strong form) implies?',
             'Only public information is reflected in prices','All public and private information is reflected in prices','Past prices predict future prices','No arbitrage is possible in short term','B','Finance','Hard'),
            ('Commerce','Graduate',
             'In macroeconomics, the IS curve shifts rightward when?',
             'Interest rates increase','Government spending increases','Money supply decreases','Taxes increase','B','Economics','Hard'),
            ('Commerce','Graduate',
             'IFRS 9 relates to?',
             'Revenue recognition','Lease accounting','Financial instruments','Business combinations','C','Accountancy','Hard'),
            ('Commerce','Graduate',
             'The Altman Z-Score is used to predict?',
             'Stock market returns','Probability of corporate bankruptcy','Economic recession','Credit default swap pricing','B','Finance','Hard'),
            ('Commerce','Graduate',
             'Value at Risk (VaR) at 95% confidence measures?',
             'Expected portfolio return','Maximum expected loss not exceeded 95% of time','Variance of returns over a period','Beta of a portfolio','B','Finance','Hard'),

            # ── ARTS 12th ─────────────────────────────────────────
            ('Arts','12th',
             'Antonio Gramsci\'s concept of "Hegemony" refers to?',
             'Military dominance','Cultural and ideological dominance of the ruling class','Economic monopoly','Democratic consensus','B','Sociology','Hard'),
            ('Arts','12th',
             'Derrida\'s method of "deconstruction" primarily aims to?',
             'Reconstruct collapsed texts','Expose hidden contradictions and assumptions in texts','Provide definitive textual meanings','Apply Marxist analysis to literature','B','Literature','Hard'),
            ('Arts','12th',
             'The "Democratic Peace Theory" in International Relations proposes that?',
             'Democracies are more prone to civil wars','Democracies rarely go to war with each other','Liberal economies always coexist peacefully','Alliances guarantee peace','B','Political Science','Hard'),
            ('Arts','12th',
             'Philip Zimbardo\'s Stanford Prison Experiment demonstrated?',
             'The genetic basis of aggression','How situational roles override individual morality','The effectiveness of prison rehabilitation','Cognitive dissonance in authority','B','Psychology','Hard'),
            ('Arts','12th',
             'The Treaty of Westphalia (1648) is considered foundational to?',
             'The League of Nations','The modern state-centric international order','European colonialism','The Congress of Vienna','B','History','Hard'),
            ('Arts','12th',
             'Which article of the Indian Constitution deals with the Right to Equality?',
             'Article 12','Article 14','Article 19','Article 21','B','Political Science','Medium'),
            ('Arts','12th',
             'In psycholinguistics, Chomsky\'s Universal Grammar argues that?',
             'Language is purely cultural','Language acquisition is entirely learned','Children are born with an innate capacity for grammar','IQ determines language ability','C','Literature','Hard'),
            ('Arts','12th',
             'Structural adjustment programs imposed by the IMF typically include?',
             'Increased government subsidies','Trade liberalisation and austerity measures','Nationalisation of industries','Currency appreciation policies','B','Economics','Hard'),
            ('Arts','12th',
             'Weber\'s concept of "Verstehen" in sociology refers to?',
             'Statistical analysis of social data','Empathetic understanding of social actors','Structural analysis of institutions','Economic determinism','B','Sociology','Hard'),
            ('Arts','12th',
             'The "New Historicism" approach in literary theory focuses on?',
             'Universal moral truths in texts','Text\'s relationship to its specific historical and cultural context','Formal analysis of literary style','Psychological unconscious of the author','B','Literature','Hard'),

            # ── ARTS GRADUATE ─────────────────────────────────────
            ('Arts','Graduate',
             'Foucault\'s concept of "Biopower" describes?',
             'Military power of nation-states','State\'s regulation and control over biological life of populations','Power derived from natural resources','Corporate control over biotechnology','B','Sociology','Hard'),
            ('Arts','Graduate',
             'Which philosopher argued that "existence precedes essence" as a core existentialist principle?',
             'Albert Camus','Friedrich Nietzsche','Jean-Paul Sartre','Simone de Beauvoir','C','Political Science','Hard'),
            ('Arts','Graduate',
             'Edward Said\'s "Orientalism" critiques?',
             'Eastern philosophy\'s limitations','Western construction of a homogenised, inferior "East"','Over-romanticisation of Eastern cultures by Eastern scholars','The rise of postcolonial literature','B','Literature','Hard'),
            ('Arts','Graduate',
             'In Robert Putnam\'s framework, "social capital" refers to?',
             'Corporate investment in society','Networks of trust and reciprocity enabling collective action','Human capital developed through education','Economic capital owned by social groups','B','Sociology','Hard'),
            ('Arts','Graduate',
             'The "Responsibility to Protect" (R2P) doctrine in international law asserts?',
             'State sovereignty is absolute','The international community may intervene to protect civilians from mass atrocities','Only the UN Security Council can authorise force','Economic sanctions precede any military action','B','Political Science','Hard'),
            ('Arts','Graduate',
             '"The Interpretation of Dreams" is a foundational text by?',
             'Carl Jung','Alfred Adler','Sigmund Freud','Jacques Lacan','C','Psychology','Medium'),
            ('Arts','Graduate',
             'Amartya Sen\'s "Capability Approach" to development focuses on?',
             'GDP growth as the primary metric','Real freedoms and capabilities people can actually achieve','Foreign direct investment levels','Reduction of trade deficits','B','Economics','Hard'),
            ('Arts','Graduate',
             'Which theorist is associated with "The Structure of Scientific Revolutions" and the concept of paradigm shifts?',
             'Karl Popper','Thomas Kuhn','Imre Lakatos','Paul Feyerabend','B','Sociology','Hard'),
            ('Arts','Graduate',
             'Homi K. Bhabha\'s concept of "Hybridity" in postcolonial theory refers to?',
             'Biological mixing of coloniser and colonised','Cultural ambivalence and in-between identity in colonial contexts','Economic interdependence of nations','Linguistic assimilation of colonised people','B','Literature','Hard'),
            ('Arts','Graduate',
             'The "Overton Window" in political science refers to?',
             'A media bias index','The range of policies politically acceptable to the mainstream public at a given time','A model of voter turnout','The span of judicial review powers','B','Political Science','Hard'),

            # ── SCIENCE GRADUATE ───────────────────────────────────
            ('Science','Graduate',
             'In distributed systems, the CAP theorem states that a system can guarantee only 2 of 3 properties. Which are they?',
             'Consistency, Availability, and Partition Tolerance',
             'Concurrency, Atomicity, and Performance',
             'Coherence, Accuracy, and Persistence',
             'Completeness, Availability, and Performance','A','Computer Science','Hard'),
            ('Science','Graduate',
             'In quantum computing, a qubit differs from a classical bit because it can?',
             'Store only 0 or 1','Exist in a superposition of 0 and 1 simultaneously','Process data 1000x faster','Operate without electricity','B','Physics','Hard'),
            ('Science','Graduate',
             'CRISPR base editors differ from standard CRISPR-Cas9 in that they?',
             'Require a DNA template for editing','Make precise single-base changes without double-strand breaks','Only work in prokaryotes','Target RNA instead of DNA','B','Biology','Hard'),
            ('Science','Graduate',
             'The fundamental theorem underpinning public-key cryptography (RSA) is based on?',
             'Difficulty of sorting large arrays','Computational difficulty of factoring large prime products','The P=NP assumption','Elliptic curve differential equations','B','Computer Science','Hard'),
            ('Science','Graduate',
             'In machine learning, the problem of a model performing well on training data but poorly on unseen data is called?',
             'Underfitting','Bias','Overfitting','Variance inflation','C','Computer Science','Medium'),
            ('Science','Graduate',
             'The Second Law of Thermodynamics implies that in an isolated system, entropy?',
             'Decreases over time','Remains constant','Always increases or stays the same','Can be reversed with work input','C','Physics','Hard'),
            ('Science','Graduate',
             'Transformer architecture in NLP uses which mechanism to weigh the importance of different tokens in a sequence?',
             'Recurrence','Convolution','Self-Attention','Max Pooling','C','Computer Science','Hard'),
            ('Science','Graduate',
             'Enzyme kinetics: At very high substrate concentrations, reaction rate approaches Vmax because?',
             'All enzyme active sites are saturated','Substrate inhibition begins','Product concentration decreases','pH becomes optimal','A','Biology','Hard'),
            ('Science','Graduate',
             'The Pauli Exclusion Principle states that?',
             'Two electrons can share the same spin','No two fermions in a system can have the same quantum state','Protons repel electrons','Energy levels are quantised','B','Physics','Hard'),
            ('Science','Graduate',
             'In graph theory, a Hamiltonian cycle is one that?',
             'Visits every edge exactly once','Visits every vertex exactly once and returns to origin','Has no repeated edges','Traverses only weighted edges','B','Mathematics','Hard'),
        ]
        c.executemany(
            '''INSERT INTO aptitude_questions
               (stream,year,question,option_a,option_b,option_c,option_d,correct_option,category,difficulty)
               VALUES (?,?,?,?,?,?,?,?,?,?)''', questions
        )
        print(f"[OK] Seeded {len(questions)} aptitude questions.")

    # ── SEED: CAREERS ─────────────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM careers").fetchone()[0]
    if existing == 0:
        careers = [
            ('Software Engineer','Science','Design, develop and maintain software systems and applications','₹8-25 LPA','Very High (25%+)','["Programming","Data Structures","Algorithms","Problem Solving","Communication"]','code'),
            ('Data Scientist','Science','Analyze complex data to help organizations make better decisions','₹10-30 LPA','High (20%+)','["Statistics","Machine Learning","Python","SQL","Data Visualization"]','chart-bar'),
            ('Medical Doctor','Science','Diagnose and treat patients, promote health and prevent disease','₹8-50 LPA','Moderate (12%)','["Biology","Chemistry","Communication","Problem Solving","Empathy"]','heart'),
            ('Mechanical Engineer','Science','Design, develop and test mechanical systems and devices','₹5-20 LPA','Moderate (10%)','["Physics","Mathematics","CAD","Problem Solving","Technical Drawing"]','cog'),
            ('Biotechnologist','Science','Apply biological principles and technology to develop new products','₹5-18 LPA','High (15%+)','["Biology","Chemistry","Research","Lab Skills","Data Analysis"]','flask'),
            ('Chartered Accountant','Commerce','Provide financial advice, audit accounts and manage taxation','₹8-40 LPA','Stable (8%)','["Accountancy","Taxation","Finance","Analytical Thinking","Attention to Detail"]','calculator'),
            ('Investment Banker','Commerce','Help companies raise capital and advise on mergers and acquisitions','₹15-60 LPA','High (15%)','["Finance","Economics","Valuation","Communication","Negotiation"]','trending-up'),
            ('Marketing Manager','Commerce','Develop and implement marketing strategies to promote products','₹6-25 LPA','High (12%)','["Marketing","Communication","Creativity","Data Analysis","Leadership"]','bullhorn'),
            ('Business Analyst','Commerce','Analyze business processes and recommend improvements','₹6-20 LPA','Very High (25%)','["Analytics","Business Acumen","SQL","Communication","Problem Solving"]','briefcase'),
            ('HR Manager','Commerce','Oversee recruitment, training and employee relations','₹5-18 LPA','Moderate (10%)','["Communication","Leadership","Psychology","Organization","Conflict Resolution"]','users'),
            ('UX/UI Designer','Arts','Design user-friendly interfaces and experiences for digital products','₹6-22 LPA','Very High (22%)','["Design Thinking","Creativity","User Research","Figma","Communication"]','palette'),
            ('Journalist','Arts','Research, write and report news stories for various media','₹3-15 LPA','Changing (5%)','["Writing","Research","Communication","Critical Thinking","Networking"]','newspaper'),
            ('Lawyer','Any','Represent clients in legal matters and provide legal advice','₹5-40 LPA','Stable (9%)','["Logical Reasoning","Communication","Research","Negotiation","Ethics"]','scale'),
            ('Psychologist','Arts','Study human behavior and help people manage psychological issues','₹4-20 LPA','High (14%)','["Empathy","Communication","Research","Ethics","Problem Solving"]','brain'),
            ('Content Creator','Any','Create engaging content for digital platforms and media','₹3-20 LPA','Very High (30%)','["Creativity","Communication","Video Editing","Social Media","Storytelling"]','video'),
        ]
        c.executemany(
            'INSERT INTO careers (name,stream,description,avg_salary,growth_rate,required_skills,icon) VALUES (?,?,?,?,?,?,?)',
            careers
        )
        print(f"[OK] Seeded {len(careers)} careers.")

    # ── SEED: SKILLS ──────────────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM skills").fetchone()[0]
    if existing == 0:
        skills = [
            ('Python Programming','Technical','Writing code in Python for data analysis, web development, and automation'),
            ('Data Structures & Algorithms','Technical','Understanding of arrays, trees, graphs, sorting, and searching'),
            ('SQL & Databases','Technical','Querying and managing relational databases'),
            ('Machine Learning','Technical','Building predictive models using ML algorithms'),
            ('Statistics & Probability','Analytical','Mathematical foundation for data analysis'),
            ('Financial Analysis','Analytical','Analyzing financial statements and metrics'),
            ('Digital Marketing','Business','SEO, social media, content, and paid advertising'),
            ('Communication Skills','Soft Skills','Written and verbal communication for professional settings'),
            ('Leadership','Soft Skills','Leading teams and managing projects effectively'),
            ('Creative Thinking','Soft Skills','Generating innovative ideas and solutions'),
            ('UI/UX Design','Creative','Designing user interfaces and experiences'),
            ('Video Editing','Creative','Editing videos for various digital platforms'),
            ('Research & Analysis','Analytical','Systematic investigation and data interpretation'),
            ('Public Speaking','Soft Skills','Presenting ideas confidently to an audience'),
            ('Legal Writing','Technical','Writing legal documents, contracts, and briefs'),
        ]
        c.executemany('INSERT INTO skills (name,category,description) VALUES (?,?,?)', skills)
        print(f"[OK] Seeded {len(skills)} skills.")

    # ── SEED: SKILL RESOURCES ─────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM skill_resources").fetchone()[0]
    if existing == 0:
        resources = [
            (1,'Python for Everybody - Full Course','Course','https://www.coursera.org/specializations/python','Coursera','2 months',0),
            (1,'Python Tutorial - W3Schools','Article','https://www.w3schools.com/python/','W3Schools','Self-paced',1),
            (1,'Automate the Boring Stuff with Python','Book','https://automatetheboringstuff.com/','Online Book','Self-paced',1),
            (2,'Data Structures Easy to Advanced - Full Course','Video','https://www.youtube.com/watch?v=RBSGKlAvoiM','YouTube','8 hours',1),
            (2,'LeetCode Practice Problems','Practice','https://leetcode.com/','LeetCode','Ongoing',1),
            (3,'SQL Tutorial for Beginners','Video','https://www.youtube.com/watch?v=HXV3zeQKqGY','YouTube','4 hours',1),
            (3,'Mode SQL Tutorial','Course','https://mode.com/sql-tutorial/','Mode Analytics','3 hours',1),
            (4,'Machine Learning Specialization','Course','https://www.coursera.org/specializations/machine-learning-introduction','Coursera','3 months',0),
            (5,'Khan Academy Statistics','Course','https://www.khanacademy.org/math/statistics-probability','Khan Academy','Self-paced',1),
            (6,'Financial Analysis & Valuation','Course','https://www.edx.org/course/financial-analysis','edX','6 weeks',0),
            (7,'Google Digital Marketing Course','Course','https://learndigital.withgoogle.com/','Google','40 hours',1),
            (8,'Communication Skills - LinkedIn Learning','Course','https://www.linkedin.com/learning/','LinkedIn','2 hours',0),
            (10,'IDEO Design Thinking','Article','https://designthinking.ideo.com/','IDEO','Self-paced',1),
            (11,'Figma Tutorial for Beginners','Video','https://www.youtube.com/watch?v=FTFaQWZBqQ8','YouTube','2 hours',1),
            (12,'DaVinci Resolve Full Tutorial','Video','https://www.youtube.com/watch?v=63Ln33O4p4c','YouTube','3 hours',1),
        ]
        c.executemany(
            'INSERT INTO skill_resources (skill_id,title,resource_type,url,platform,duration,is_free) VALUES (?,?,?,?,?,?,?)',
            resources
        )
        print(f"[OK] Seeded {len(resources)} skill resources.")

    conn.commit()
    conn.close()
    print("\n[DONE] Database setup complete! careerpath.db is ready.")


if __name__ == '__main__':
    setup()
