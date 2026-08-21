'use client';

import React, { createContext, useContext, useState } from 'react';
import { DecayPopQuizPayload, DecayRecoverySimulationResult } from '../types/decay';
import { MOCK_DECAY_QUIZZES } from '../data/mockDecayQuizzes';
import { DecayPopQuizDrawer } from '../components/DecayPopQuizDrawer';

interface PopQuizContextType {
  openPopQuiz: (quizPayload?: DecayPopQuizPayload) => void;
  closePopQuiz: () => void;
  isPopQuizOpen: boolean;
}

const PopQuizContext = createContext<PopQuizContextType | undefined>(undefined);

export const PopQuizProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [isOpen, setIsOpen] = useState<boolean>(false);
  const [activeQuiz, setActiveQuiz] = useState<DecayPopQuizPayload | null>(null);

  const openPopQuiz = (quizPayload?: DecayPopQuizPayload) => {
    setActiveQuiz(quizPayload || MOCK_DECAY_QUIZZES[0]);
    setIsOpen(true);
  };

  const closePopQuiz = () => {
    setIsOpen(false);
  };

  const handleQuizCompleted = (result: DecayRecoverySimulationResult) => {
    // optional global notification or state sync
  };

  return (
    <PopQuizContext.Provider
      value={{
        openPopQuiz,
        closePopQuiz,
        isPopQuizOpen: isOpen,
      }}
    >
      {children}
      <DecayPopQuizDrawer
        isOpen={isOpen}
        quiz={activeQuiz}
        onClose={closePopQuiz}
        onCompleted={handleQuizCompleted}
      />
    </PopQuizContext.Provider>
  );
};

export function usePopQuiz() {
  const context = useContext(PopQuizContext);
  if (!context) {
    throw new Error('usePopQuiz must be used within a PopQuizProvider');
  }
  return context;
}
