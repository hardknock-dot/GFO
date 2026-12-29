import React, { useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X } from 'lucide-react';

interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  subtitle?: string;
  children: React.ReactNode;
  maxWidth?: 'sm' | 'md' | 'lg' | 'xl' | '2xl';
}

export const Modal: React.FC<ModalProps> = ({
  isOpen,
  onClose,
  title,
  subtitle,
  children,
  maxWidth = 'lg',
}) => {
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    if (isOpen) {
      document.body.style.overflow = 'hidden';
      window.addEventListener('keydown', handleKeyDown);
    }
    return () => {
      document.body.style.overflow = 'unset';
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [isOpen, onClose]);

  const maxWidthClasses = {
    sm: 'max-w-sm',
    md: 'max-w-md',
    lg: 'max-w-lg',
    xl: 'max-w-xl',
    '2xl': 'max-w-2xl',
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6 overflow-y-auto">
          {/* Backdrop (40% dimmed + blurred background) */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            style={{ backdropFilter: 'blur(8px)', WebkitBackdropFilter: 'blur(8px)' }}
            className="fixed inset-0 bg-slate-900/40"
          />

          {/* Modal Container (follows active company theme tokens) */}
          <motion.div
            initial={{ opacity: 0, scale: 0.96, y: 10 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.96, y: 10 }}
            transition={{ duration: 0.2, ease: 'easeOut' }}
            style={{
              backgroundColor: 'var(--color-surface-card, #FFFFFF)',
              borderColor: 'var(--color-border, #E2E8F0)',
            }}
            className={`relative w-full ${maxWidthClasses[maxWidth]} rounded-2xl shadow-2xl border z-10 overflow-hidden`}
          >
            {/* Company Accent Top Bar */}
            <div
              className="h-1 w-full"
              style={{ backgroundColor: 'var(--color-primary, #BE1727)' }}
            />

            {/* Header */}
            <div
              style={{
                borderColor: 'var(--color-border, #E2E8F0)',
                backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
              }}
              className="flex items-center justify-between px-6 py-4 border-b"
            >
              <div>
                <h3
                  style={{ color: 'var(--color-text-primary, #27343A)' }}
                  className="text-base font-semibold"
                >
                  {title}
                </h3>
                {subtitle && (
                  <p
                    style={{ color: 'var(--color-text-secondary, #737D83)' }}
                    className="text-xs mt-0.5"
                  >
                    {subtitle}
                  </p>
                )}
              </div>
              <button
                onClick={onClose}
                style={{ color: 'var(--color-text-secondary, #737D83)' }}
                className="p-1.5 rounded-lg hover:bg-black/5 dark:hover:bg-white/10 transition-colors"
                aria-label="Close modal"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Content Body */}
            <div className="p-6 max-h-[80vh] overflow-y-auto">{children}</div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};
