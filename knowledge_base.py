# =============================================================================
# knowledge_base.py
# Contains all predefined responses for the AI & ML Learning Assistant Chatbot.
# Organized by category: AI, ML, Deep Learning, Algorithms, Data Science, Python Libraries.
# =============================================================================

# ─────────────────────────────────────────────────────────────────────────────
# GREETINGS & FAREWELLS
# ─────────────────────────────────────────────────────────────────────────────
GREETINGS = {
    "keywords": ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "howdy", "greetings"],
    "response": (
        "Hello! 👋 Welcome to the AI & Machine Learning Learning Assistant.\n"
        "I can help you learn about:\n"
        "  • Artificial Intelligence (AI)\n"
        "  • Machine Learning (ML)\n"
        "  • Deep Learning & Neural Networks\n"
        "  • ML Algorithms (Decision Tree, SVM, KNN, etc.)\n"
        "  • Data Science basics\n"
        "  • Python libraries (NumPy, Pandas, Scikit-learn, etc.)\n\n"
        "What would you like to learn today?"
    )
}

THANKS = {
    "keywords": ["thank", "thanks", "thank you", "thx", "ty", "appreciate"],
    "response": "You're welcome! 😊 Feel free to ask more questions about AI and Machine Learning. I'm here to help!"
}

FAREWELL = {
    "keywords": ["bye", "goodbye", "see you", "exit", "quit", "later", "farewell"],
    "response": "Goodbye! 👋 Happy learning! Keep exploring the world of AI & Machine Learning. See you next time!"
}

HELP = {
    "keywords": ["help", "what can you do", "what do you know", "topics", "menu"],
    "response": (
        "Here's what I can teach you:\n\n"
        "📘 ARTIFICIAL INTELLIGENCE\n"
        "  what is ai, history of ai, types of ai, narrow ai, general ai, super ai,\n"
        "  ai applications, ai ethics, intelligent agents, search algorithms,\n"
        "  expert systems, robotics, computer vision, nlp, speech recognition\n\n"
        "📗 MACHINE LEARNING\n"
        "  what is ml, supervised learning, unsupervised learning, reinforcement learning,\n"
        "  classification, regression, clustering, features, labels, overfitting,\n"
        "  underfitting, bias variance, cross validation, confusion matrix,\n"
        "  accuracy, precision, recall, f1 score, roc curve, auc\n\n"
        "📙 DEEP LEARNING\n"
        "  neural networks, perceptron, activation functions, cnn, rnn, lstm, gru,\n"
        "  transformers, backpropagation, gradient descent, epoch, batch size, learning rate\n\n"
        "📕 ALGORITHMS\n"
        "  linear regression, logistic regression, decision tree, random forest,\n"
        "  naive bayes, knn, k-means, svm, gradient boosting, xgboost, adaboost\n\n"
        "📓 DATA SCIENCE\n"
        "  dataset, data cleaning, missing values, outliers, normalization,\n"
        "  standardization, encoding, feature selection, data visualization\n\n"
        "🐍 PYTHON LIBRARIES\n"
        "  numpy, pandas, matplotlib, scikit-learn, tensorflow, keras, pytorch"
    )
}

# ─────────────────────────────────────────────────────────────────────────────
# ARTIFICIAL INTELLIGENCE
# ─────────────────────────────────────────────────────────────────────────────
AI_KNOWLEDGE = {

    "what_is_ai": {
        "keywords": ["what is ai", "what is artificial intelligence", "define ai",
                     "definition of ai", "meaning of ai", "explain ai"],
        "response": (
            "🤖 What is Artificial Intelligence (AI)?\n\n"
            "Artificial Intelligence (AI) is a branch of computer science that enables machines "
            "to simulate human intelligence — including learning, reasoning, problem-solving, "
            "perception, and language understanding.\n\n"
            "Think of AI as teaching a computer to 'think' and 'act' smartly, the way a human would.\n\n"
            "Key capabilities of AI:\n"
            "  • Learning from experience (Machine Learning)\n"
            "  • Understanding and generating language (NLP)\n"
            "  • Recognizing images and faces (Computer Vision)\n"
            "  • Making decisions and solving problems\n"
            "  • Controlling robots and autonomous vehicles\n\n"
            "Real-world examples:\n"
            "  • Google Search → finds relevant results intelligently\n"
            "  • Siri / Alexa → understands spoken language\n"
            "  • Netflix → recommends movies based on your watch history\n"
            "  • Tesla → self-driving using AI vision and decision-making\n\n"
            "AI is not a single technology — it's an umbrella term for many techniques."
        )
    },

    "history_of_ai": {
        "keywords": ["history of ai", "history of artificial intelligence", "origin of ai",
                     "when was ai invented", "ai history", "evolution of ai"],
        "response": (
            "📜 History of Artificial Intelligence\n\n"
            "1943 — Warren McCulloch & Walter Pitts created the first mathematical model of a neuron.\n"
            "1950 — Alan Turing proposed the 'Turing Test' to measure machine intelligence.\n"
            "1956 — John McCarthy coined the term 'Artificial Intelligence' at the Dartmouth Conference.\n"
            "1966 — ELIZA, the first chatbot, was developed at MIT.\n"
            "1980s — Expert systems gained popularity in business.\n"
            "1997 — IBM's Deep Blue defeated chess world champion Garry Kasparov.\n"
            "2011 — IBM Watson won the quiz show Jeopardy!\n"
            "2012 — Deep learning revolution began with AlexNet winning ImageNet.\n"
            "2016 — Google DeepMind's AlphaGo defeated the world Go champion.\n"
            "2020s — Large Language Models (ChatGPT, Gemini, Claude) emerged.\n\n"
            "AI has gone through multiple 'winters' (periods of low funding) and 'springs' (boom periods)."
        )
    },

    "types_of_ai": {
        "keywords": ["types of ai", "kinds of ai", "categories of ai", "ai types",
                     "classification of ai", "different types of ai"],
        "response": (
            "🗂️ Types of Artificial Intelligence\n\n"
            "AI can be classified in two ways:\n\n"
            "━━ BY CAPABILITY ━━\n"
            "1. Narrow AI (Weak AI)\n"
            "   → Designed for a single specific task.\n"
            "   → Example: Spam filters, face recognition, chess engines.\n\n"
            "2. General AI (Strong AI)\n"
            "   → Can perform any intellectual task a human can.\n"
            "   → Does not exist yet — still theoretical.\n\n"
            "3. Super AI\n"
            "   → Surpasses human intelligence in every domain.\n"
            "   → Completely hypothetical and futuristic.\n\n"
            "━━ BY FUNCTIONALITY ━━\n"
            "1. Reactive Machines → No memory; react to current input only. (Example: Deep Blue)\n"
            "2. Limited Memory → Uses past data to make decisions. (Example: Self-driving cars)\n"
            "3. Theory of Mind → Understands emotions and beliefs. (Not yet achieved)\n"
            "4. Self-Aware AI → Has consciousness and self-awareness. (Hypothetical)"
        )
    },

    "narrow_ai": {
        "keywords": ["narrow ai", "weak ai", "artificial narrow intelligence", "ani"],
        "response": (
            "🎯 Narrow AI (Weak AI)\n\n"
            "Narrow AI refers to AI systems that are designed and trained to perform "
            "one specific task very well — but cannot do anything outside that task.\n\n"
            "This is the ONLY type of AI that exists today.\n\n"
            "Examples of Narrow AI:\n"
            "  • Google Translate → translates languages only\n"
            "  • Face ID on smartphones → recognizes faces only\n"
            "  • Spam filters → classifies emails only\n"
            "  • AlphaGo → plays the game of Go only\n"
            "  • Recommendation systems → suggests content only\n\n"
            "Why 'narrow'? Because it's specialized. A spam filter can't play chess, "
            "and a chess engine can't translate text."
        )
    },

    "general_ai": {
        "keywords": ["general ai", "strong ai", "artificial general intelligence", "agi"],
        "response": (
            "🌐 General AI (Strong AI / AGI)\n\n"
            "Artificial General Intelligence (AGI) refers to a machine that can understand, "
            "learn, and apply intelligence across any task — just like a human being.\n\n"
            "Key characteristics:\n"
            "  • Can transfer learning from one domain to another\n"
            "  • Can reason, plan, and solve novel problems\n"
            "  • Exhibits common sense\n"
            "  • Can understand emotions and social contexts\n\n"
            "Current status: AGI does NOT exist yet.\n"
            "It is a long-term goal of AI research.\n\n"
            "Famous quote — Alan Turing (1950):\n"
            "'Can machines think?' — this question inspired the pursuit of AGI."
        )
    },

    "super_ai": {
        "keywords": ["super ai", "superintelligence", "artificial superintelligence", "asi"],
        "response": (
            "🚀 Super AI (Artificial Superintelligence / ASI)\n\n"
            "Super AI refers to a hypothetical AI that surpasses human intelligence "
            "in every possible domain — creativity, problem-solving, emotional intelligence, "
            "scientific discovery, and more.\n\n"
            "Key points:\n"
            "  • Does NOT exist — purely theoretical\n"
            "  • Would be millions of times smarter than humans\n"
            "  • Raises significant ethical and existential concerns\n"
            "  • Discussed by researchers like Nick Bostrom (book: Superintelligence)\n\n"
            "The 'AI Singularity' refers to the hypothetical moment when AI becomes "
            "self-improving and surpasses human control."
        )
    },

    "ai_applications": {
        "keywords": ["ai applications", "ai uses", "applications of ai", "uses of ai",
                     "where is ai used", "real world ai", "ai examples"],
        "response": (
            "🌍 Real-World Applications of AI\n\n"
            "Healthcare:\n"
            "  • Disease diagnosis (cancer detection from X-rays)\n"
            "  • Drug discovery and genomics\n"
            "  • Robotic surgery assistance\n\n"
            "Finance:\n"
            "  • Fraud detection in credit card transactions\n"
            "  • Algorithmic stock trading\n"
            "  • Credit scoring and loan approval\n\n"
            "Transportation:\n"
            "  • Self-driving cars (Tesla, Waymo)\n"
            "  • Route optimization (Google Maps)\n"
            "  • Air traffic control\n\n"
            "E-commerce & Entertainment:\n"
            "  • Product recommendations (Amazon, Netflix)\n"
            "  • Chatbots and virtual assistants\n"
            "  • Content personalization\n\n"
            "Education:\n"
            "  • Personalized learning platforms\n"
            "  • AI tutoring systems\n"
            "  • Automated grading\n\n"
            "Other fields: agriculture, cybersecurity, manufacturing, legal, gaming."
        )
    },

    "ai_ethics": {
        "keywords": ["ai ethics", "ethics of ai", "ethical ai", "ai bias", "ai fairness",
                     "responsible ai", "ai dangers", "ai risks"],
        "response": (
            "⚖️ AI Ethics\n\n"
            "As AI becomes more powerful, ethical concerns grow more important.\n\n"
            "Key ethical issues in AI:\n\n"
            "1. Bias & Fairness\n"
            "   → AI can learn and amplify human biases from training data.\n"
            "   → Example: Biased hiring algorithms that favor certain demographics.\n\n"
            "2. Privacy\n"
            "   → AI systems collect and process vast amounts of personal data.\n"
            "   → Facial recognition used for mass surveillance.\n\n"
            "3. Transparency & Explainability\n"
            "   → Many AI models are 'black boxes' — we don't know why they decide.\n\n"
            "4. Job Displacement\n"
            "   → Automation may replace many human jobs.\n\n"
            "5. Accountability\n"
            "   → Who is responsible when an AI makes a harmful mistake?\n\n"
            "6. Safety & Control\n"
            "   → Ensuring powerful AI systems remain under human control.\n\n"
            "Guidelines like the EU AI Act and Google's AI Principles aim to address these concerns."
        )
    },

    "ai_advantages": {
        "keywords": ["advantages of ai", "benefits of ai", "pros of ai", "ai benefits",
                     "positive effects of ai"],
        "response": (
            "✅ Advantages of Artificial Intelligence\n\n"
            "1. 24/7 Availability — AI systems never need sleep or rest.\n"
            "2. Speed — Processes millions of data points in seconds.\n"
            "3. Accuracy — Reduces human error in repetitive tasks.\n"
            "4. Automation — Handles tedious, repetitive tasks automatically.\n"
            "5. Data Analysis — Uncovers patterns humans would miss.\n"
            "6. Personalization — Tailors experiences to individual users.\n"
            "7. Dangerous Tasks — Robots can work in hazardous environments.\n"
            "8. Better Decisions — AI can analyze complex data to support decisions.\n\n"
            "Example: AI in radiology can detect tumors in X-rays with higher accuracy than humans."
        )
    },

    "ai_disadvantages": {
        "keywords": ["disadvantages of ai", "drawbacks of ai", "cons of ai", "problems with ai",
                     "limitations of ai", "negative effects of ai"],
        "response": (
            "❌ Disadvantages of Artificial Intelligence\n\n"
            "1. High Cost — Development, hardware, and maintenance are expensive.\n"
            "2. Job Loss — Automation threatens many employment sectors.\n"
            "3. Lack of Creativity — AI cannot think outside its training data.\n"
            "4. No Common Sense — Struggles with situations outside its training.\n"
            "5. Bias — Can learn and reproduce biases from training data.\n"
            "6. Privacy Concerns — Requires massive amounts of user data.\n"
            "7. Dependence — Over-reliance on AI can reduce human skill.\n"
            "8. Security Risks — AI systems can be hacked or manipulated.\n\n"
            "Example: A self-driving car trained mostly on sunny weather may fail in snow."
        )
    },

    "nlp": {
        "keywords": ["nlp", "natural language processing", "natural language", "text processing",
                     "language model", "language understanding"],
        "response": (
            "💬 Natural Language Processing (NLP)\n\n"
            "NLP is the branch of AI that enables computers to understand, interpret, "
            "and generate human language (text and speech).\n\n"
            "Key NLP tasks:\n"
            "  • Tokenization — splitting text into words or sentences\n"
            "  • POS Tagging — labeling words as noun, verb, adjective, etc.\n"
            "  • Named Entity Recognition (NER) — identifying names, places, dates\n"
            "  • Sentiment Analysis — detecting emotion in text\n"
            "  • Machine Translation — translating between languages\n"
            "  • Text Summarization — condensing long text\n"
            "  • Question Answering — answering questions from text\n\n"
            "Real-world NLP applications:\n"
            "  • Google Translate\n"
            "  • Email spam detection\n"
            "  • ChatGPT and conversational AI\n"
            "  • Grammar checkers (Grammarly)\n"
            "  • Voice assistants (Alexa, Siri)"
        )
    },

    "computer_vision": {
        "keywords": ["computer vision", "image recognition", "object detection", "image processing",
                     "face recognition", "cv"],
        "response": (
            "👁️ Computer Vision\n\n"
            "Computer Vision is the field of AI that enables machines to interpret "
            "and understand visual information from images and videos.\n\n"
            "Core tasks in Computer Vision:\n"
            "  • Image Classification — 'Is this a cat or a dog?'\n"
            "  • Object Detection — 'Where are the cars in this image?'\n"
            "  • Image Segmentation — Outline each object's shape precisely\n"
            "  • Facial Recognition — Identify or verify a person's face\n"
            "  • Optical Character Recognition (OCR) — Read text from images\n\n"
            "Real-world applications:\n"
            "  • Medical imaging (tumor detection in MRI scans)\n"
            "  • Self-driving cars (detecting pedestrians and traffic signs)\n"
            "  • Smartphone face unlock\n"
            "  • Quality control in manufacturing\n"
            "  • Security and surveillance systems\n\n"
            "Key technology: Convolutional Neural Networks (CNNs) are the backbone of most CV systems."
        )
    },

    "expert_systems": {
        "keywords": ["expert system", "expert systems", "knowledge based system", "rule based system"],
        "response": (
            "🧠 Expert Systems\n\n"
            "An expert system is an AI program that uses a knowledge base and inference rules "
            "to mimic the decision-making ability of a human expert in a specific domain.\n\n"
            "Components:\n"
            "  1. Knowledge Base — stores facts and rules about a domain\n"
            "  2. Inference Engine — applies rules to derive conclusions\n"
            "  3. User Interface — allows users to ask questions\n\n"
            "Famous examples:\n"
            "  • MYCIN — diagnosed bacterial infections (medical)\n"
            "  • DENDRAL — identified chemical structures\n"
            "  • XCON — configured VAX computers (Digital Equipment Corp.)\n\n"
            "Advantages: Consistent, available 24/7, captures expert knowledge.\n"
            "Limitations: Cannot learn from new data; limited to their defined domain."
        )
    },

    "intelligent_agents": {
        "keywords": ["intelligent agent", "intelligent agents", "ai agent", "agent in ai"],
        "response": (
            "🤖 Intelligent Agents in AI\n\n"
            "An intelligent agent is any entity that perceives its environment through sensors "
            "and takes actions through actuators to achieve its goals.\n\n"
            "PEAS framework describes an agent:\n"
            "  • Performance Measure — What defines success?\n"
            "  • Environment — Where does the agent operate?\n"
            "  • Actuators — What actions can it take?\n"
            "  • Sensors — How does it perceive the environment?\n\n"
            "Types of agents:\n"
            "  1. Simple Reflex Agent — acts on current input only\n"
            "  2. Model-Based Agent — maintains internal state/model\n"
            "  3. Goal-Based Agent — acts to achieve specific goals\n"
            "  4. Utility-Based Agent — maximizes a utility function\n"
            "  5. Learning Agent — learns and improves over time\n\n"
            "Example: A self-driving car is an intelligent agent.\n"
            "  • Sensors: cameras, lidar, GPS\n"
            "  • Actuators: steering, brakes, accelerator\n"
            "  • Goal: reach destination safely"
        )
    },

    "robotics": {
        "keywords": ["robotics", "robot", "robots", "autonomous robot"],
        "response": (
            "🦾 Robotics in AI\n\n"
            "Robotics combines AI, mechanical engineering, and electronics to create "
            "machines (robots) that can perceive, decide, and act in the physical world.\n\n"
            "Types of robots:\n"
            "  • Industrial robots — assembly lines, welding, painting\n"
            "  • Service robots — healthcare, cleaning, delivery\n"
            "  • Autonomous robots — drones, self-driving vehicles\n"
            "  • Humanoid robots — Sophia, Atlas (Boston Dynamics)\n\n"
            "AI technologies used in robotics:\n"
            "  • Computer Vision — for perception\n"
            "  • Reinforcement Learning — for movement control\n"
            "  • Path Planning — for navigation\n"
            "  • NLP — for human-robot interaction\n\n"
            "Applications: Surgery (da Vinci robot), space exploration (NASA rovers), "
            "warehouses (Amazon Kiva robots)."
        )
    },

    "speech_recognition": {
        "keywords": ["speech recognition", "voice recognition", "speech to text", "stt",
                     "voice processing", "asr"],
        "response": (
            "🎤 Speech Recognition\n\n"
            "Speech recognition (also called Automatic Speech Recognition, ASR) is the "
            "AI technology that converts spoken language into text.\n\n"
            "How it works:\n"
            "  1. Audio is captured via microphone\n"
            "  2. Signal is converted to digital form\n"
            "  3. Features are extracted (MFCC — Mel-Frequency Cepstral Coefficients)\n"
            "  4. Model maps audio to words/phonemes\n"
            "  5. Language model improves accuracy using context\n\n"
            "Technologies used: Deep Learning (RNN, LSTM, Transformers), Hidden Markov Models.\n\n"
            "Real-world applications:\n"
            "  • Voice assistants — Siri, Alexa, Google Assistant\n"
            "  • Voice-to-text on smartphones\n"
            "  • Transcription services (Otter.ai)\n"
            "  • Accessibility tools for differently-abled users\n"
            "  • Call center automation"
        )
    },

    "search_algorithms": {
        "keywords": ["search algorithm", "search algorithms", "bfs", "dfs", "a star",
                     "uninformed search", "informed search", "heuristic search"],
        "response": (
            "🔍 Search Algorithms in AI\n\n"
            "Search algorithms help AI find solutions to problems by exploring a space of states.\n\n"
            "━━ UNINFORMED SEARCH (no domain knowledge) ━━\n"
            "1. Breadth-First Search (BFS)\n"
            "   → Explores level by level; guarantees shortest path.\n"
            "2. Depth-First Search (DFS)\n"
            "   → Explores deep into one branch before backtracking.\n"
            "3. Uniform Cost Search\n"
            "   → Explores by lowest cost path.\n\n"
            "━━ INFORMED SEARCH (uses heuristics) ━━\n"
            "1. Greedy Best-First Search\n"
            "   → Uses heuristic to pick the most promising path.\n"
            "2. A* Search\n"
            "   → Combines actual cost + heuristic; optimal and efficient.\n"
            "   → Used in GPS navigation and game AI.\n\n"
            "Example: A* finding the shortest path on a map:\n"
            "  f(n) = g(n) + h(n)\n"
            "  g(n) = cost from start\n"
            "  h(n) = estimated cost to goal"
        )
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# MACHINE LEARNING
# ─────────────────────────────────────────────────────────────────────────────
ML_KNOWLEDGE = {

    "what_is_ml": {
        "keywords": ["what is ml", "what is machine learning", "define machine learning",
                     "definition of ml", "explain machine learning", "meaning of machine learning"],
        "response": (
            "📊 What is Machine Learning (ML)?\n\n"
            "Machine Learning is a subset of AI that enables computers to learn patterns "
            "from data and make predictions or decisions — WITHOUT being explicitly programmed "
            "for each task.\n\n"
            "The core idea: Instead of writing rules manually, you feed data to an algorithm "
            "and let it discover the rules automatically.\n\n"
            "Traditional Programming:\n"
            "  Data + Rules → Output\n\n"
            "Machine Learning:\n"
            "  Data + Output → Rules (learned automatically)\n\n"
            "Real-world examples:\n"
            "  • Email spam detection — learns what makes an email spam\n"
            "  • House price prediction — learns from past sale prices\n"
            "  • Image recognition — learns to identify objects in photos\n"
            "  • Fraud detection — learns unusual transaction patterns\n\n"
            "ML requires three things: Data, Algorithm, and Computing Power."
        )
    },

    "ai_vs_ml": {
        "keywords": ["difference between ai and ml", "ai vs ml", "ai and ml difference",
                     "compare ai and ml", "ml vs ai", "what is the difference between ai and ml"],
        "response": (
            "🔀 Difference Between AI and ML\n\n"
            "┌─────────────────────────────────────────────────────┐\n"
            "│              AI                 │        ML          │\n"
            "├─────────────────────────────────┼────────────────────┤\n"
            "│ Broader concept                 │ Subset of AI       │\n"
            "│ Simulate human intelligence     │ Learn from data    │\n"
            "│ Includes rule-based systems     │ Statistics-based   │\n"
            "│ May not need data               │ Always needs data  │\n"
            "│ e.g., Expert systems, search    │ e.g., Regression,  │\n"
            "│       algorithms                │ Neural Networks    │\n"
            "└─────────────────────────────────┴────────────────────┘\n\n"
            "Simple analogy:\n"
            "  AI = the entire field of making machines smart.\n"
            "  ML = one powerful approach within AI that uses data.\n"
            "  DL = a subset of ML that uses deep neural networks.\n\n"
            "Relationship: AI ⊃ ML ⊃ Deep Learning"
        )
    },

    "types_of_ml": {
        "keywords": ["types of machine learning", "types of ml", "kinds of ml",
                     "categories of ml", "ml types", "different types of ml"],
        "response": (
            "📂 Types of Machine Learning\n\n"
            "1. Supervised Learning\n"
            "   → Learns from labeled data (input-output pairs).\n"
            "   → Goal: predict output for new inputs.\n"
            "   → Example: Email spam detection, house price prediction.\n\n"
            "2. Unsupervised Learning\n"
            "   → Learns from unlabeled data; finds hidden patterns.\n"
            "   → Goal: discover structure in data.\n"
            "   → Example: Customer segmentation, topic modeling.\n\n"
            "3. Semi-Supervised Learning\n"
            "   → Uses a small amount of labeled data + large unlabeled data.\n"
            "   → Useful when labeling is expensive.\n"
            "   → Example: Medical image labeling.\n\n"
            "4. Reinforcement Learning\n"
            "   → Agent learns by interacting with an environment.\n"
            "   → Receives rewards (good) or penalties (bad).\n"
            "   → Example: AlphaGo, game-playing AI, robot control.\n\n"
            "Rule of thumb:\n"
            "  Have labels? → Supervised\n"
            "  No labels? → Unsupervised\n"
            "  Few labels? → Semi-supervised\n"
            "  Learning by doing? → Reinforcement"
        )
    },

    "supervised_learning": {
        "keywords": ["supervised learning", "supervised ml", "labeled data", "labeled training"],
        "response": (
            "✅ Supervised Learning\n\n"
            "Supervised learning is a type of ML where the model is trained on labeled data — "
            "meaning every training example has a known correct output (label).\n\n"
            "How it works:\n"
            "  1. Collect data with inputs (features) and known outputs (labels)\n"
            "  2. Train the model on this data\n"
            "  3. Model learns the mapping: Input → Output\n"
            "  4. Test on new unseen data\n\n"
            "Two main tasks:\n"
            "  • Classification — output is a category (spam/not spam, cat/dog)\n"
            "  • Regression — output is a number (house price, temperature)\n\n"
            "Common algorithms:\n"
            "  Linear Regression, Logistic Regression, Decision Trees,\n"
            "  Random Forest, SVM, KNN, Neural Networks\n\n"
            "Example: Predicting if an email is spam:\n"
            "  Input (features): word count, sender, subject keywords\n"
            "  Output (label): Spam (1) or Not Spam (0)"
        )
    },

    "unsupervised_learning": {
        "keywords": ["unsupervised learning", "unsupervised ml", "clustering", "unlabeled data",
                     "finding patterns"],
        "response": (
            "🔍 Unsupervised Learning\n\n"
            "Unsupervised learning is a type of ML where the model learns from data "
            "that has NO labels. The model must find hidden patterns or structure on its own.\n\n"
            "Two main tasks:\n"
            "  • Clustering — grouping similar data points together\n"
            "  • Dimensionality Reduction — compressing data while keeping key info\n\n"
            "Common algorithms:\n"
            "  • K-Means Clustering\n"
            "  • Hierarchical Clustering\n"
            "  • DBSCAN\n"
            "  • Principal Component Analysis (PCA)\n"
            "  • Autoencoders\n\n"
            "Real-world examples:\n"
            "  • Customer segmentation in marketing\n"
            "  • Anomaly detection in network traffic\n"
            "  • Document topic modeling\n"
            "  • Gene expression analysis in biology\n\n"
            "Key difference from supervised learning:\n"
            "  Supervised: 'Here are cats and dogs, learn the difference.'\n"
            "  Unsupervised: 'Here are animals — figure out how to group them.'"
        )
    },

    "reinforcement_learning": {
        "keywords": ["reinforcement learning", "rl", "reward", "agent", "q learning",
                     "policy", "environment rl"],
        "response": (
            "🎮 Reinforcement Learning (RL)\n\n"
            "Reinforcement Learning is a type of ML where an agent learns by interacting "
            "with an environment. It receives rewards for good actions and penalties for bad ones.\n\n"
            "Key components:\n"
            "  • Agent — the learner/decision-maker\n"
            "  • Environment — where the agent operates\n"
            "  • State — current situation of the agent\n"
            "  • Action — what the agent does\n"
            "  • Reward — feedback signal (+/-)\n"
            "  • Policy — strategy the agent follows\n\n"
            "Learning cycle:\n"
            "  Agent → takes Action → Environment changes → State + Reward → Agent learns\n\n"
            "Famous applications:\n"
            "  • AlphaGo — mastered the game of Go\n"
            "  • OpenAI Five — played Dota 2 at superhuman level\n"
            "  • Robot walking and manipulation\n"
            "  • Recommendation systems\n"
            "  • Self-driving vehicle control\n\n"
            "Popular algorithms: Q-Learning, SARSA, DQN, PPO, A3C"
        )
    },

    "classification": {
        "keywords": ["classification", "binary classification", "multiclass classification",
                     "classify", "classifier"],
        "response": (
            "🏷️ Classification in Machine Learning\n\n"
            "Classification is a supervised learning task where the goal is to predict "
            "which category (class) an input belongs to.\n\n"
            "Types:\n"
            "  • Binary Classification — 2 classes (Yes/No, Spam/Not Spam)\n"
            "  • Multi-class Classification — 3+ classes (Cat/Dog/Bird)\n"
            "  • Multi-label Classification — multiple labels per input\n\n"
            "Common algorithms:\n"
            "  Logistic Regression, Decision Tree, Random Forest, SVM, KNN, Naive Bayes, Neural Networks\n\n"
            "Evaluation metrics:\n"
            "  Accuracy, Precision, Recall, F1 Score, ROC-AUC\n\n"
            "Examples:\n"
            "  • Spam detection (spam / not spam)\n"
            "  • Disease diagnosis (positive / negative)\n"
            "  • Sentiment analysis (positive / neutral / negative)\n"
            "  • Handwritten digit recognition (0–9)"
        )
    },

    "regression": {
        "keywords": ["regression", "predict number", "continuous output", "numerical prediction"],
        "response": (
            "📈 Regression in Machine Learning\n\n"
            "Regression is a supervised learning task where the goal is to predict "
            "a continuous numerical value (not a category).\n\n"
            "The model learns: Given inputs X, predict a number Y.\n\n"
            "Types of regression:\n"
            "  • Simple Linear Regression — one input feature\n"
            "  • Multiple Linear Regression — multiple input features\n"
            "  • Polynomial Regression — curved relationships\n"
            "  • Ridge/Lasso Regression — with regularization\n\n"
            "Evaluation metrics:\n"
            "  • Mean Absolute Error (MAE)\n"
            "  • Mean Squared Error (MSE)\n"
            "  • Root Mean Squared Error (RMSE)\n"
            "  • R² Score (goodness of fit)\n\n"
            "Examples:\n"
            "  • House price prediction\n"
            "  • Stock price forecasting\n"
            "  • Temperature prediction\n"
            "  • Sales revenue estimation"
        )
    },

    "overfitting": {
        "keywords": ["overfitting", "overfit", "over fitting"],
        "response": (
            "⚠️ Overfitting\n\n"
            "Overfitting occurs when a ML model learns the training data TOO well — "
            "including the noise and random fluctuations — and performs poorly on new, unseen data.\n\n"
            "Analogy: A student who memorizes past exam answers word-for-word instead of "
            "understanding the concepts. They fail when slightly different questions appear.\n\n"
            "Signs of overfitting:\n"
            "  • Very high training accuracy\n"
            "  • Much lower test/validation accuracy\n"
            "  • Large gap between train and test performance\n\n"
            "Causes:\n"
            "  • Model is too complex\n"
            "  • Too little training data\n"
            "  • Training for too many epochs\n\n"
            "Solutions:\n"
            "  • Use more training data\n"
            "  • Simplify the model (fewer layers/features)\n"
            "  • Apply regularization (L1, L2, Dropout)\n"
            "  • Cross-validation\n"
            "  • Early stopping\n"
            "  • Data augmentation"
        )
    },

    "underfitting": {
        "keywords": ["underfitting", "underfit", "under fitting"],
        "response": (
            "⚠️ Underfitting\n\n"
            "Underfitting occurs when a ML model is too simple to capture the underlying "
            "patterns in the data. It performs poorly on BOTH training and test data.\n\n"
            "Analogy: A student who barely studied and can't even answer the practice problems.\n\n"
            "Signs of underfitting:\n"
            "  • Low training accuracy\n"
            "  • Low test accuracy\n"
            "  • The model makes very simple predictions\n\n"
            "Causes:\n"
            "  • Model is too simple\n"
            "  • Too few features\n"
            "  • Not enough training time (too few epochs)\n\n"
            "Solutions:\n"
            "  • Use a more complex model\n"
            "  • Add more features (feature engineering)\n"
            "  • Train for more epochs\n"
            "  • Reduce regularization\n"
            "  • Remove noise from data"
        )
    },

    "bias_variance": {
        "keywords": ["bias variance", "bias-variance", "bias variance tradeoff",
                     "bias and variance", "high bias", "high variance"],
        "response": (
            "⚖️ Bias-Variance Tradeoff\n\n"
            "This is one of the most important concepts in ML, explaining the fundamental "
            "tension between model complexity and generalization.\n\n"
            "Bias:\n"
            "  → Error due to wrong assumptions in the model.\n"
            "  → High bias = model is too simple = underfitting.\n"
            "  → Example: fitting a straight line to curved data.\n\n"
            "Variance:\n"
            "  → Error due to sensitivity to small fluctuations in training data.\n"
            "  → High variance = model is too complex = overfitting.\n"
            "  → Example: model memorizes every training point.\n\n"
            "Total Error = Bias² + Variance + Irreducible Noise\n\n"
            "The Tradeoff:\n"
            "  • Decrease bias → increase variance (more complex model)\n"
            "  • Decrease variance → increase bias (simpler model)\n"
            "  • Goal: Find the sweet spot with low bias AND low variance.\n\n"
            "Solution: Cross-validation helps find the optimal model complexity."
        )
    },

    "cross_validation": {
        "keywords": ["cross validation", "k fold", "kfold", "k-fold", "validation"],
        "response": (
            "🔁 Cross-Validation\n\n"
            "Cross-validation is a technique to evaluate a model's performance more reliably "
            "by testing it on multiple different subsets of the data.\n\n"
            "Why? Using a single train/test split can give misleading results depending "
            "on which data happened to be in each set.\n\n"
            "Most common: K-Fold Cross-Validation\n"
            "  1. Split data into K equal parts (folds)\n"
            "  2. For each fold:\n"
            "     - Use that fold as the test set\n"
            "     - Use remaining K-1 folds as training set\n"
            "  3. Train and evaluate K times\n"
            "  4. Average the K scores for final evaluation\n\n"
            "Example with K=5:\n"
            "  Fold 1: Test=[1], Train=[2,3,4,5]\n"
            "  Fold 2: Test=[2], Train=[1,3,4,5]\n"
            "  ...and so on\n\n"
            "Variants: Stratified K-Fold (preserves class balance), Leave-One-Out (LOO)\n\n"
            "Common choice: K=5 or K=10"
        )
    },

    "confusion_matrix": {
        "keywords": ["confusion matrix", "tp", "fp", "tn", "fn", "true positive",
                     "false positive", "true negative", "false negative"],
        "response": (
            "📊 Confusion Matrix\n\n"
            "A confusion matrix is a table used to evaluate the performance of a "
            "classification model by comparing predicted labels vs actual labels.\n\n"
            "For binary classification:\n"
            "  ┌─────────────────────┬──────────────┬──────────────┐\n"
            "  │                     │ Predicted +  │ Predicted -  │\n"
            "  ├─────────────────────┼──────────────┼──────────────┤\n"
            "  │ Actual Positive (+) │ TP (correct) │ FN (missed)  │\n"
            "  │ Actual Negative (-) │ FP (false    │ TN (correct) │\n"
            "  │                     │  alarm)      │              │\n"
            "  └─────────────────────┴──────────────┴──────────────┘\n\n"
            "  • TP (True Positive) — correctly predicted positive\n"
            "  • TN (True Negative) — correctly predicted negative\n"
            "  • FP (False Positive) — predicted positive but was negative (Type I error)\n"
            "  • FN (False Negative) — predicted negative but was positive (Type II error)\n\n"
            "Derived metrics:\n"
            "  Accuracy  = (TP + TN) / Total\n"
            "  Precision = TP / (TP + FP)\n"
            "  Recall    = TP / (TP + FN)\n"
            "  F1 Score  = 2 × (Precision × Recall) / (Precision + Recall)"
        )
    },

    "accuracy": {
        "keywords": ["accuracy", "model accuracy", "classification accuracy"],
        "response": (
            "🎯 Accuracy\n\n"
            "Accuracy is the most basic model evaluation metric.\n"
            "It measures the percentage of correct predictions out of all predictions.\n\n"
            "Formula: Accuracy = (Correct Predictions) / (Total Predictions) × 100%\n"
            "       = (TP + TN) / (TP + TN + FP + FN)\n\n"
            "Example:\n"
            "  100 emails: 90 correctly classified (70 non-spam + 20 spam), 10 wrong.\n"
            "  Accuracy = 90/100 = 90%\n\n"
            "⚠️ Limitation — The Accuracy Paradox:\n"
            "  Imagine 99% of emails are NOT spam.\n"
            "  A model that always predicts 'not spam' gets 99% accuracy but detects 0 spam!\n\n"
            "  → For imbalanced datasets, use Precision, Recall, or F1 Score instead."
        )
    },

    "precision_recall": {
        "keywords": ["precision", "recall", "precision and recall", "precision recall"],
        "response": (
            "📏 Precision and Recall\n\n"
            "These metrics are critical for imbalanced classification problems.\n\n"
            "Precision:\n"
            "  → Of all positive predictions, how many were ACTUALLY positive?\n"
            "  → Formula: Precision = TP / (TP + FP)\n"
            "  → High precision = few false alarms\n"
            "  → Use when: False positives are costly (spam filter: don't block good emails)\n\n"
            "Recall (Sensitivity):\n"
            "  → Of all actual positives, how many did we CORRECTLY find?\n"
            "  → Formula: Recall = TP / (TP + FN)\n"
            "  → High recall = few missed positives\n"
            "  → Use when: False negatives are costly (cancer screening: don't miss sick patients)\n\n"
            "The Tradeoff:\n"
            "  → Increasing one often decreases the other.\n"
            "  → F1 Score balances both:\n"
            "     F1 = 2 × (Precision × Recall) / (Precision + Recall)"
        )
    },

    "f1_score": {
        "keywords": ["f1 score", "f1", "f-score", "f measure", "f1score"],
        "response": (
            "📐 F1 Score\n\n"
            "F1 Score is the harmonic mean of Precision and Recall.\n"
            "It gives a single score that balances both metrics.\n\n"
            "Formula: F1 = 2 × (Precision × Recall) / (Precision + Recall)\n\n"
            "Why harmonic mean? It penalizes extreme values more than arithmetic mean.\n"
            "  If Precision=1.0 and Recall=0.0 → F1 = 0 (correctly penalized)\n\n"
            "Range: 0 to 1 (1 is perfect)\n\n"
            "When to use F1:\n"
            "  • Imbalanced classes (unequal number of positive/negative samples)\n"
            "  • When both precision and recall matter equally\n\n"
            "Example:\n"
            "  Precision = 0.8, Recall = 0.6\n"
            "  F1 = 2 × (0.8 × 0.6) / (0.8 + 0.6) = 0.96 / 1.4 ≈ 0.686"
        )
    },

    "roc_auc": {
        "keywords": ["roc", "auc", "roc curve", "roc auc", "area under curve"],
        "response": (
            "📊 ROC Curve & AUC\n\n"
            "ROC (Receiver Operating Characteristic) Curve:\n"
            "  A graph that shows how a classifier performs at all possible thresholds.\n"
            "  X-axis: False Positive Rate (FPR = FP / (FP + TN))\n"
            "  Y-axis: True Positive Rate / Recall (TPR = TP / (TP + FN))\n\n"
            "AUC (Area Under the ROC Curve):\n"
            "  A single number summarizing the ROC curve.\n"
            "  Range: 0.0 to 1.0\n\n"
            "Interpretation:\n"
            "  AUC = 1.0 → Perfect classifier\n"
            "  AUC = 0.5 → Random guessing (diagonal line)\n"
            "  AUC < 0.5 → Worse than random\n\n"
            "When to use: When you need to compare classifiers independent of threshold,\n"
            "or when class distribution is imbalanced.\n\n"
            "Practical rule: AUC > 0.8 is generally considered a good model."
        )
    },

    "features_labels": {
        "keywords": ["features", "labels", "feature", "label", "input features",
                     "target variable", "independent variable", "dependent variable"],
        "response": (
            "🏷️ Features and Labels in ML\n\n"
            "Features (also called independent variables or inputs):\n"
            "  → The input variables used by the model to make predictions.\n"
            "  → Example: In house price prediction:\n"
            "     Features = size (sq ft), number of rooms, location, age of house\n\n"
            "Labels (also called targets or outputs):\n"
            "  → The output variable the model is trying to predict.\n"
            "  → Example: In house price prediction:\n"
            "     Label = price of the house\n\n"
            "In code (Pandas):\n"
            "  X = df.drop('price', axis=1)  # Features\n"
            "  y = df['price']               # Labels\n\n"
            "Types of features:\n"
            "  • Numerical — age, salary, temperature\n"
            "  • Categorical — gender, color, city\n"
            "  • Ordinal — rating (1-5), size (S/M/L/XL)\n"
            "  • Text — reviews, descriptions\n"
            "  • Image — pixel values"
        )
    },

    "hyperparameters": {
        "keywords": ["hyperparameter", "hyperparameters", "hyperparameter tuning",
                     "parameters vs hyperparameters"],
        "response": (
            "🎛️ Hyperparameters\n\n"
            "Hyperparameters are configuration settings you set BEFORE training a model.\n"
            "They control the training process itself, not learned from data.\n\n"
            "Parameters vs Hyperparameters:\n"
            "  • Parameters — learned automatically during training (e.g., weights in neural networks)\n"
            "  • Hyperparameters — set manually before training (e.g., learning rate, number of trees)\n\n"
            "Common hyperparameters:\n"
            "  • Learning rate (neural networks)\n"
            "  • Number of estimators (Random Forest)\n"
            "  • Max depth (Decision Tree)\n"
            "  • K (number of neighbors in KNN)\n"
            "  • C and gamma (SVM)\n"
            "  • Batch size and epochs (deep learning)\n\n"
            "Hyperparameter Tuning methods:\n"
            "  • Grid Search — try all combinations exhaustively\n"
            "  • Random Search — try random combinations\n"
            "  • Bayesian Optimization — intelligent search based on past results"
        )
    },

    "train_test_validation": {
        "keywords": ["training data", "testing data", "validation data", "train test split",
                     "train validation test", "dataset split"],
        "response": (
            "📂 Training, Validation, and Test Data\n\n"
            "In ML, data is split into three sets:\n\n"
            "1. Training Data (~60-70%)\n"
            "   → Used to train (fit) the model.\n"
            "   → The model learns patterns from this data.\n\n"
            "2. Validation Data (~10-20%)\n"
            "   → Used to tune hyperparameters and evaluate during training.\n"
            "   → Helps prevent overfitting.\n"
            "   → Used to select the best model.\n\n"
            "3. Test Data (~20-30%)\n"
            "   → Used ONLY once at the very end to measure final performance.\n"
            "   → Simulates performance on completely unseen, real-world data.\n\n"
            "Common split: 70% train / 15% validation / 15% test\n\n"
            "⚠️ Key rule: NEVER use test data during model development.\n"
            "It's a 'cheat-protected' final exam."
        )
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# DEEP LEARNING
# ─────────────────────────────────────────────────────────────────────────────
DL_KNOWLEDGE = {

    "neural_networks": {
        "keywords": ["neural network", "neural networks", "ann", "artificial neural network"],
        "response": (
            "🧠 Neural Networks (Artificial Neural Networks - ANN)\n\n"
            "A neural network is a computing system loosely inspired by the human brain.\n"
            "It consists of layers of interconnected nodes (neurons) that process data.\n\n"
            "Structure:\n"
            "  Input Layer → Hidden Layers → Output Layer\n\n"
            "  • Input Layer: receives raw data (e.g., pixel values, numerical features)\n"
            "  • Hidden Layers: transform data through weighted connections and activations\n"
            "  • Output Layer: produces the final prediction\n\n"
            "How a single neuron works:\n"
            "  1. Receives inputs: x₁, x₂, ..., xₙ\n"
            "  2. Multiplies by weights: w₁x₁ + w₂x₂ + ... + wₙxₙ + bias\n"
            "  3. Applies activation function (e.g., ReLU, Sigmoid)\n"
            "  4. Produces output → input to next layer\n\n"
            "Training: Uses backpropagation + gradient descent to minimize loss.\n\n"
            "Applications: Image recognition, NLP, speech, medical diagnosis."
        )
    },

    "activation_functions": {
        "keywords": ["activation function", "activation functions", "relu", "sigmoid", "tanh",
                     "softmax", "activation"],
        "response": (
            "⚡ Activation Functions\n\n"
            "Activation functions introduce non-linearity into neural networks, "
            "enabling them to learn complex patterns.\n\n"
            "Without activation functions, a neural network would just be linear regression "
            "regardless of depth.\n\n"
            "Common activation functions:\n\n"
            "1. Sigmoid\n"
            "   Formula: σ(x) = 1 / (1 + e⁻ˣ)\n"
            "   Output: 0 to 1\n"
            "   Use: Binary classification output layer\n"
            "   Problem: Vanishing gradient for large |x|\n\n"
            "2. Tanh\n"
            "   Formula: tanh(x) = (eˣ - e⁻ˣ) / (eˣ + e⁻ˣ)\n"
            "   Output: -1 to 1\n"
            "   Use: Hidden layers (better centered than sigmoid)\n\n"
            "3. ReLU (Rectified Linear Unit) ← most popular\n"
            "   Formula: f(x) = max(0, x)\n"
            "   Use: Hidden layers in deep networks\n"
            "   Advantage: Fast, avoids vanishing gradient\n\n"
            "4. Softmax\n"
            "   Converts outputs to probability distribution.\n"
            "   Use: Multi-class classification output layer"
        )
    },

    "cnn": {
        "keywords": ["cnn", "convolutional neural network", "convolution", "convolutional"],
        "response": (
            "🖼️ Convolutional Neural Networks (CNN)\n\n"
            "CNNs are deep learning architectures specifically designed for image data.\n"
            "They automatically learn spatial features (edges, textures, shapes, objects).\n\n"
            "Key layers:\n\n"
            "1. Convolutional Layer\n"
            "   → Applies filters (kernels) to detect features like edges\n"
            "   → Filter slides over the image (convolution operation)\n"
            "   → Creates feature maps\n\n"
            "2. Pooling Layer (Max/Average Pooling)\n"
            "   → Reduces spatial dimensions, retains important features\n"
            "   → Makes model more robust to small shifts\n\n"
            "3. Flatten Layer\n"
            "   → Converts 2D feature maps to 1D vector\n\n"
            "4. Fully Connected (Dense) Layers\n"
            "   → Standard neural network layers for classification\n\n"
            "Famous CNN architectures:\n"
            "  LeNet-5, AlexNet, VGG-16, ResNet, Inception, EfficientNet\n\n"
            "Applications:\n"
            "  Image classification, object detection, face recognition, medical imaging"
        )
    },

    "rnn": {
        "keywords": ["rnn", "recurrent neural network", "recurrent"],
        "response": (
            "🔄 Recurrent Neural Networks (RNN)\n\n"
            "RNNs are designed to work with sequential data (time series, text, speech)\n"
            "where the ORDER of data matters.\n\n"
            "Key idea: RNNs have a 'memory' — the hidden state carries information "
            "from previous steps to the current step.\n\n"
            "Unrolled structure:\n"
            "  x₁ → [RNN] → h₁\n"
            "  x₂ → [RNN + h₁] → h₂\n"
            "  x₃ → [RNN + h₂] → h₃ → Output\n\n"
            "Problem: Vanishing gradient — RNNs struggle to remember long-term dependencies.\n"
            "(Information from many steps ago fades away)\n\n"
            "Solutions: LSTM and GRU (specially designed RNN variants)\n\n"
            "Applications:\n"
            "  • Text generation\n"
            "  • Machine translation\n"
            "  • Sentiment analysis\n"
            "  • Time series forecasting\n"
            "  • Speech recognition"
        )
    },

    "lstm": {
        "keywords": ["lstm", "long short term memory", "long-short term memory"],
        "response": (
            "🧠 LSTM (Long Short-Term Memory)\n\n"
            "LSTM is a special type of RNN designed to remember long-term dependencies "
            "by using a gating mechanism to control what information to keep or forget.\n\n"
            "LSTM has 3 gates:\n\n"
            "1. Forget Gate\n"
            "   → Decides what information to DISCARD from cell state\n"
            "   → Output: 0 (forget) to 1 (keep)\n\n"
            "2. Input Gate\n"
            "   → Decides what NEW information to ADD to cell state\n\n"
            "3. Output Gate\n"
            "   → Decides what to OUTPUT from the cell state\n\n"
            "Cell State: The 'memory highway' that runs through the entire sequence.\n\n"
            "Why better than vanilla RNN?\n"
            "  → Can remember information from hundreds of steps ago\n"
            "  → Solves the vanishing gradient problem\n\n"
            "Applications:\n"
            "  Text generation, machine translation, speech recognition, music generation"
        )
    },

    "transformers": {
        "keywords": ["transformer", "transformers", "attention mechanism", "self attention",
                     "bert", "gpt", "attention"],
        "response": (
            "⚡ Transformers\n\n"
            "Transformers are a revolutionary deep learning architecture introduced in the "
            "2017 paper 'Attention Is All You Need' (Google Brain).\n\n"
            "Key innovation: Self-Attention mechanism\n"
            "  → Every word in a sentence can directly 'attend' to every other word\n"
            "  → No recurrence needed — processes entire sequence in parallel\n\n"
            "Core components:\n"
            "  • Multi-Head Self-Attention — captures different types of relationships\n"
            "  • Positional Encoding — injects position information (no recurrence)\n"
            "  • Feed-Forward Networks — processes each position independently\n"
            "  • Encoder-Decoder architecture (for translation)\n\n"
            "Famous transformer models:\n"
            "  • BERT (Google) — bidirectional understanding of text\n"
            "  • GPT (OpenAI) — text generation\n"
            "  • T5, XLNet, RoBERTa — various NLP tasks\n"
            "  • Vision Transformer (ViT) — images\n\n"
            "Transformers power ChatGPT, Gemini, Claude, and most modern AI systems."
        )
    },

    "backpropagation": {
        "keywords": ["backpropagation", "backprop", "back propagation"],
        "response": (
            "🔙 Backpropagation\n\n"
            "Backpropagation is the algorithm used to train neural networks.\n"
            "It calculates how much each weight contributed to the error and "
            "adjusts weights to reduce that error.\n\n"
            "Process:\n"
            "  1. Forward Pass\n"
            "     → Input flows through the network, producing a prediction.\n\n"
            "  2. Calculate Loss\n"
            "     → Compare prediction to actual label using a loss function.\n\n"
            "  3. Backward Pass (Backpropagation)\n"
            "     → Using chain rule of calculus, compute gradient of loss\n"
            "        with respect to each weight.\n\n"
            "  4. Update Weights\n"
            "     → Gradient descent: w = w - α × ∂L/∂w\n"
            "     → α (alpha) = learning rate\n\n"
            "  5. Repeat for all training examples until loss converges.\n\n"
            "Key concept: Chain Rule\n"
            "  The gradient flows backward layer by layer using the chain rule of calculus."
        )
    },

    "gradient_descent": {
        "keywords": ["gradient descent", "sgd", "stochastic gradient descent",
                     "adam optimizer", "optimizer", "optimizers"],
        "response": (
            "📉 Gradient Descent\n\n"
            "Gradient descent is the optimization algorithm used to minimize the loss function "
            "by iteratively moving weights in the direction that reduces error.\n\n"
            "Intuition: Imagine standing on a hilly terrain (loss surface).\n"
            "You want to reach the lowest point (minimum loss).\n"
            "You take steps downhill — gradient descent guides those steps.\n\n"
            "Update rule: w = w - α × ∂L/∂w\n"
            "  • w = weight\n"
            "  • α = learning rate (step size)\n"
            "  • ∂L/∂w = gradient of loss w.r.t. weight\n\n"
            "Variants:\n"
            "  • Batch GD — uses all training data per update (slow, stable)\n"
            "  • Stochastic GD (SGD) — uses 1 sample per update (fast, noisy)\n"
            "  • Mini-batch GD — uses small batches (best of both worlds)\n\n"
            "Advanced optimizers:\n"
            "  • Momentum — accelerates in consistent directions\n"
            "  • Adam — adaptive learning rates, widely used\n"
            "  • RMSprop — adaptive learning rates for RNNs"
        )
    },

    "epoch_batch": {
        "keywords": ["epoch", "batch size", "iteration", "epochs", "batch"],
        "response": (
            "🔢 Epoch, Batch Size, and Iterations\n\n"
            "Epoch:\n"
            "  → One complete pass through the entire training dataset.\n"
            "  → Example: 1000 training samples = 1 epoch when all 1000 are seen.\n"
            "  → Training typically runs for many epochs (10, 50, 100, etc.)\n\n"
            "Batch Size:\n"
            "  → Number of training samples used in one weight update step.\n"
            "  → Small batch: noisy but escapes local minima; uses less memory.\n"
            "  → Large batch: stable updates; needs more memory.\n"
            "  → Common values: 32, 64, 128\n\n"
            "Iteration:\n"
            "  → One weight update step.\n"
            "  → Iterations per epoch = Training samples / Batch size\n\n"
            "Example:\n"
            "  1000 samples, batch size = 100\n"
            "  → 10 iterations per epoch\n"
            "  → After 5 epochs: 50 total iterations"
        )
    },

    "learning_rate": {
        "keywords": ["learning rate", "lr", "learning rate tuning", "learning rate decay"],
        "response": (
            "🎚️ Learning Rate\n\n"
            "Learning rate (α) controls how large of a step gradient descent takes "
            "in each iteration when updating weights.\n\n"
            "Effect of learning rate:\n"
            "  Too HIGH: Steps are too big → overshoots minimum → loss oscillates or diverges\n"
            "  Too LOW: Steps are too small → learns very slowly; may get stuck\n"
            "  Just Right: Converges smoothly to minimum loss\n\n"
            "Common values: 0.001, 0.01, 0.1\n\n"
            "Techniques:\n"
            "  • Learning Rate Decay — decrease LR over time for fine-tuning\n"
            "  • Cyclical LR — oscillate between min and max LR\n"
            "  • Warm-up — start small, increase, then decrease\n\n"
            "Rule of thumb: Start with 0.001 (Adam optimizer) or 0.01 (SGD).\n\n"
            "Finding the best LR: Use a learning rate finder (plot loss vs LR)."
        )
    },

    "gru": {
        "keywords": ["gru", "gated recurrent unit"],
        "response": (
            "🧩 GRU (Gated Recurrent Unit)\n\n"
            "GRU is a simplified version of LSTM with fewer parameters, "
            "but often similar performance.\n\n"
            "GRU has 2 gates (vs LSTM's 3):\n"
            "  1. Update Gate — controls how much past information to carry forward\n"
            "  2. Reset Gate — controls how much past information to forget\n\n"
            "Advantages over LSTM:\n"
            "  • Fewer parameters → faster training\n"
            "  • Less memory required\n"
            "  • Often performs comparably to LSTM\n\n"
            "When to use GRU vs LSTM:\n"
            "  • GRU: smaller datasets, speed is important\n"
            "  • LSTM: complex tasks where long-term dependencies are crucial\n\n"
            "Applications: Same as LSTM — text generation, time series, speech."
        )
    },

    "perceptron": {
        "keywords": ["perceptron", "single layer perceptron", "multi layer perceptron", "mlp"],
        "response": (
            "🔵 Perceptron\n\n"
            "The perceptron is the simplest neural network unit — a single neuron model "
            "invented by Frank Rosenblatt in 1958.\n\n"
            "How it works:\n"
            "  1. Takes multiple inputs: x₁, x₂, ..., xₙ\n"
            "  2. Each input has a weight: w₁, w₂, ..., wₙ\n"
            "  3. Computes weighted sum: z = Σ(wᵢxᵢ) + bias\n"
            "  4. Applies step function: output = 1 if z > 0 else 0\n\n"
            "Limitation: Can only solve linearly separable problems.\n"
            "Example: Can learn AND, OR — but NOT XOR.\n\n"
            "Multi-Layer Perceptron (MLP):\n"
            "  → Multiple perceptrons in multiple layers\n"
            "  → Uses non-linear activation functions\n"
            "  → Can solve non-linear problems\n"
            "  → This is what we now call a 'neural network'"
        )
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# ML ALGORITHMS
# ─────────────────────────────────────────────────────────────────────────────
ALGORITHMS = {

    "linear_regression": {
        "keywords": ["linear regression", "linear reg"],
        "advantages": (
            "✅ Linear Regression Advantages:\n"
            "  • Simple to understand and implement\n"
            "  • Computationally inexpensive\n"
            "  • Works well for linearly related data\n"
            "  • Interpretable — coefficients show feature importance\n"
            "  • No hyperparameter tuning needed (basic version)"
        ),
        "disadvantages": (
            "❌ Linear Regression Disadvantages:\n"
            "  • Assumes a linear relationship (real data is often non-linear)\n"
            "  • Sensitive to outliers\n"
            "  • Assumes features are independent (no multicollinearity)\n"
            "  • Cannot model complex patterns"
        ),
        "response": (
            "📈 Linear Regression\n\n"
            "Linear Regression is the most basic supervised ML algorithm used to "
            "predict a continuous numerical output.\n\n"
            "Core idea: Fit the best straight line through data points.\n"
            "Equation: y = mx + b (or y = w₁x₁ + w₂x₂ + ... + b)\n\n"
            "Working Principle:\n"
            "  1. Start with random weights (m, b)\n"
            "  2. Make predictions for training data\n"
            "  3. Calculate loss (Mean Squared Error)\n"
            "  4. Use gradient descent to update weights to reduce loss\n"
            "  5. Repeat until loss converges\n\n"
            "Advantages:\n"
            "  • Simple to understand and implement\n"
            "  • Computationally fast\n"
            "  • Interpretable coefficients\n\n"
            "Disadvantages:\n"
            "  • Assumes linear relationship\n"
            "  • Sensitive to outliers\n"
            "  • Cannot model complex non-linear patterns\n\n"
            "Applications:\n"
            "  House price prediction, sales forecasting, temperature prediction, risk assessment\n\n"
            "Example: Predicting house price based on area:\n"
            "  price = 5000 × area + 20000"
        )
    },

    "logistic_regression": {
        "keywords": ["logistic regression", "logistic reg", "logit"],
        "advantages": (
            "✅ Logistic Regression Advantages:\n"
            "  • Simple and interpretable\n"
            "  • Outputs probability scores (0 to 1)\n"
            "  • Fast to train\n"
            "  • Good baseline classifier\n"
            "  • Works well on linearly separable data"
        ),
        "disadvantages": (
            "❌ Logistic Regression Disadvantages:\n"
            "  • Assumes linear decision boundary\n"
            "  • Not effective on non-linear data\n"
            "  • Sensitive to outliers and irrelevant features\n"
            "  • Cannot handle many features without regularization"
        ),
        "response": (
            "📊 Logistic Regression\n\n"
            "Despite the name, Logistic Regression is used for CLASSIFICATION — "
            "it predicts the probability of a class label.\n\n"
            "Core idea: Apply a sigmoid function to linear regression output\n"
            "to squash output between 0 and 1 (probability).\n\n"
            "Formula: P(y=1) = 1 / (1 + e^-(w·x + b))\n\n"
            "Decision rule: If P > 0.5 → Class 1; else → Class 0\n\n"
            "Advantages:\n"
            "  • Simple and interpretable\n"
            "  • Outputs probabilities\n"
            "  • Fast to train\n"
            "  • Good baseline for classification\n\n"
            "Disadvantages:\n"
            "  • Assumes linear decision boundary\n"
            "  • Not effective on non-linear data\n\n"
            "Applications:\n"
            "  Spam detection, credit risk scoring, medical diagnosis, churn prediction"
        )
    },

    "decision_tree": {
        "keywords": ["decision tree", "decision trees", "cart", "id3", "c4.5"],
        "advantages": (
            "✅ Decision Tree Advantages:\n"
            "  • Easy to understand and visualize (white-box model)\n"
            "  • Handles both numerical and categorical data\n"
            "  • Requires little data preprocessing\n"
            "  • Can be used for classification and regression\n"
            "  • Feature importance is built-in"
        ),
        "disadvantages": (
            "❌ Decision Tree Disadvantages:\n"
            "  • Prone to overfitting (can grow very deep)\n"
            "  • Unstable — small data changes can create different trees\n"
            "  • Biased toward features with more levels\n"
            "  • Not great with linear relationships"
        ),
        "response": (
            "🌳 Decision Tree\n\n"
            "A Decision Tree is a flowchart-like structure where each node tests a feature, "
            "branches represent outcomes, and leaves give predictions.\n\n"
            "Working Principle:\n"
            "  1. Start at the root with all training data\n"
            "  2. Choose the feature that best splits the data (highest Information Gain / lowest Gini)\n"
            "  3. Split data into branches based on that feature\n"
            "  4. Repeat recursively for each branch\n"
            "  5. Stop when leaves are pure or stopping criteria met\n\n"
            "Split criteria:\n"
            "  • Gini Impurity — measures class mixing (used in CART)\n"
            "  • Information Gain / Entropy (used in ID3, C4.5)\n\n"
            "Advantages:\n"
            "  • Easy to visualize and explain\n"
            "  • Handles numerical and categorical data\n\n"
            "Disadvantages:\n"
            "  • Prone to overfitting\n"
            "  • Unstable — sensitive to data changes\n\n"
            "Applications:\n"
            "  Customer churn, medical diagnosis, loan approval, fraud detection"
        )
    },

    "random_forest": {
        "keywords": ["random forest", "random forests", "rf", "ensemble"],
        "advantages": (
            "✅ Random Forest Advantages:\n"
            "  • Reduces overfitting compared to single decision trees\n"
            "  • High accuracy on many real-world problems\n"
            "  • Handles missing values\n"
            "  • Works well with high-dimensional data\n"
            "  • Provides feature importance scores"
        ),
        "disadvantages": (
            "❌ Random Forest Disadvantages:\n"
            "  • Harder to interpret than a single decision tree\n"
            "  • Computationally expensive for large datasets\n"
            "  • Slow predictions for large forests\n"
            "  • Not ideal for very sparse data"
        ),
        "response": (
            "🌲🌲🌲 Random Forest\n\n"
            "Random Forest is an ensemble method that builds many decision trees "
            "and combines their predictions (majority vote for classification, "
            "average for regression).\n\n"
            "Why 'Random'? Two levels of randomness:\n"
            "  1. Each tree is trained on a random bootstrap sample of the data.\n"
            "  2. Each split considers only a random subset of features.\n\n"
            "Working Principle:\n"
            "  1. Create N random samples (with replacement) from training data\n"
            "  2. Train N decision trees, each on a different sample\n"
            "  3. At each split, consider only √(total features) features\n"
            "  4. Prediction = majority vote / average of all trees\n\n"
            "Advantages:\n"
            "  • Much less overfitting than single trees\n"
            "  • High accuracy\n"
            "  • Handles missing values\n\n"
            "Applications:\n"
            "  Fraud detection, stock market analysis, medical diagnosis, image classification"
        )
    },

    "naive_bayes": {
        "keywords": ["naive bayes", "naive bayes classifier", "bayes theorem", "bayesian classifier"],
        "advantages": (
            "✅ Naive Bayes Advantages:\n"
            "  • Very fast to train and predict\n"
            "  • Works well with small datasets\n"
            "  • Excellent for text classification\n"
            "  • Handles high-dimensional data well\n"
            "  • Probabilistic output"
        ),
        "disadvantages": (
            "❌ Naive Bayes Disadvantages:\n"
            "  • Assumes feature independence (rarely true in practice)\n"
            "  • Poor with feature correlations\n"
            "  • Probability estimates may be inaccurate\n"
            "  • Zero frequency problem (mitigated with Laplace smoothing)"
        ),
        "response": (
            "📋 Naive Bayes\n\n"
            "Naive Bayes is a probabilistic classifier based on Bayes' Theorem.\n"
            "It's called 'naive' because it assumes all features are INDEPENDENT of each other.\n\n"
            "Bayes' Theorem:\n"
            "  P(class | features) ∝ P(features | class) × P(class)\n\n"
            "Working Principle:\n"
            "  1. Calculate prior probability for each class P(class)\n"
            "  2. Calculate likelihood P(feature | class) for each feature\n"
            "  3. Multiply them (using independence assumption)\n"
            "  4. Choose the class with highest posterior probability\n\n"
            "Types:\n"
            "  • Gaussian NB — for continuous features\n"
            "  • Multinomial NB — for word counts (text)\n"
            "  • Bernoulli NB — for binary features\n\n"
            "Applications:\n"
            "  Spam filtering, news categorization, sentiment analysis, medical diagnosis"
        )
    },

    "knn": {
        "keywords": ["knn", "k nearest neighbors", "k-nearest neighbors", "nearest neighbor"],
        "advantages": (
            "✅ KNN Advantages:\n"
            "  • Simple to understand and implement\n"
            "  • No training phase (lazy learner)\n"
            "  • Naturally handles multi-class classification\n"
            "  • Adapts to training data changes easily\n"
            "  • Non-parametric — no assumptions about data distribution"
        ),
        "disadvantages": (
            "❌ KNN Disadvantages:\n"
            "  • Slow at prediction time (computes distance to all training points)\n"
            "  • High memory usage (stores all training data)\n"
            "  • Sensitive to irrelevant features\n"
            "  • Sensitive to feature scaling (must normalize)\n"
            "  • Poor performance in high dimensions (curse of dimensionality)"
        ),
        "response": (
            "👥 K-Nearest Neighbors (KNN)\n\n"
            "KNN is a simple, instance-based learning algorithm.\n"
            "It classifies a new point by looking at its K nearest neighbors "
            "in the training data and taking a majority vote.\n\n"
            "Working Principle:\n"
            "  1. Store all training data\n"
            "  2. For a new point:\n"
            "     a. Calculate distance to all training points\n"
            "     b. Find the K nearest neighbors\n"
            "     c. Classification: majority class wins\n"
            "     d. Regression: average of K neighbors\n\n"
            "Distance metrics:\n"
            "  • Euclidean distance (most common)\n"
            "  • Manhattan distance\n"
            "  • Minkowski distance\n\n"
            "Choosing K:\n"
            "  Small K → more complex boundary, overfitting\n"
            "  Large K → smoother boundary, underfitting\n"
            "  Common: K = √(n) where n = number of training samples\n\n"
            "Applications:\n"
            "  Recommendation systems, image recognition, anomaly detection"
        )
    },

    "kmeans": {
        "keywords": ["k-means", "kmeans", "k means clustering", "kmeans clustering"],
        "advantages": (
            "✅ K-Means Advantages:\n"
            "  • Simple and fast for large datasets\n"
            "  • Scales well to large data\n"
            "  • Easy to implement\n"
            "  • Works well when clusters are round and well-separated"
        ),
        "disadvantages": (
            "❌ K-Means Disadvantages:\n"
            "  • Must specify K in advance\n"
            "  • Sensitive to initial centroid placement\n"
            "  • Assumes spherical clusters of similar size\n"
            "  • Sensitive to outliers\n"
            "  • Doesn't work well with non-convex shapes"
        ),
        "response": (
            "⚙️ K-Means Clustering\n\n"
            "K-Means is an unsupervised algorithm that partitions data into K clusters.\n"
            "Data points in the same cluster are more similar to each other "
            "than to points in other clusters.\n\n"
            "Working Principle (Lloyd's Algorithm):\n"
            "  1. Randomly initialize K centroids\n"
            "  2. Assign each point to the nearest centroid (using Euclidean distance)\n"
            "  3. Recalculate centroid as the mean of all assigned points\n"
            "  4. Repeat steps 2-3 until centroids stop moving\n\n"
            "Finding optimal K: The Elbow Method\n"
            "  → Plot inertia (sum of squared distances) vs K\n"
            "  → Choose K where curve bends ('elbow' point)\n\n"
            "Applications:\n"
            "  Customer segmentation, image compression, document clustering,\n"
            "  anomaly detection, market research"
        )
    },

    "svm": {
        "keywords": ["svm", "support vector machine", "support vector machines", "support vector"],
        "advantages": (
            "✅ SVM Advantages:\n"
            "  • Works well in high-dimensional spaces\n"
            "  • Effective with small datasets\n"
            "  • Memory efficient (uses only support vectors)\n"
            "  • Versatile with different kernels\n"
            "  • Robust to outliers (maximum margin boundary)"
        ),
        "disadvantages": (
            "❌ SVM Disadvantages:\n"
            "  • Slow on large datasets\n"
            "  • Sensitive to feature scaling\n"
            "  • Difficult to tune hyperparameters (C, gamma, kernel)\n"
            "  • Does not directly give probability estimates\n"
            "  • Hard to interpret ('black box')"
        ),
        "response": (
            "⚡ Support Vector Machine (SVM)\n\n"
            "SVM is a powerful classification algorithm that finds the optimal "
            "hyperplane that maximally separates classes.\n\n"
            "Core Idea: Find the decision boundary that maximizes the MARGIN "
            "(distance between boundary and nearest data points from each class).\n\n"
            "Key concepts:\n"
            "  • Support Vectors — data points closest to the boundary (define the margin)\n"
            "  • Hyperplane — the decision boundary\n"
            "  • Margin — distance between hyperplane and support vectors (maximize this!)\n\n"
            "Kernels (for non-linear data):\n"
            "  • Linear kernel — for linearly separable data\n"
            "  • RBF (Gaussian) kernel — maps data to higher dimension\n"
            "  • Polynomial kernel\n"
            "  • Sigmoid kernel\n\n"
            "Applications:\n"
            "  Text classification, bioinformatics, face detection, image classification, stock analysis"
        )
    },

    "gradient_boosting": {
        "keywords": ["gradient boosting", "gbm", "gradient boosted", "boosting"],
        "advantages": (
            "✅ Gradient Boosting Advantages:\n"
            "  • Very high accuracy\n"
            "  • Handles mixed data types\n"
            "  • Built-in feature importance\n"
            "  • Flexible loss functions\n"
            "  • Often wins data science competitions"
        ),
        "disadvantages": (
            "❌ Gradient Boosting Disadvantages:\n"
            "  • Computationally expensive to train\n"
            "  • Many hyperparameters to tune\n"
            "  • Prone to overfitting without regularization\n"
            "  • Slower than Random Forest"
        ),
        "response": (
            "🚀 Gradient Boosting\n\n"
            "Gradient Boosting is an ensemble technique that builds trees SEQUENTIALLY — "
            "each new tree tries to correct the errors of the previous ones.\n\n"
            "Core idea: Fit each tree to the RESIDUAL ERRORS of the previous ensemble.\n\n"
            "Working Principle:\n"
            "  1. Start with a simple model (e.g., predict the mean)\n"
            "  2. Calculate residuals (actual - predicted)\n"
            "  3. Train a new tree to predict those residuals\n"
            "  4. Add the tree to the ensemble with a learning rate\n"
            "  5. Repeat until desired number of trees\n\n"
            "Difference from Random Forest:\n"
            "  • Random Forest: trees in parallel, independent\n"
            "  • Gradient Boosting: trees in sequence, each corrects previous\n\n"
            "Applications:\n"
            "  Ranking, fraud detection, click-through rate prediction, regression tasks"
        )
    },

    "xgboost": {
        "keywords": ["xgboost", "xgb", "extreme gradient boosting"],
        "advantages": (
            "✅ XGBoost Advantages:\n"
            "  • Very fast due to parallel processing\n"
            "  • Handles missing values natively\n"
            "  • Built-in regularization (L1, L2)\n"
            "  • High accuracy — frequent competition winner\n"
            "  • Supports custom objectives"
        ),
        "disadvantages": (
            "❌ XGBoost Disadvantages:\n"
            "  • Many hyperparameters to tune\n"
            "  • Complex to interpret\n"
            "  • Can overfit on small datasets\n"
            "  • Requires significant memory for large datasets"
        ),
        "response": (
            "⚡ XGBoost (Extreme Gradient Boosting)\n\n"
            "XGBoost is an optimized, scalable implementation of gradient boosting "
            "developed by Tianqi Chen. It's one of the most popular ML algorithms "
            "for structured/tabular data.\n\n"
            "What makes XGBoost special:\n"
            "  • Regularization (L1 + L2) — reduces overfitting\n"
            "  • Parallel processing — faster than traditional GBM\n"
            "  • Handles missing values natively\n"
            "  • Tree pruning — prunes weak branches\n"
            "  • Cross-validation built in\n\n"
            "Key hyperparameters:\n"
            "  • n_estimators — number of trees\n"
            "  • max_depth — tree depth\n"
            "  • learning_rate — shrinkage\n"
            "  • subsample — row sampling fraction\n"
            "  • colsample_bytree — column sampling fraction\n\n"
            "Applications:\n"
            "  Kaggle competitions, fraud detection, ranking, click prediction"
        )
    },

    "adaboost": {
        "keywords": ["adaboost", "adaptive boosting", "ada boost"],
        "advantages": (
            "✅ AdaBoost Advantages:\n"
            "  • Simple to implement\n"
            "  • Less prone to overfitting than individual models\n"
            "  • Works with weak learners\n"
            "  • Interpretable when using decision stumps"
        ),
        "disadvantages": (
            "❌ AdaBoost Disadvantages:\n"
            "  • Sensitive to noisy data and outliers\n"
            "  • Slower than bagging methods\n"
            "  • Requires careful tuning of number of estimators"
        ),
        "response": (
            "🔧 AdaBoost (Adaptive Boosting)\n\n"
            "AdaBoost is one of the first boosting algorithms. It builds a strong "
            "classifier by combining many 'weak learners' (typically decision stumps — "
            "single-split trees).\n\n"
            "Core Idea: Focus on mistakes! Misclassified samples get higher weight "
            "in the next iteration.\n\n"
            "Working Principle:\n"
            "  1. Train first weak learner on equally-weighted data\n"
            "  2. Increase weight of misclassified samples\n"
            "  3. Train next weak learner emphasizing those samples\n"
            "  4. Repeat for T iterations\n"
            "  5. Final prediction = weighted vote of all weak learners\n\n"
            "Difference from Gradient Boosting:\n"
            "  • AdaBoost adjusts sample weights\n"
            "  • Gradient Boosting fits on residual errors\n\n"
            "Applications:\n"
            "  Face detection (Viola-Jones), binary classification"
        )
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# DATA SCIENCE
# ─────────────────────────────────────────────────────────────────────────────
DATA_SCIENCE = {

    "dataset": {
        "keywords": ["dataset", "data set", "what is a dataset"],
        "response": (
            "📦 Dataset\n\n"
            "A dataset is a structured collection of data used for training, "
            "testing, and validating ML models.\n\n"
            "Structure: Typically a table where:\n"
            "  • Rows = samples / instances / data points\n"
            "  • Columns = features / attributes / variables\n\n"
            "Types of datasets:\n"
            "  • Tabular (CSV, Excel) — structured rows and columns\n"
            "  • Image datasets (ImageNet, CIFAR-10)\n"
            "  • Text datasets (IMDB reviews, Wikipedia)\n"
            "  • Time series (stock prices, sensor readings)\n\n"
            "Popular open datasets:\n"
            "  • Iris — flower species classification\n"
            "  • MNIST — handwritten digit recognition\n"
            "  • Boston Housing — house price regression\n"
            "  • Titanic — survival classification\n"
            "  • CIFAR-10 — image classification"
        )
    },

    "data_cleaning": {
        "keywords": ["data cleaning", "data preprocessing", "preprocessing", "data wrangling",
                     "clean data"],
        "response": (
            "🧹 Data Cleaning (Data Preprocessing)\n\n"
            "Data cleaning is the process of preparing raw data for modeling by "
            "fixing or removing problems that would reduce model quality.\n\n"
            "Common steps:\n\n"
            "1. Handle Missing Values\n"
            "   → Drop rows/columns or impute (fill with mean, median, mode)\n\n"
            "2. Handle Outliers\n"
            "   → Remove extreme values or cap at percentile thresholds\n\n"
            "3. Fix Inconsistent Data\n"
            "   → Standardize formatting (e.g., 'US', 'USA', 'United States' → 'US')\n\n"
            "4. Remove Duplicates\n"
            "   → Eliminate repeated rows\n\n"
            "5. Fix Data Types\n"
            "   → Ensure dates are datetime, categories are category type, etc.\n\n"
            "6. Encode Categorical Variables\n"
            "   → Convert text categories to numbers\n\n"
            "7. Scale Numerical Features\n"
            "   → Normalize or standardize for algorithms sensitive to scale\n\n"
            "Rule of thumb: Data scientists spend ~60-80% of their time on data cleaning."
        )
    },

    "missing_values": {
        "keywords": ["missing values", "null values", "nan", "missing data", "imputation"],
        "response": (
            "❓ Missing Values\n\n"
            "Missing values occur when data is absent for some feature in a sample.\n"
            "Most ML algorithms cannot handle missing data directly.\n\n"
            "Types of missingness:\n"
            "  • MCAR — Missing Completely At Random (sensor failure)\n"
            "  • MAR — Missing At Random (older patients less likely to report)\n"
            "  • MNAR — Missing Not At Random (rich people don't report income)\n\n"
            "Strategies:\n\n"
            "1. Remove (Drop)\n"
            "   → Drop rows or columns with too many missing values\n"
            "   → Risk: lose important data\n\n"
            "2. Imputation\n"
            "   → Mean/Median imputation: fill with average value\n"
            "   → Mode imputation: for categorical data\n"
            "   → KNN imputation: use nearest neighbors to fill\n"
            "   → Forward/backward fill: for time series\n\n"
            "3. Prediction\n"
            "   → Train a model to predict missing values\n\n"
            "In Pandas: df.isnull().sum() → shows missing count per column"
        )
    },

    "normalization_standardization": {
        "keywords": ["normalization", "standardization", "feature scaling", "min max scaling",
                     "z score", "normalize", "standardize"],
        "response": (
            "📐 Normalization vs Standardization\n\n"
            "Both are feature scaling techniques to bring features to a comparable scale.\n"
            "Needed for distance-based algorithms (KNN, SVM) and gradient-based (neural nets).\n\n"
            "Normalization (Min-Max Scaling):\n"
            "  Formula: x_scaled = (x - x_min) / (x_max - x_min)\n"
            "  Range: [0, 1]\n"
            "  Use when: You know the min/max, no outliers.\n"
            "  Example: pixel values (0-255) → scaled to (0-1)\n\n"
            "Standardization (Z-Score):\n"
            "  Formula: x_scaled = (x - μ) / σ  (mean=0, std=1)\n"
            "  Range: unbounded (centered at 0)\n"
            "  Use when: Data has outliers or follows Gaussian distribution.\n"
            "  More robust than min-max for outliers.\n\n"
            "Quick rule:\n"
            "  Known range, no outliers → Normalization\n"
            "  Unknown range or outliers → Standardization\n"
            "  Neural networks / deep learning → Either works; standardization often preferred"
        )
    },

    "outliers": {
        "keywords": ["outlier", "outliers", "anomaly detection", "remove outliers"],
        "response": (
            "📊 Outliers\n\n"
            "Outliers are data points that differ significantly from other observations.\n"
            "They can distort statistical measures and degrade model performance.\n\n"
            "Types:\n"
            "  • Point outliers — a single abnormal value\n"
            "  • Contextual outliers — abnormal in context (35°C in winter)\n"
            "  • Collective outliers — a group of abnormal values\n\n"
            "Detection methods:\n"
            "  • Z-Score: flag points where |z| > 3\n"
            "  • IQR Method: flag points below Q1-1.5×IQR or above Q3+1.5×IQR\n"
            "  • Box plots: visual detection\n"
            "  • Isolation Forest, DBSCAN: ML-based detection\n\n"
            "Handling outliers:\n"
            "  • Remove them (if due to error)\n"
            "  • Cap them (winsorization)\n"
            "  • Transform data (log transform)\n"
            "  • Keep them (if genuine and important)\n\n"
            "Important: Not all outliers are errors! They may contain valuable information."
        )
    },

    "encoding": {
        "keywords": ["encoding", "one hot encoding", "label encoding", "ordinal encoding",
                     "categorical encoding", "encode"],
        "response": (
            "🔢 Categorical Encoding\n\n"
            "ML algorithms require numerical inputs, so categorical text data "
            "must be converted to numbers.\n\n"
            "Common encoding methods:\n\n"
            "1. Label Encoding\n"
            "   → Assigns integers: [Red, Green, Blue] → [0, 1, 2]\n"
            "   → Problem: Implies order (Blue > Green > Red) — wrong for nominal data!\n"
            "   → Use for: ordinal data (S < M < L < XL)\n\n"
            "2. One-Hot Encoding\n"
            "   → Creates binary column for each category\n"
            "   → Red → [1, 0, 0]; Green → [0, 1, 0]; Blue → [0, 0, 1]\n"
            "   → Use for: nominal data with no order\n"
            "   → Problem: High cardinality → many columns\n\n"
            "3. Ordinal Encoding\n"
            "   → Like label encoding but respects meaningful order\n"
            "   → Low=1, Medium=2, High=3\n\n"
            "4. Target Encoding\n"
            "   → Replace category with mean of target variable\n"
            "   → Risk: Data leakage if not done carefully"
        )
    },

    "feature_selection": {
        "keywords": ["feature selection", "select features", "dimensionality reduction",
                     "pca", "principal component"],
        "response": (
            "🎯 Feature Selection & Dimensionality Reduction\n\n"
            "Feature selection reduces the number of input features to improve\n"
            "model performance, reduce overfitting, and speed up training.\n\n"
            "Why reduce features?\n"
            "  • Curse of dimensionality — more features → more data needed\n"
            "  • Irrelevant features add noise\n"
            "  • Speeds up training\n"
            "  • Easier to visualize\n\n"
            "Feature Selection methods:\n"
            "  • Filter methods — correlation, chi-square test, mutual information\n"
            "  • Wrapper methods — recursive feature elimination (RFE)\n"
            "  • Embedded methods — LASSO, Ridge, feature importance from trees\n\n"
            "Dimensionality Reduction:\n"
            "  • PCA (Principal Component Analysis) — linear transformation\n"
            "    Creates new features (principal components) that capture maximum variance\n"
            "  • t-SNE — for visualization (2D/3D)\n"
            "  • Autoencoders — neural network-based compression\n\n"
            "Rule: Start with all features, then systematically remove the least useful."
        )
    },

    "data_visualization": {
        "keywords": ["data visualization", "visualize data", "data viz", "plotting", "charts",
                     "graphs", "eda", "exploratory data analysis"],
        "response": (
            "📊 Data Visualization\n\n"
            "Data visualization is the graphical representation of data to discover "
            "patterns, trends, and outliers.\n\n"
            "Common chart types and when to use them:\n\n"
            "  • Histogram — distribution of a single variable\n"
            "  • Box Plot — distribution + outliers\n"
            "  • Scatter Plot — relationship between two variables\n"
            "  • Line Chart — trends over time\n"
            "  • Bar Chart — comparing categories\n"
            "  • Heatmap — correlation matrix\n"
            "  • Pair Plot — scatter plots for all feature pairs\n\n"
            "Python visualization libraries:\n"
            "  • Matplotlib — base plotting library\n"
            "  • Seaborn — statistical plots, built on Matplotlib\n"
            "  • Plotly — interactive plots\n"
            "  • Pandas .plot() — quick built-in plots\n\n"
            "EDA (Exploratory Data Analysis):\n"
            "  The practice of using visualizations and statistics to understand\n"
            "  a dataset before building ML models."
        )
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# PYTHON LIBRARIES
# ─────────────────────────────────────────────────────────────────────────────
PYTHON_LIBRARIES = {

    "numpy": {
        "keywords": ["numpy", "np", "numerical python", "array operations"],
        "response": (
            "🔢 NumPy\n\n"
            "NumPy (Numerical Python) is the fundamental library for numerical computation in Python.\n\n"
            "Key features:\n"
            "  • N-dimensional arrays (ndarray) — the core data structure\n"
            "  • Vectorized operations — mathematical operations without loops\n"
            "  • Broadcasting — operations on arrays of different shapes\n"
            "  • Linear algebra, Fourier transforms, random number generation\n\n"
            "Why NumPy?\n"
            "  → 50-100x faster than Python lists for numerical operations\n"
            "  → Memory efficient\n"
            "  → Base for Pandas, Scikit-learn, TensorFlow\n\n"
            "Quick example:\n"
            "  import numpy as np\n"
            "  a = np.array([1, 2, 3])\n"
            "  b = np.array([4, 5, 6])\n"
            "  print(a + b)       # [5, 7, 9] — element-wise\n"
            "  print(a.mean())    # 2.0\n"
            "  print(a @ b)       # 32 — dot product"
        )
    },

    "pandas": {
        "keywords": ["pandas", "dataframe", "pd", "data manipulation", "data analysis pandas"],
        "response": (
            "🐼 Pandas\n\n"
            "Pandas is the most popular Python library for data manipulation and analysis.\n\n"
            "Core data structures:\n"
            "  • Series — 1D labeled array (like a column)\n"
            "  • DataFrame — 2D labeled table (like an Excel sheet)\n\n"
            "Key operations:\n"
            "  • Load data: pd.read_csv(), pd.read_excel()\n"
            "  • Explore: df.head(), df.info(), df.describe()\n"
            "  • Select: df['column'], df.loc[], df.iloc[]\n"
            "  • Filter: df[df['age'] > 18]\n"
            "  • Group: df.groupby('category').mean()\n"
            "  • Merge: pd.merge(df1, df2, on='id')\n"
            "  • Handle missing: df.dropna(), df.fillna()\n\n"
            "Quick example:\n"
            "  import pandas as pd\n"
            "  df = pd.read_csv('data.csv')\n"
            "  print(df.shape)                    # (rows, cols)\n"
            "  print(df['age'].mean())             # average age\n"
            "  df = df.dropna()                   # remove missing"
        )
    },

    "matplotlib": {
        "keywords": ["matplotlib", "plt", "matplotlib pyplot", "plotting python"],
        "response": (
            "📊 Matplotlib\n\n"
            "Matplotlib is Python's foundational plotting library for creating static, "
            "interactive, and animated visualizations.\n\n"
            "Core module: matplotlib.pyplot (imported as plt)\n\n"
            "Common plots:\n"
            "  • plt.plot() — line chart\n"
            "  • plt.scatter() — scatter plot\n"
            "  • plt.bar() — bar chart\n"
            "  • plt.hist() — histogram\n"
            "  • plt.pie() — pie chart\n"
            "  • plt.imshow() — display images\n\n"
            "Quick example:\n"
            "  import matplotlib.pyplot as plt\n"
            "  x = [1, 2, 3, 4, 5]\n"
            "  y = [2, 4, 6, 8, 10]\n"
            "  plt.plot(x, y, color='blue', label='y=2x')\n"
            "  plt.xlabel('X')\n"
            "  plt.ylabel('Y')\n"
            "  plt.title('Simple Line Plot')\n"
            "  plt.legend()\n"
            "  plt.show()"
        )
    },

    "sklearn": {
        "keywords": ["scikit-learn", "sklearn", "scikit learn"],
        "response": (
            "🤖 Scikit-learn (sklearn)\n\n"
            "Scikit-learn is the most widely used Python library for classical ML algorithms.\n\n"
            "What it provides:\n"
            "  • Classification: LogisticRegression, SVC, RandomForestClassifier\n"
            "  • Regression: LinearRegression, Ridge, SVR\n"
            "  • Clustering: KMeans, DBSCAN\n"
            "  • Preprocessing: StandardScaler, LabelEncoder\n"
            "  • Model evaluation: accuracy_score, confusion_matrix, cross_val_score\n"
            "  • Pipeline API: chain preprocessing + model\n\n"
            "Standard ML workflow with sklearn:\n"
            "  from sklearn.model_selection import train_test_split\n"
            "  from sklearn.ensemble import RandomForestClassifier\n"
            "  from sklearn.metrics import accuracy_score\n\n"
            "  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)\n"
            "  model = RandomForestClassifier()\n"
            "  model.fit(X_train, y_train)\n"
            "  y_pred = model.predict(X_test)\n"
            "  print(accuracy_score(y_test, y_pred))"
        )
    },

    "tensorflow": {
        "keywords": ["tensorflow", "tf", "tensorflow keras"],
        "response": (
            "🔷 TensorFlow\n\n"
            "TensorFlow is Google's open-source deep learning framework.\n"
            "It is one of the most widely used frameworks for building neural networks.\n\n"
            "Key features:\n"
            "  • Computation Graphs — define and run computations\n"
            "  • Eager Execution — run operations immediately (like NumPy)\n"
            "  • Keras API — high-level, user-friendly neural network building\n"
            "  • TensorBoard — visualization tool\n"
            "  • TFLite — for mobile/edge deployment\n"
            "  • TensorFlow.js — run in browser\n\n"
            "Simple neural network with TensorFlow/Keras:\n"
            "  import tensorflow as tf\n"
            "  model = tf.keras.Sequential([\n"
            "    tf.keras.layers.Dense(64, activation='relu'),\n"
            "    tf.keras.layers.Dense(1, activation='sigmoid')\n"
            "  ])\n"
            "  model.compile(optimizer='adam', loss='binary_crossentropy')\n"
            "  model.fit(X_train, y_train, epochs=10)"
        )
    },

    "keras": {
        "keywords": ["keras", "keras api"],
        "response": (
            "🧩 Keras\n\n"
            "Keras is a high-level deep learning API that makes building neural networks "
            "simple and fast. It now runs on top of TensorFlow (tf.keras).\n\n"
            "Philosophy: 'Deep learning for humans' — simple, modular, extensible.\n\n"
            "Ways to build models:\n\n"
            "1. Sequential API (simplest — stack layers)\n"
            "   model = Sequential([Dense(64, activation='relu'), Dense(10, activation='softmax')])\n\n"
            "2. Functional API (for complex architectures)\n"
            "   inputs = Input(shape=(784,))\n"
            "   x = Dense(64, activation='relu')(inputs)\n"
            "   outputs = Dense(10, activation='softmax')(x)\n"
            "   model = Model(inputs, outputs)\n\n"
            "Training:\n"
            "  model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])\n"
            "  model.fit(X_train, y_train, epochs=20, batch_size=32, validation_split=0.2)"
        )
    },

    "pytorch": {
        "keywords": ["pytorch", "torch", "py torch"],
        "response": (
            "🔥 PyTorch\n\n"
            "PyTorch is Facebook's open-source deep learning framework, known for its "
            "dynamic computation graphs and Pythonic feel.\n\n"
            "Why researchers love PyTorch:\n"
            "  • Dynamic graphs — define networks imperatively, like regular Python\n"
            "  • Easy debugging with standard Python tools\n"
            "  • Very flexible for research\n"
            "  • Strong GPU acceleration via CUDA\n\n"
            "Simple neural network in PyTorch:\n"
            "  import torch\n"
            "  import torch.nn as nn\n\n"
            "  class Net(nn.Module):\n"
            "    def __init__(self):\n"
            "      super().__init__()\n"
            "      self.fc1 = nn.Linear(784, 64)\n"
            "      self.fc2 = nn.Linear(64, 10)\n\n"
            "    def forward(self, x):\n"
            "      x = torch.relu(self.fc1(x))\n"
            "      return self.fc2(x)\n\n"
            "TensorFlow vs PyTorch:\n"
            "  TF: production, mobile, easy deployment\n"
            "  PyTorch: research, flexibility, debugging ease"
        )
    }
}

# Unknown response when no match is found
UNKNOWN_RESPONSE = (
    "🤔 I'm sorry, I currently answer only AI and Machine Learning related questions.\n\n"
    "Please ask about:\n"
    "  • AI concepts (what is AI, NLP, Computer Vision, etc.)\n"
    "  • ML algorithms (Decision Tree, SVM, KNN, etc.)\n"
    "  • Deep Learning (Neural Networks, CNN, RNN, LSTM, etc.)\n"
    "  • Data Science (data cleaning, feature selection, etc.)\n"
    "  • Python libraries (NumPy, Pandas, Scikit-learn, etc.)\n\n"
    "Type 'help' to see all available topics."
)